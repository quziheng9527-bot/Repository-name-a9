"""服务器端主服务（带 API Key + 数据收集）"""
import os
import sys
import json
import time
import numpy as np
import requests
from fastapi import FastAPI, HTTPException, Header, UploadFile, File, UploadFile, File
from fastapi.responses import HTMLResponse, RedirectResponse
from pydantic import BaseModel
from typing import Optional

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from server.params_store import ParamsStore
from server.devices import DeviceManager
from server.api_keys import APIKeyManager

from a9_core.encoding import A9Encoder
from a9_core.features import extract_features
from classifiers.knn import KNNClassifier
from sensors.fake import get_scenes

app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
params_store = ParamsStore()
device_manager = DeviceManager()
key_manager = APIKeyManager()

# 训练分类器
with open("configs/a9_params.json", "r", encoding="utf-8") as f:
    a9_config = json.load(f)

encoder = A9Encoder(a9_config)
scenarios = get_scenes()
X, y = [], []
for name, template in scenarios.items():
    for _ in range(30):
        noisy = [v + np.random.normal(0, 0.1) for v in template]
        noisy = [float(np.clip(v, 0, 1)) for v in noisy]
        positions = [2, 3, 6, 9, 8, 7, 4, 1]
        readings = dict(zip(positions, noisy))
        code = encoder.encode(readings)
        X.append(extract_features(code))
        y.append(name)

clf = KNNClassifier(k=3)
clf.train(X, y)
print("A9 API ready. Trained on %d samples." % len(X))


# ============ DeepSeek 解释模块 ============
DEEPSEEK_API_KEY = os.environ.get("DEEPSEEK_API_KEY", "")
DEEPSEEK_URL = "https://api.deepseek.com/chat/completions"

LABEL_CN = {
    "open": "开阔", "front_wall": "前方墙", "left_wall": "左墙",
    "right_wall": "右墙", "corner": "左前角", "corner_fr": "右前角",
    "corner_bl": "左后角", "corner_br": "右后角",
    "corridor": "走廊", "dead_end": "死胡同",
    "door": "门口", "glass_door": "玻璃门",
}

def deepseek_explain(readings, label, confidence):
    """用 DeepSeek 生成一句人话解释。失败返回 None。"""
    if not DEEPSEEK_API_KEY:
        return None
    label_cn = LABEL_CN.get(label, label)
    rd_str = ", ".join(f"{k}={v:.1f}" for k, v in readings.items())
    prompt = (
        f"机器人 8 个方向传感器读数：{rd_str}\n"
        f"A9 引擎判断：{label_cn}（置信度 {confidence:.2f}）\n\n"
        f"用一句中文解释：这是什么空间？机器人该做什么？\n"
        f"要求：50 字以内，不用术语，直接说人话。"
    )
    try:
        r = requests.post(
            DEEPSEEK_URL,
            headers={
                "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
                "Content-Type": "application/json",
            },
            json={
                "model": "deepseek-chat",
                "messages": [{"role": "user", "content": prompt}],
                "max_tokens": 100,
                "temperature": 0.3,
            },
            timeout=8,
        )
        if r.status_code == 200:
            return r.json()["choices"][0]["message"]["content"].strip()
    except Exception as e:
        print(f"DeepSeek error: {e}")
    return None



# 日志目录
LOG_DIR = "server/data/predict_logs"
os.makedirs(LOG_DIR, exist_ok=True)


def log_prediction(api_key, readings, label, confidence):
    """记录一次预测调用（匿名）"""
    try:
        today = time.strftime("%Y-%m-%d")
        log_file = os.path.join(LOG_DIR, today + ".jsonl")
        record = {
            "time": time.time(),
            "api_key_prefix": api_key[:12] + "..." if api_key else "none",
            "readings": {str(k): round(float(v), 4) for k, v in readings.items()},
            "label": label,
            "confidence": round(float(confidence), 4),
        }
        with open(log_file, "a", encoding="utf-8") as f:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
    except Exception as e:
        print("log failed:", e)


