import os, re

BASE = os.path.expanduser("~/a9")
APP = os.path.join(BASE, "server/app.py")

with open(APP, "r", encoding="utf-8") as f:
    content = f.read()

# 要隐藏的端点
HIDE = [
    ('@app.get("/params")', '@app.get("/params", include_in_schema=False)'),
    ('@app.get("/status")', '@app.get("/status", include_in_schema=False)'),
    ('@app.get("/")', '@app.get("/", include_in_schema=False)'),
    ('@app.post("/admin/disable_key/{api_key}")', '@app.post("/admin/disable_key/{api_key}", include_in_schema=False)'),
    ('@app.post("/admin/enable_key/{api_key}")', '@app.post("/admin/enable_key/{api_key}", include_in_schema=False)'),
    ('@app.get("/admin/usage/{api_key}")', '@app.get("/admin/usage/{api_key}", include_in_schema=False)'),
    ('@app.get("/admin/stats")', '@app.get("/admin/stats", include_in_schema=False)'),
    ('@app.get("/admin/recent_logs")', '@app.get("/admin/recent_logs", include_in_schema=False)'),
]

changed = 0
for old, new in HIDE:
    if new in content:
        continue
    if old in content:
        content = content.replace(old, new, 1)
        changed += 1

# 改 FastAPI title 和 description
content = re.sub(
    r'app\s*=\s*FastAPI\([^)]*\)',
    'app = FastAPI(\n'
    '    title="空间动力引擎",\n'
    '    description="8 个读数进去，1 个空间情景出来。不用训练，不用标注。",\n'
    '    version="0.1.0",\n'
    ')',
    content,
    count=1,
)

with open(APP, "w", encoding="utf-8") as f:
    f.write(content)

print("Hidden %d endpoints from /docs" % changed)
print("FastAPI title/description updated")
