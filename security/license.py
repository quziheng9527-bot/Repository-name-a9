import time

class LicenseChecker:
    def __init__(self, params_expire_at, status="active"):
        self.params_expire_at = params_expire_at
        self.status = status

    def check(self):
        if self.status == "disabled":
            return "disabled"
        if time.time() > self.params_expire_at:
            return "disabled"
        if self.status == "degraded":
            return "degraded"
        return "active"

    def update(self, status, expire_at=None):
        self.status = status
        if expire_at is not None:
            self.params_expire_at = expire_at