class RegisterRequest(BaseModel):
    device_id: str
    hardware_id: str


class PredictRequest(BaseModel):
    readings: dict


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/register")
def register(req: RegisterRequest):
    device_manager.register(req.device_id, req.hardware_id)
    key = key_manager.create_key(req.device_id, plan="free")
    return {"ok": True, "device_id": req.device_id, "api_key": key}


@app.get("/params", include_in_schema=False)
def get_params(device_id: str):
    device = device_manager.get(device_id)
    if device is None:
        raise HTTPException(403, "device not registered")
    if not device_manager.is_active(device_id):
        raise HTTPException(403, "device disabled")
    return params_store.get_encrypted_for_device(device["hardware_id"])


@app.get("/status", include_in_schema=False)
def get_status(device_id: str):
    device = device_manager.get(device_id)
    if device is None:
        raise HTTPException(403, "device not registered")
    device_manager.heartbeat(device_id)
    return {"status": device["status"]}


@app.post("/predict")
def predict(req: PredictRequest, x_api_key: Optional[str] = Header(None)):
    # 1. 检查 key
    if x_api_key is None:
        raise HTTPException(401, "missing api key")
    status = key_manager.validate(x_api_key)
    if status == "not_found":
        raise HTTPException(401, "invalid api key")
    if status == "disabled":
        raise HTTPException(403, "api key disabled")

    # 2. 检查配额
    ok, used, limit = key_manager.check_quota(x_api_key)
    if not ok:
        raise HTTPException(429, "quota exceeded: %d/%d" % (used, limit))

    # 3. 记录调用次数
    key_manager.record_call(x_api_key)

    # 4. A9 计算
    readings = {int(k): float(v) for k, v in req.readings.items()}
    code = encoder.encode(readings)
    feat = extract_features(code)
    label = clf.predict(feat)
    proba = clf.predict_proba(feat)
    confidence = proba.get(label, 0.0)

    # 5. 记录预测日志（匿名）
    log_prediction(x_api_key, readings, label, confidence)

    explanation = deepseek_explain(readings, label, confidence)

    result = {
        "label": label,
        "confidence": round(confidence, 4),
        "usage_today": used + 1,
        "quota": limit,
    }
    if explanation:
        result["explanation"] = explanation
    return result


# ============ 管理接口 ============

@app.post("/admin/disable_key/{api_key}", include_in_schema=False)
def admin_disable_key(api_key: str):
    return {"ok": key_manager.disable(api_key)}


@app.post("/admin/enable_key/{api_key}", include_in_schema=False)
def admin_enable_key(api_key: str):
    return {"ok": key_manager.enable(api_key)}


@app.get("/admin/usage/{api_key}", include_in_schema=False)
def admin_usage(api_key: str):
    u = key_manager.get_usage(api_key)
    if u is None:
        raise HTTPException(404, "key not found")
    return u


@app.get("/admin/stats", include_in_schema=False)
def admin_stats():
    """查看统计数据：注册数、调用量、今日日志行数"""
    today = time.strftime("%Y-%m-%d")
    log_file = os.path.join(LOG_DIR, today + ".jsonl")
    today_calls = 0
    if os.path.exists(log_file):
        with open(log_file, "r", encoding="utf-8") as f:
            today_calls = sum(1 for _ in f)
    return {
        "registered_devices": len(device_manager.db),
        "registered_keys": len(key_manager.db),
        "today_calls": today_calls,
        "date": today,
    }


