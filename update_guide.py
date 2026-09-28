import os

BASE = os.path.expanduser("~/a9")
HTML = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>空间动力引擎 · Spatial Dynamics Engine</title>
<style>
* { margin:0; padding:0; box-sizing:border-box; }
body { font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;
  background:linear-gradient(135deg,#667eea 0%,#764ba2 100%);
  min-height:100vh; padding:40px 20px; color:#333; }
.container { max-width:960px; margin:0 auto; }
.header { text-align:center; color:white; margin-bottom:40px; }
.header h1 { font-size:44px; margin-bottom:12px; }
.header p { font-size:18px; opacity:.92; line-height:1.6; }
.card { background:white; border-radius:16px; padding:32px;
  margin-bottom:22px; box-shadow:0 10px 30px rgba(0,0,0,.15); }
.card h2 { font-size:24px; margin-bottom:20px; color:#667eea;
  display:flex; align-items:center; gap:10px; }
.badge { background:#667eea; color:white; font-size:12px;
  padding:3px 10px; border-radius:12px; font-weight:500; }
.steps { display:grid; gap:20px; }
.step { display:flex; gap:16px; align-items:flex-start; }
.step-num { flex-shrink:0; width:36px; height:36px; border-radius:50%;
  background:linear-gradient(135deg,#667eea,#764ba2); color:white;
  display:flex; align-items:center; justify-content:center;
  font-weight:700; font-size:16px; }
.step-body { flex:1; }
.step-body h3 { font-size:17px; margin-bottom:6px; }
.step-body p { font-size:14px; color:#666; margin-bottom:10px; line-height:1.6; }
.code { background:#1e1e2e; color:#cdd6f4; padding:16px; border-radius:8px;
  font-family:"Consolas","Monaco",monospace; font-size:13px;
  overflow-x:auto; line-height:1.5; white-space:pre; margin-bottom:8px; }
.code .key { color:#89b4fa; }
.code .str { color:#a6e3a1; }
.code .num { color:#fab387; }
.code .comment { color:#6c7086; }
.copy-btn { background:#e0e7ff; color:#4338ca; border:none;
  padding:6px 14px; border-radius:6px; font-size:12px; cursor:pointer;
  margin-bottom:16px; font-weight:500; }
.copy-btn:hover { background:#c7d2fe; }
.scenes { display:grid; grid-template-columns:repeat(auto-fit,minmax(220px,1fr));
  gap:16px; }
.scene { background:#f7f8fc; border-radius:10px; padding:18px;
  border-left:4px solid #667eea; }
.scene h3 { font-size:15px; margin-bottom:6px; }
.scene p { font-size:13px; color:#666; line-height:1.5; }
.demo { margin-top:20px; }
.demo label { display:block; font-size:13px; color:#666; margin-bottom:5px; }
.inputs { display:grid; grid-template-columns:repeat(4,1fr); gap:12px;
  margin-bottom:20px; }
.inputs input { padding:11px; border:2px solid #e0e0e0; border-radius:8px;
  font-size:14px; width:100%; }
.inputs input:focus { outline:none; border-color:#667eea; }
.predict-btn { background:linear-gradient(135deg,#667eea,#764ba2);
  color:white; border:none; padding:14px 40px; border-radius:8px;
  font-size:16px; cursor:pointer; width:100%; font-weight:600; }
.predict-btn:hover { opacity:.9; }
.predict-btn:disabled { opacity:.5; cursor:not-allowed; }
.result { margin-top:20px; padding:20px; background:#f7f8fc;
  border-radius:10px; font-family:monospace; font-size:14px;
  white-space:pre-wrap; min-height:60px; }
.result.success { border-left:4px solid #4caf50; }
.result.error { border-left:4px solid #f44336; }
.links { display:flex; gap:15px; flex-wrap:wrap; justify-content:center; }
.links a { background:white; color:#667eea; padding:12px 24px;
  border-radius:8px; text-decoration:none; font-weight:600;
  box-shadow:0 4px 15px rgba(0,0,0,.1); }
.links a:hover { transform:translateY(-2px); }
.faq { margin-top:16px; }
.faq-item { padding:14px 0; border-bottom:1px solid #eee; }
.faq-item:last-child { border-bottom:none; }
.faq-item h4 { font-size:14px; color:#333; margin-bottom:6px; }
.faq-item p { font-size:13px; color:#666; line-height:1.6; }
.footer { text-align:center; color:white; margin-top:40px;
  font-size:14px; opacity:.7; }
table { width:100%; border-collapse:collapse; font-size:13px; }
th,td { padding:10px 12px; text-align:left; border-bottom:1px solid #eee; }
th { background:#f7f8fc; font-weight:600; color:#444; }
</style>
</head>
<body>
<div class="container">
  <div class="header">
    <h1>空间动力引擎</h1>
    <p>把 8 个方向的传感器读数，变成 1 个空间情景标签。<br>
       不用训练，不用标注，调 API 就能用。</p>
  </div>

  <div class="card">
    <h2>3 分钟上手 <span class="badge">快速开始</span></h2>
    <div class="steps">

      <div class="step">
        <div class="step-num">1</div>
        <div class="step-body">
          <h3>注册，拿 API Key</h3>
          <p>调一次 /register，系统自动发一个 Key 给你，免费 1000 次/天。</p>
          <div class="code">curl -X POST "http://42.193.123.239:8000/register" \\
  -H "Content-Type: application/json" \\
  -d '{"device_id":"my_robot","hardware_id":"abc123"}'</div>
          <button class="copy-btn" onclick="copyCode(this)">复制</button>
        </div>
      </div>

      <div class="step">
        <div class="step-num">2</div>
        <div class="step-body">
          <h3>调 /predict，拿情景标签</h3>
          <p>输入 8 个方向的读数（0.0=很远，1.0=很近），返回情景标签。</p>
          <div class="code">curl -X POST "http://42.193.123.239:8000/predict" \\
  -H "Content-Type: application/json" \\
  -H "X-API-Key: 你的Key" \\
  -d '{"readings":{"2":0.9,"3":0.5,"6":0.4,"9":0.0,
       "8":0.1,"7":0.0,"4":0.6,"1":0.9}}'</div>
          <button class="copy-btn" onclick="copyCode(this)">复制</button>
        </div>
      </div>

      <div class="step">
        <div class="step-num">3</div>
        <div class="step-body">
          <h3>根据标签，做你的决策</h3>
          <p>返回的 label 是下面 8 种之一，直接用 if/else 接到你的系统里。</p>
          <div class="code">if result["label"] == "corner":
    robot.backward()
    robot.turn(90)
elif result["label"] == "corridor":
    robot.forward()</div>
          <button class="copy-btn" onclick="copyCode(this)">复制</button>
        </div>
      </div>

    </div>
  </div>

  <div class="card">
    <h2>8 个情景标签</h2>
    <table>
      <tr><th>label</th><th>含义</th><th>典型动作</th></tr>
      <tr><td>open</td><td>开阔</td><td>继续前进</td></tr>
      <tr><td>front_wall</td><td>前方墙</td><td>掉头</td></tr>
      <tr><td>left_wall</td><td>左墙</td><td>右转</td></tr>
      <tr><td>right_wall</td><td>右墙</td><td>左转</td></tr>
      <tr><td>corner</td><td>角落</td><td>后退 + 转弯</td></tr>
      <tr><td>corridor</td><td>走廊</td><td>保持前进</td></tr>
      <tr><td>dead_end</td><td>死胡同</td><td>掉头</td></tr>
      <tr><td>door</td><td>门口</td><td>穿过</td></tr>
    </table>
  </div>

  <div class="card">
    <h2>应用场景</h2>
    <div class="scenes">
      <div class="scene"><h3>扫地机器人</h3><p>分角落/沿墙/走廊，避免反复撞墙和漏扫。</p></div>
      <div class="scene"><h3>AGV 仓储</h3><p>识别窄缝/开阔/门口，让小车流畅穿行。</p></div>
      <div class="scene"><h3>无人机避障</h3><p>判断前方障碍，平滑飞行轨迹。</p></div>
      <div class="scene"><h3>游戏 AI</h3><p>判断玩家方位关系，驱动 NPC 行为。</p></div>
      <div class="scene"><h3>创客互动</h3><p>传感器 → 情景 → 灯光/声音/动作。</p></div>
      <div class="scene"><h3>工业监测</h3><p>振动/压力异常，做状态分类。</p></div>
    </div>
  </div>

  <div class="card demo">
    <h2>在线试用 <span class="badge">无需注册</span></h2>
    <p style="color:#666;font-size:14px;margin-bottom:20px;">
      改下面 8 个数字，点「预测」，立即看到结果。
      1.0 = 很近，0.0 = 很远。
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
    <button class="predict-btn" id="btn" onclick="predict()">预测</button>
    <div id="result" class="result">点击预测，结果会显示在这里。</div>
  </div>

  <div class="card">
    <h2>常见问题</h2>
    <div class="faq">
      <div class="faq-item"><h4>免费额度多少？</h4>
        <p>1000 次/天。够开发测试和小规模使用。</p></div>
      <div class="faq-item"><h4>输入是什么？</h4>
        <p>8 个 0.0~1.0 的读数，对应 8 个方向（前、右前、右、右后、后、左后、左、左前）。</p></div>
      <div class="faq-item"><h4>输出是什么？</h4>
        <p>一个情景标签（8 选 1）+ 置信度。标签含义见上方表格。</p></div>
      <div class="faq-item"><h4>需要训练吗？</h4>
        <p>不需要。调 API 就能用，不用标注数据。</p></div>
      <div class="faq-item"><h4>支持什么传感器？</h4>
        <p>任何能输出 8 个方向读数的传感器：超声波、红外、ToF、麦克风阵列等。</p></div>
      <div class="faq-item"><h4>怎么接入我的代码？</h4>
        <p>用 HTTP 调用。Python 用 requests，C++ 用 libcurl，Arduino 用 WiFiClient。</p></div>
    </div>
  </div>

  <div class="card" style="text-align:center;">
    <h2>快速入口</h2>
    <div class="links">
      <a href="/docs" target="_blank">API 文档</a>
      <a href="/health" target="_blank">健康检查</a>
    </div>
  </div>

  <div class="footer">空间动力引擎 · Spatial Dynamics Engine</div>
</div>

<script>
function copyCode(btn) {
  const code = btn.previousElementSibling.textContent;
  navigator.clipboard.writeText(code).then(() => {
    btn.textContent = "已复制";
    setTimeout(() => { btn.textContent = "复制"; }, 1500);
  });
}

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
    let key = localStorage.getItem("sde_demo_key");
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
      localStorage.setItem("sde_demo_key", key);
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

static_dir = os.path.join(BASE, "server/static")
os.makedirs(static_dir, exist_ok=True)
with open(os.path.join(static_dir, "index.html"), "w", encoding="utf-8") as f:
    f.write(HTML)
print("Updated: server/static/index.html")
print("Restart service to apply.")
