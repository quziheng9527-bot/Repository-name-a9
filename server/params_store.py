import json
import os
import time
from security.crypto import encrypt_params
from security.hardware_id import derive_key

class ParamsStore:
    def __init__(self, storage_dir="server/data"):
        self.storage_dir = storage_dir
        os.makedirs(storage_dir, exist_ok=True)
        self.params_file = os.path.join(storage_dir, "params.json")
        self._load()

    def _load(self):
        if os.path.exists(self.params_file):
            with open(self.params_file, "r", encoding="utf-8") as f:
                self.db = json.load(f)
        else:
            self.db = {
                "current_version": "v1",
                "versions": {
                    "v1": {
                        "n_layers": 4, "n_steps": 150, "dt": 0.05,
                        "layer_configs": [
                            {"k": 0.1, "phi": 0.00},
                            {"k": 0.5, "phi": 1.57},
                            {"k": 0.3, "phi": 0.79},
                            {"k": 0.8, "phi": 0.39}
                        ]
                    }
                }
            }
            self._save()

    def _save(self):
        with open(self.params_file, "w", encoding="utf-8") as f:
            json.dump(self.db, f, indent=2, ensure_ascii=False)

    def get_encrypted_for_device(self, hardware_id):
        version = self.db["current_version"]
        params = self.db["versions"][version]
        key = derive_key(hardware_id)
        encrypted = encrypt_params(params, key)
        return {"version": version, "encrypted_params": encrypted,
                "expire_at": time.time() + 90 * 86400}

    def update_params(self, new_params):
        version = "v{}".format(len(self.db["versions"]) + 1)
        self.db["versions"][version] = new_params
        self.db["current_version"] = version
        self._save()
        return version
