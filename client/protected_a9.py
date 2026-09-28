import os
import sys
import time
import requests

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from security.hardware_id import get_hardware_id, derive_key
from security.crypto import decrypt_params
from security.license import LicenseChecker
from a9_core.encoding import A9Encoder
from a9_core.features import extract_features

class ProtectedA9:
    def __init__(self, server_url, device_id=None):
        self.server_url = server_url
        self.hardware_id = get_hardware_id()
        self.device_id = device_id or "dev_{}".format(self.hardware_id[:8])
        self.encoder = None
        self.license = None
        self.cache_expire_at = 0

    def register(self):
        r = requests.post("{}/register".format(self.server_url),
                          json={"device_id": self.device_id,
                                "hardware_id": self.hardware_id}, timeout=10)
        return r.status_code == 200

    def fetch_params(self):
        try:
            r = requests.get("{}/params".format(self.server_url),
                             params={"device_id": self.device_id}, timeout=10)
            if r.status_code != 200:
                return False
            data = r.json()
            key = derive_key(self.hardware_id)
            params = decrypt_params(data["encrypted_params"], key)
            self.cache_expire_at = data["expire_at"]
            self.encoder = A9Encoder(params)
            self.license = LicenseChecker(data["expire_at"])
            return True
        except Exception as e:
            print("fetch params failed:", e)
            return False

    def check_status(self):
        try:
            r = requests.get("{}/status".format(self.server_url),
                             params={"device_id": self.device_id}, timeout=5)
            if r.status_code == 200:
                if self.license:
                    self.license.update(r.json().get("status", "active"))
        except Exception:
            pass
        if self.license is None:
            return "disabled"
        return self.license.check()

    def predict(self, readings):
        status = self.check_status()
        if status == "disabled":
            raise RuntimeError("A9 disabled by server")
        if status == "degraded":
            readings = {k: min(v, 0.5) for k, v in readings.items()}
        if self.encoder is None or time.time() > self.cache_expire_at:
            if not self.fetch_params():
                raise RuntimeError("cannot fetch params")
        code = self.encoder.encode(readings)
        return extract_features(code)
