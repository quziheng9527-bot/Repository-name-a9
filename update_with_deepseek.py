import os, re

APP_PATH = os.path.expanduser("~/a9/server/app.py")

with open(APP_PATH, "r", encoding="utf-8") as f:
    content = f.read()

# 1. 加 requests import
if "import requests" not in content:
    content = content.replace(
        "import numpy as np",
        "import numpy as np\nimport requests",
        1
    )

# 2. 在 app 初始化后加 DeepSeek 配置和函数
DEEPSEEK_BLOCK = '''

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
        f"机器人 8 个方向传感器读数：{rd_str}\\n"
        f"A9 引擎判断：{label_cn}（置信度 {confidence:.2f}）\\n\\n"
        f"用一句中文解释：这是什么空间？机器人该做什么？\\n"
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

'''

# 插在 "A9 API ready" 那行后面
anchor = 'print("A9 API ready. Trained on %d samples." % len(X))'
if anchor in content and "DEEPSEEK_API_KEY" not in content:
    content = content.replace(anchor, anchor + "\n" + DEEPSEEK_BLOCK, 1)

# 3. 修改 /predict 的返回
OLD_RETURN = '''    return {
        "label": label,
        "confidence": round(proba.get(label, 0.0), 4),
        "usage_today": used + 1,
        "quota": limit,
    }'''

NEW_RETURN = '''    confidence = round(proba.get(label, 0.0), 4)
    explanation = deepseek_explain(readings, label, confidence)

    result = {
        "label": label,
        "confidence": confidence,
        "usage_today": used + 1,
        "quota": limit,
    }
    if explanation:
        result["explanation"] = explanation
    return result'''

if OLD_RETURN in content:
    content = content.replace(OLD_RETURN, NEW_RETURN, 1)
    print("✓ /predict 已加入 DeepSeek 解释")
else:
    print("⚠ 未找到 /predict 的返回块，可能已经改过")

with open(APP_PATH, "w", encoding="utf-8") as f:
    f.write(content)

print("✓ server/app.py 已更新")
print()
print("下一步：")
print("  1. 设置环境变量（在启动 uvicorn 之前）：")
print("     export DEEPSEEK_API_KEY=\"sk-你的Key\"")
print("  2. 重启服务")
print("  3. 测试")
