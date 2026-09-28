import json
import os
import secrets
import time

class APIKeyManager:
    def __init__(self, storage_dir="server/data"):
        os.makedirs(storage_dir, exist_ok=True)
        self.keys_file = os.path.join(storage_dir, "api_keys.json")
        self._load()

    def _load(self):
        if os.path.exists(self.keys_file):
            with open(self.keys_file, "r", encoding="utf-8") as f:
                self.db = json.load(f)
        else:
            self.db = {}
            self._save()

    def _save(self):
        with open(self.keys_file, "w", encoding="utf-8") as f:
            json.dump(self.db, f, indent=2, ensure_ascii=False)

    def create_key(self, device_id, plan="free"):
        key = "a9_" + secrets.token_urlsafe(32)
        today = time.strftime("%Y-%m-%d")
        self.db[key] = {"device_id": device_id, "plan": plan,
                        "created_at": time.time(), "last_used": time.time(),
                        "call_count": 0, "call_today": 0, "today_date": today,
                        "disabled": False}
        self._save()
        return key

    def validate(self, key):
        r = self.db.get(key)
        if r is None:
            return "not_found"
        if r["disabled"]:
            return "disabled"
        return "ok"

    def record_call(self, key):
        r = self.db.get(key)
        if r is None:
            return
        today = time.strftime("%Y-%m-%d")
        if r["today_date"] != today:
            r["today_date"] = today
            r["call_today"] = 0
        r["call_count"] += 1
        r["call_today"] += 1
        r["last_used"] = time.time()
        self._save()

    def check_quota(self, key):
        r = self.db.get(key)
        if r is None:
            return False, 0, 0
        today = time.strftime("%Y-%m-%d")
        if r["today_date"] != today:
            return True, 0, self._plan_limit(r["plan"])
        used = r["call_today"]
        limit = self._plan_limit(r["plan"])
        return used < limit, used, limit

    def _plan_limit(self, plan):
        return 100000 if plan == "pro" else 1000

    def get_usage(self, key):
        return self.db.get(key)

    def disable(self, key):
        if key in self.db:
            self.db[key]["disabled"] = True
            self._save()
            return True
        return False

    def enable(self, key):
        if key in self.db:
            self.db[key]["disabled"] = False
            self._save()
            return True
        return False

    def list_keys(self):
        return list(self.db.keys())