@app.get("/admin/recent_logs", include_in_schema=False)
def admin_recent_logs(n: int = 20):
    """查看最近 N 条预测日志"""
    today = time.strftime("%Y-%m-%d")
    log_file = os.path.join(LOG_DIR, today + ".jsonl")
    if not os.path.exists(log_file):
        return {"logs": [], "message": "no logs today"}
    lines = []
    with open(log_file, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                lines.append(json.loads(line))
    return {"logs": lines[-n:], "total": len(lines)}


# ============ 首页 ============



# ============ 极简 demo 端点（不需要 Key） ============

class DemoRequest(BaseModel):
    readings: list


@app.post("/demo")
def demo(req: DemoRequest):
    """极简 demo。不需要 API Key。"""
    readings = req.readings
    if len(readings) != 8:
        raise HTTPException(400, "need 8 readings")
    positions = [2, 3, 6, 9, 8, 7, 4, 1]
    rd = {}
    for i, p in enumerate(positions):
        try:
            v = float(readings[i])
        except (TypeError, ValueError):
            raise HTTPException(400, "readings must be numbers")
        if v < 0 or v > 1:
            raise HTTPException(400, "readings must be 0.0-1.0")
        rd[p] = v
    code = encoder.encode(rd)
    feat = extract_features(code)
    label = clf.predict(feat)
    proba = clf.predict_proba(feat)
    return {
        "label": label,
        "confidence": round(float(proba.get(label, 0.0)), 4),
    }

# ============ 页面路由 ============

@app.get("/", response_class=HTMLResponse, include_in_schema=False)
def index():
    with open("server/static/index.html", "r", encoding="utf-8") as f:
        return f.read()


@app.get("/docs", include_in_schema=False)
def docs_redirect():
    return RedirectResponse("/#start")


@app.get("/test", response_class=HTMLResponse, include_in_schema=False)
def test_page():
    with open("server/static/test.html", "r", encoding="utf-8") as f:
        return f.read()


@app.post("/test")
async def run_test(file: UploadFile = File(...)):
    """上传 CSV，返回准确率报告。"""
    import csv
    import io

    content = await file.read()
    try:
        text = content.decode("utf-8")
    except UnicodeDecodeError:
        text = content.decode("gbk", errors="ignore")

    reader = csv.DictReader(io.StringIO(text))
    rows = list(reader)

    if not rows:
        raise HTTPException(400, "CSV 是空的")

    headers = [h.strip().lower() for h in rows[0].keys()]
    needed = ["r0","r1","r2","r3","r4","r5","r6","r7","label"]
    missing = [n for n in needed if n not in headers]
    if missing:
        raise HTTPException(400, "缺少列: " + ", ".join(missing))

    positions = [2, 3, 6, 9, 8, 7, 4, 1]

    total = 0
    correct = 0
    per_label = {}
    errors = []

    for row in rows:
        try:
            readings_list = [float(row["r" + str(j)]) for j in range(8)]
        except (ValueError, KeyError):
            continue
        truth = str(row["label"]).strip()
        if not truth:
            continue

        rd = {}
        for j, p in enumerate(positions):
            v = max(0.0, min(1.0, readings_list[j]))
            rd[p] = v

        code = encoder.encode(rd)
        feat = extract_features(code)
        pred = clf.predict(feat)
        proba = clf.predict_proba(feat)

        total += 1
        if truth not in per_label:
            per_label[truth] = {"correct": 0, "total": 0}
        per_label[truth]["total"] += 1
        if pred == truth:
            correct += 1
            per_label[truth]["correct"] += 1
        else:
            if len(errors) < 20:
                errors.append({
                    "truth": truth,
                    "pred": pred,
                    "confidence": round(float(proba.get(pred, 0.0)), 4),
                    "readings": [round(v, 2) for v in readings_list],
                })

    accuracy = round(correct / total * 100, 1) if total > 0 else 0

    by_label = []
    for name, d in sorted(per_label.items()):
        by_label.append({
            "label": name,
            "correct": d["correct"],
            "total": d["total"],
            "accuracy": round(d["correct"] / d["total"] * 100, 1) if d["total"] > 0 else 0,
        })

    return {
        "total": total,
        "correct": correct,
        "accuracy": accuracy,
        "by_label": by_label,
        "errors": errors,
    }
