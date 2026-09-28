import uuid
import hashlib

def get_hardware_id():
    try:
        with open("/etc/machine-id", "r") as f:
            return f.read().strip()
    except Exception:
        pass
    mac = uuid.getnode()
    return hashlib.sha256(str(mac).encode()).hexdigest()[:32]

def derive_key(hardware_id, secret="a9_secret_2026"):
    raw = (hardware_id + secret).encode()
    return hashlib.sha256(raw).digest()
