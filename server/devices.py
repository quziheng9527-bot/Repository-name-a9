import json
import os
import time

class DeviceManager:
    def __init__(self, storage_dir="server/data"):
        os.makedirs(storage_dir, exist_ok=True)
        self.devices_file = os.path.join(storage_dir, "devices.json")
        self._load()

    def _load(self):
        if os.path.exists(self.devices_file):
            with open(self.devices_file, "r", encoding="utf-8") as f:
                self.db = json.load(f)
        else:
            self.db = {}
            self._save()

    def _save(self):
        with open(self.devices_file, "w", encoding="utf-8") as f:
            json.dump(self.db, f, indent=2, ensure_ascii=False)

    def register(self, device_id, hardware_id):
        self.db[device_id] = {"hardware_id": hardware_id, "status": "active",
                              "registered_at": time.time(),
                              "last_heartbeat": time.time()}
        self._save()

    def get(self, device_id):
        return self.db.get(device_id)

    def heartbeat(self, device_id):
        if device_id in self.db:
            self.db[device_id]["last_heartbeat"] = time.time()
            self._save()

    def set_status(self, device_id, status):
        if device_id in self.db:
            self.db[device_id]["status"] = status
            self._save()
            return True
        return False

    def is_active(self, device_id):
        d = self.db.get(device_id)
        return d is not None and d["status"] == "active"
