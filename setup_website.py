import os

BASE = os.path.expanduser("~/a9")
STATIC_DIR = os.path.join(BASE, "server/static")
os.makedirs(STATIC_DIR, exist_ok=True)

HTML = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>A9 Spatial API - 空间编码引擎</title>
<style>
* { margin: 0; padding: 0; box-sizing: border-box; }
body {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  min-height: 100vh;
  padding: 40px 20px;
  color: #333;
}
.container { max-width: 900px; margin: 0 auto; }
.header { text-align: center; color: white; margin-bottom: 40px; }
.header h1 { font-size: 42px; margin-bottom: 10px; }
.header p { font-size: 18px; opacity: 0.9; }
.card {
  background: white; border-radius: 16px; padding: 30px;
  margin-bottom: 20px; box-shadow: 0 10px 30px rgba(0,0,0,0.15);
}
.card h2 { font-size: 24px; margin-bottom: 20px; color: #667eea; }
.scenes { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 15px; }
.scene { background: #f7f8fc; border-radius: 10px; padding: 20px; border-left: 4px solid #667eea; }
.scene h3 { font-size: 16px; margin-bottom: 8px; }
.scene p { font-size: 14px; color: #666; line-height: 1.5; }
.demo label { display: block; font-size: 13px; color: #666; margin-bottom: 5px; }
.inputs { display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; margin-bottom: 20px; }
.inputs input { padding: 12px; border: 2px solid #e0e0e0; border-radius: 8px; font-size: 14px; width: 100%; }
.inputs input:focus { outline: none; border-color: #667eea; }
button {
  background: linear-gradient(135deg, #667eea, #764ba2);
  color: white; border: none; padding: 14px 40px; border-radius: 8px;
  font-size: 16px; cursor: pointer; width: 100%; font-weight: 600;
}
button:hover { opacity: 0.9; }
button:disabled { opacity: 0.5; cursor: not-allowed; }
.result {
  margin-top: 20px; padding: 20px; background: #f7f8fc; border-radius: 10px;
  font-family: monospace; font-size: 14px; white-space: pre-wrap; min-height: 60px;
}
.result.success { border-left: 4px solid #4caf50; }
.result.error { border-left: 4px solid #f44336; }
.links { display: flex; gap: 15px; flex-wrap: wrap; justify-content: center; }
.links a {
  background: white; color: #667eea; padding: 12px 24px; border-radius: 8px;
  text-decoration: none; font-weight: 600; box-shadow: 0 4px 15px rgba(0,0,0,0.1);
}
.links a:hover { transform: translateY(-2px); }
.footer { text-align: center; color: white; margin-top: 40px; font-size: 14px; opacity: 0.7; }
</style>
</head>
<body>
<div class="container">
  <div class="header">
    <h1>A9 Spatial API</h1>
    <p>8 通道空间编码引擎 · 输入方向读数 · 输出空间情景</p>
  </div>

  <div class="card">
    <h2>应用场景</h2>
    <div class="scenes">
      <div class="scene"><h3>扫地机器人</h3><p>分角落 / 沿墙 / 走廊 / 死胡同，避免反复撞墙和漏扫。</p></div>
      <div class="scene"><h3>AGV 仓储</h3><p>识别窄缝 / 开阔 / 门口，让小车在复杂仓库中流畅穿行。</p></div>
      <div class="scene"><h3>无人机避障</h3><p>判断前方障碍 / 开阔，平滑飞行轨迹，避免振荡。</p></div>
      <div class="scene"><h3>游戏 AI</h3><p>判断玩家方位关系，驱动 NPC 行为，无需训练数据。</p></div>
      <div class="scene"><h3>创客互动</h3><p>8 个传感器 → 8 种情景 → 触发灯光 / 声音 / 动作。</p></div>
      <div class="scene"><h3>工业监测</h3><p>振动 / 压力 / 位置异常，做状态分类。</p></div>
    </div>
  </div>

  <div class="card demo">
    <h2>在线试用</h2>
    <p style="color:#666; font-size:14px; margin-bottom:20px;">
      输入 8 个方向读数（0.0~1.0），点击预测。1.0 表示很近，0.0 表示很远。
    </p>
    <div class="inputs">
      <div><label>前方 (2)</label><input id="r2" type="number" step="0.1" min="0" max="1" value="0.9"></div>
      <div><label>右前 (3)</label><input id="r3" type="number" step="0.1" min="0" max="1" value="0.5"></div>
      <div><label>右方 (6)</label><input id="r6" type="number" step="0.1" min="0" max="1" value="0.4"></div>
      <div><label>右后 (9)</label><input id="r9" type="number" step="0.1" min="0" max="1" value="0.0"></div>
      <div><label>后方 (8)</label><input id="r8" type="number" step="0.1" min="0" max="1" value="0.1"></div>
      <div><label>左后 (7)</label><input id="r7" type="number" step="0.1" min="0" max="1" value="0.0"></div>
      <div><label>左方 (4)</label><input id="r4" type="number" step="0.1" min="0" max="1" value="0.6"></div>
      <div><label>左前 (1)</label><input id="r1" type="number" step="0.1" min="0" max="1" value="0.9"></div>
    </div>
    <button id="btn" onclick="predict()">预测</button>
    <div id="result" class="result">点击预测，结果会显示在这里。</div>
  </div>

  <div class="card" style="text-align:center;">
    <h2>接入方式</h2>
    <p style="color:#666; font-size:14px; margin-bottom:20px;">通过 HTTP 调用，3 步接入。</p>
    <div class="links">
      <a href="/docs" target="_blank">API 文档</a>
      <a href="/health" target="_blank">健康检查</a>
    </div>
  </div>

  <div class="footer">A9 Spatial API · 8 通道空间编码引擎</div>
</div>

<script>
async function predict() {
  const btn = document.getElementById("btn");
  const result = document.getElementById("result");
  btn.disabled = true;
  result.textContent = "计算中...";
  result.className = "result";

  const readings = {};
  const fields = [2, 3, 6, 9, 8, 7, 4, 1];
  for (const f of fields) {
    const v = parseFloat(document.getElementById("r" + f).value);
    if (isNaN(v) || v < 0 || v > 1) {
      result.textContent = "输入错误：位置 " + f + " 必须是 0.0~1.0";
      result.className = "result error";
      btn.disabled = false;
      return;
    }
    readings[f] = v;
  }

  try {
    let key = localStorage.getItem("a9_demo_key");
    if (!key) {
      const reg = await fetch("/register", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
          device_id: "web_demo_" + Date.now(),
          hardware_id: "web_" + Math.random().toString(36).slice(2, 10)
        })
      });
      const regData = await reg.json();
      key = regData.api_key;
      localStorage.setItem("a9_demo_key", key);
    }

    const res = await fetch("/predict", {
      method: "POST",
      headers: {"Content-Type": "application/json", "X-API-Key": key},
      body: JSON.stringify({readings: readings})
    });
    const data = await res.json();

    if (res.ok) {
      result.textContent =
        "情景：" + data.label + "\\n" +
        "置信度：" + data.confidence + "\\n" +
        "今日用量：" + data.usage_today + " / " + data.quota;
      result.className = "result success";
    } else {
      result.textContent = "错误：" + (data.detail || JSON.stringify(data));
      result.className = "result error";
    }
  } catch (e) {
    result.textContent = "网络错误：" + e.message;
    result.className = "result error";
  }

  btn.disabled = false;
}
</script>
</body>
</html>
"""

with open(os.path.join(STATIC_DIR, "index.html"), "w", encoding="utf-8") as f:
    f.write(HTML)
print("Created: server/static/index.html")

app_path = os.path.join(BASE, "server/app.py")
with open(app_path, "r", encoding="utf-8") as f:
    content = f.read()

if '@app.get("/")' in content:
    print("app.py already has / route, skip")
else:
    if 'from fastapi.responses import HTMLResponse' not in content:
        content = content.replace(
            'from fastapi import FastAPI, HTTPException, Header',
            'from fastapi import FastAPI, HTTPException, Header\nfrom fastapi.responses import HTMLResponse'
        )
    content += '''

@app.get("/", response_class=HTMLResponse)
def index():
    with open("server/static/index.html", "r", encoding="utf-8") as f:
        return f.read()
'''
    with open(app_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated: server/app.py (added / route)")

print("")
print("Done. Now restart the service.")
