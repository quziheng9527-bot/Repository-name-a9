import os
import re

BASE = os.path.expanduser("~/a9")

# ========== 1. 加 /demo 端点 ==========
APP = os.path.join(BASE, "server/app.py")
with open(APP, "r", encoding="utf-8") as f:
    app_content = f.read()

if '@app.post("/demo")' not in app_content:
    app_content += '''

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
'''
    with open(APP, "w", encoding="utf-8") as f:
        f.write(app_content)
    print("Added /demo endpoint to server/app.py")
else:
    print("/demo endpoint already exists")

# ========== 2. 替换「快速接入」section ==========
HTML_PATH = os.path.join(BASE, "server/static/index.html")
with open(HTML_PATH, "r", encoding="utf-8") as f:
    html = f.read()

new_section = '''<section id="start">
  <div class="wrap">
    <h2>快速接入</h2>
    <p style="color:var(--text-dim); font-size:17px; max-width:780px; margin-bottom:48px; line-height:1.85;">
      一段代码，跑就出结果。<br>
      不用注册。不用 Key。不用读文档。
    </p>

    <div class="code" style="font-size:15px; line-height:1.95;"><span class="k">import</span> requests

r = requests.post(<span class="s">"http://42.193.123.239:8000/demo"</span>,
                  json={<span class="s">"readings"</span>: [<span class="n">0.9</span>, <span class="n">0.5</span>, <span class="n">0.4</span>, <span class="n">0.0</span>,
                                <span class="n">0.1</span>, <span class="n">0.0</span>, <span class="n">0.6</span>, <span class="n">0.9</span>]})

<span class="k">print</span>(r.json())
<span class="c"># → {'label': 'corner', 'confidence': 1.0}</span></div>
    <button class="copy" onclick="copyCode(this)">复制</button>

    <div class="note" style="margin-top:40px;">
      <strong>输入说明</strong><br>
      8 个数，对应 8 个方向，按顺序：前、右前、右、右后、后、左后、左、左前。<br>
      每个数 0.0~1.0。<strong>1.0 = 很近，0.0 = 很远。</strong>
    </div>

    <div class="note" style="margin-top:16px;">
      <strong>或者，直接在网页上试</strong><br>
      不想写代码？往下翻到「在线试用」，改 8 个数字，点运行，立刻看到结果。
    </div>

    <div class="note" style="margin-top:16px; border-left:2px solid var(--accent);">
      <strong>要正式接入自己的系统？</strong><br>
      <code>/demo</code> 适合快速测试。正式接入用 <code>/register</code> 拿 Key，然后调 <code>/predict</code>。<br>
      免费 1000 次/天。完整接口说明见 <a href="/docs" target="_blank" style="color:var(--accent); text-decoration:none;">/docs</a>。
    </div>
  </div>
</section>'''

html_new = re.sub(
    r'<section id="start">.*?</section>',
    new_section,
    html,
    count=1,
    flags=re.DOTALL
)

if html_new == html:
    print("WARNING: section id=start not found")
else:
    with open(HTML_PATH, "w", encoding="utf-8") as f:
        f.write(html_new)
    print("Updated 快速接入 section in index.html")

print("")
print("Done. Restart service.")
