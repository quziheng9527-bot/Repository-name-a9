import requests

DEEPSEEK_KEY = "你的KEY"  # ← 替换成你的 DeepSeek API Key

def explain(readings, label):
    prompt = f"""用户给了 8 个方向传感器读数：{readings}
A9 引擎判断当前空间是：{label}

用一句人话解释：
1. 这是什么空间
2. 机器人该做什么

限制 50 字以内，不要用"传感器"、"编码"等术语。"""

    r = requests.post(
        "https://api.deepseek.com/chat/completions",
        headers={
            "Authorization": f"Bearer {DEEPSEEK_KEY}",
            "Content-Type": "application/json",
        },
        json={
            "model": "deepseek-chat",
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": 100,
        },
        timeout=30,
    )
    return r.json()["choices"][0]["message"]["content"]

# 测试
readings = {"前": 0.9, "右前": 0.5, "右": 0.4, "右后": 0.0,
            "后": 0.1, "左后": 0.0, "左": 0.6, "左前": 0.9}
print("输入:", readings)
print()
for label in ["corner", "corridor", "open", "dead_end"]:
    print(f"--- A9 标签: {label} ---")
    print(explain(readings, label))
    print()
