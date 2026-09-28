import os

APP_PATH = os.path.expanduser("~/a9/server/app.py")

with open(APP_PATH, "r", encoding="utf-8") as f:
    content = f.read()

# 精确匹配 /predict 里的旧 return
OLD = '''    return {
        "label": label,
        "confidence": round(confidence, 4),
        "usage_today": used + 1,
        "quota": limit,
    }'''

NEW = '''    explanation = deepseek_explain(readings, label, confidence)

    result = {
        "label": label,
        "confidence": round(confidence, 4),
        "usage_today": used + 1,
        "quota": limit,
    }
    if explanation:
        result["explanation"] = explanation
    return result'''

if NEW in content:
    print("✓ 已经改过了，不用再改")
elif OLD in content:
    content = content.replace(OLD, NEW, 1)
    with open(APP_PATH, "w", encoding="utf-8") as f:
        f.write(content)
    print("✓ /predict 的 return 已更新")
else:
    print("✗ 没找到匹配的 return 块")
    print()
    print("请手动贴出 /predict 最后几行：")
    print("  sed -n '190,200p' ~/a9/server/app.py")

# 顺便检查一下 DeepSeek 函数是否完整
print()
print("=== 检查 DeepSeek 函数 ===")
lines = content.split("\n")
start = None
end = None
for i, line in enumerate(lines):
    if "def deepseek_explain" in line:
        start = i
    if start and i > start and line.startswith("def "):
        end = i
        break
if start:
    if end is None:
        end = start + 50
    block = "\n".join(lines[start:end])
    print(f"找到 deepseek_explain（第 {start+1} 行开始）")
    # 检查关键行
    for key in ["if not DEEPSEEK_API_KEY", "requests.post", "return None"]:
        if key in block:
            print(f"  ✓ {key}")
        else:
            print(f"  ✗ 缺少: {key}")
else:
    print("✗ 没找到 deepseek_explain 函数")
