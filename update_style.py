import os

BASE = os.path.expanduser("~/a9")
HTML = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Spatial Dynamics Engine</title>
<style>
* { margin:0; padding:0; box-sizing:border-box; }
html { -webkit-font-smoothing:antialiased; }
body {
  font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","Helvetica Neue",Arial,sans-serif;
  background:#fff; color:#0d0d0d; line-height:1.5; font-size:16px;
}
.wrap { max-width:1080px; margin:0 auto; padding:0 32px; }
nav {
  border-bottom:1px solid #ececec; padding:20px 0;
  display:flex; align-items:center; justify-content:space-between;
}
nav .brand { font-size:15px; font-weight:600; letter-spacing:-0.01em; }
nav .links { display:flex; gap:28px; }
nav a { color:#6e6e6e; text-decoration:none; font-size:14px; transition:color .15s; }
nav a:hover { color:#0d0d0d; }

section { padding:80px 0; border-bottom:1px solid #ececec; }
section:last-of-type { border-bottom:none; }
.hero { padding:120px 0 100px; }
.hero h1 {
  font-size:56px; font-weight:500; letter-spacing:-0.03em;
  line-height:1.08; margin-bottom:24px; max-width:820px;
}
.hero p { font-size:20px; color:#6e6e6e; max-width:640px; line-height:1.55; }

h2 {
  font-size:13px; font-weight:600; letter-spacing:0.08em;
  text-transform:uppercase; color:#6e6e6e; margin-bottom:32px;
}
h3 { font-size:22px; font-weight:500; letter-spacing:-0.01em; margin-bottom:12px; }

.steps { display:grid; grid-template-columns:1fr; gap:0; }
.step {
  display:grid; grid-template-columns:80px 1fr; gap:32px;
  padding:40px 0; border-bottom:1px solid #ececec;
}
.step:last-child { border-bottom:none; }
.step .num {
  font-size:13px; font-weight:600; color:#6e6e6e;
  font-feature-settings:"tnum";
}
.step p { color:#6e6e6e; font-size:15px; margin-bottom:16px; }
.code {
  background:#0d0d0d; color:#ececec; padding:20px 24px;
  border-radius:8px; font-family:"SF Mono","Monaco","Consolas",monospace;
  font-size:13px; line-height:1.65; overflow-x:auto; white-space:pre;
  margin-top:16px;
}
.code .k { color:#7dd3fc; }
.code .s { color:#86efac; }
.code .n { color:#fbbf24; }
.code .c { color:#737373; }
.copy {
  background:none; border:none; color:#6e6e6e; font-size:12px;
  cursor:pointer; padding:0; margin-top:8px; letter-spacing:0.02em;
}
.copy:hover { color:#0d0d0d; }

table { width:100%; border-collapse:collapse; font-size:15px; }
th,td { padding:16px 0; text-align:left; border-bottom:1px solid #ececec; }
th { font-weight:500; color:#6e6e6e; font-size:13px;
  letter-spacing:0.04em; text-transform:uppercase; }
td:first-child { font-family:"SF Mono","Monaco",monospace; font-size:14px;
  color:#0d0d0d; }

.scenes { display:grid; grid-template-columns:repeat(3,1fr); gap:0; }
.scene { padding:32px 24px; border-right:1px solid #ececec;
  border-bottom:1px solid #ececec; }
.scene:nth-child(3n) { border-right:none; }
.scene:nth-last-child(-n+3) { border-bottom:none; }
.scene h3 { font-size:17px; margin-bottom:8px; }
.scene p { color:#6e6e6e; font-size:14px; line-height:1.55; }

.demo-grid { display:grid; grid-template-columns:repeat(4,1fr); gap:1px;
  background:#ececec; border:1px solid #ececec; border-radius:8px;
  overflow:hidden; margin-top:24px; }
.demo-cell { background:#fff; padding:16px; }
.demo-cell label { display:block; font-size:12px; color:#6e6e6e;
  margin-bottom:6px; letter-spacing:0.02em; }
.demo-cell input {
  width:100%; border:none; font-size:20px; font-family:"SF Mono","Monaco",monospace;
  color:#0d0d0d; padding:4px 0; outline:none; font-feature-settings:"tnum";
  background:transparent;
}
.demo-cell input:focus { color:#0d0d0d; }
.btn {
  background:#0d0d0d; color:#fff; border:none; padding:14px 32px;
  border-radius:6px; font-size:15px; font-weight:500; cursor:pointer;
  margin-top:24px; transition:opacity .15s; letter-spacing:-0.01em;
}
.btn:hover { opacity:0.85; }
.btn:disabled { opacity:0.4; cursor:not-allowed; }
.result {
  margin-top:32px; padding:24px; background:#f7f7f7; border-radius:8px;
  font-family:"SF Mono","Monaco",monospace; font-size:14px;
  white-space:pre-wrap; line-height:1.65; min-height:80px; color:#0d0d0d;
}

.faq-item { padding:24px 0; border-bottom:1px solid #ececec; }
.faq-item:last-child { border-bottom:none; }
.faq-item h4 { font-size:16px; font-weight:500; margin-bottom:8px; }
.faq-item p { color:#6e6e6e; font-size:14px; line-height:1.6; }

footer { padding:40px 0; color:#6e6e6e; font-size:13px;
  border-top:1px solid #ececec; }
footer .row { display:flex; justify-content:space-between; align-items:center; }

@media (max-width:768px) {
  .hero h1 { font-size:36px; }
  .hero p { font-size:17px; }
  .step { grid-template-columns:1fr; gap:12px; }
  .scenes { grid-template-columns:1fr; }
  .scene { border-right:none; }
  .demo-grid { grid-template-columns:repeat(2,1fr); }
  section { padding:56px 0; }
  .hero { padding:80px 0 60px; }
}
</style>
</head>
<body>

<nav>
  <div class="wrap" style="display:flex;align-items:center;justify-content:space-between;">
    <div class="brand">Spatial Dynamics Engine</div>
    <div class="links">
      <a href="#start">Quickstart</a>
      <a href="#scenes">Scenes</a>
      <a href="#demo">Demo</a>
      <a href="/docs" target="_blank">API Reference</a>
    </div>
  </div>
</nav>

<section class="hero">
  <div class="wrap">
    <h1>Turn 8 sensor readings into one spatial scene.</h1>
    <p>A minimal API that maps direction data to spatial context — corners, corridors, walls, openings. No training. No labels. Just call it.</p>
  </div>
</section>

<section id="start">
  <div class="wrap">
    <h2>Quickstart</h2>
    <div class="steps">

      <div class="step">
        <div class="num">01</div>
        <div>
          <h3>Register and get an API key</h3>
          <p>One request. You get a free key with 1,000 calls per day.</p>
          <div class="code">curl -X POST <span class="s">"http://42.193.123.239:8000/register"</span> \\
  -H <span class="s">"Content-Type: application/json"</span> \\
  -d <span class="s">'{"device_id":"my_robot","hardware_id":"abc123"}'</span></div>
          <button class="copy" onclick="copyCode(this)">copy</button>
        </div>
      </div>

      <div class="step">
        <div class="num">02</div>
        <div>
          <h3>Call /predict with 8 readings</h3>
          <p>Each reading is 0.0 (far) to 1.0 (near). The response is a scene label.</p>
          <div class="code">curl -X POST <span class="s">"http://42.193.123.239:8000/predict"</span> \\
  -H <span class="s">"Content-Type: application/json"</span> \\
  -H <span class="s">"X-API-Key: YOUR_KEY"</span> \\
  -d <span class="s">'{"readings":{"2":0.9,"3":0.5,"6":0.4,"9":0.0,
       "8":0.1,"7":0.0,"4":0.6,"1":0.9}}'</span></div>
          <button class="copy" onclick="copyCode(this)">copy</button>
        </div>
      </div>

      <div class="step">
        <div class="num">03</div>
        <div>
          <h3>Route your logic on the label</h3>
          <p>Eight possible labels. Use them directly in your control flow.</p>
          <div class="code">result = client.predict(readings)

<span class="k">if</span> result[<span class="s">"label"</span>] == <span class="s">"corner"</span>:
    robot.backward(); robot.turn(<span class="n">90</span>)
<span class="k">elif</span> result[<span class="s">"label"</span>] == <span class="s">"corridor"</span>:
    robot.forward()</div>
          <button class="copy" onclick="copyCode(this)">copy</button>
        </div>
      </div>

    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <h2>Labels</h2>
    <table>
      <tr><th>label</th><th>meaning</th><th>typical action</th></tr>
      <tr><td>open</td><td>Open space</td><td>Continue forward</td></tr>
      <tr><td>front_wall</td><td>Wall ahead</td><td>Turn around</td></tr>
      <tr><td>left_wall</td><td>Wall on left</td><td>Turn right</td></tr>
      <tr><td>right_wall</td><td>Wall on right</td><td>Turn left</td></tr>
      <tr><td>corner</td><td>Corner</td><td>Back up and turn</td></tr>
      <tr><td>corridor</td><td>Corridor</td><td>Keep going</td></tr>
      <tr><td>dead_end</td><td>Dead end</td><td>Turn around</td></tr>
      <tr><td>door</td><td>Doorway</td><td>Pass through</td></tr>
    </table>
  </div>
</section>

<section id="scenes">
  <div class="wrap">
    <h2>Applications</h2>
  </div>
  <div class="wrap">
    <div class="scenes">
      <div class="scene"><h3>Robot vacuums</h3><p>Distinguish corners, walls, and corridors. Stop bumping and missing spots.</p></div>
      <div class="scene"><h3>AGVs</h3><p>Recognize narrow gaps, open aisles, and doorways in dense warehouses.</p></div>
      <div class="scene"><h3>Drones</h3><p>Judge obstacle direction and open space. Smoother flight paths.</p></div>
      <div class="scene"><h3>Game AI</h3><p>Classify player position relative to the environment. No training data needed.</p></div>
      <div class="scene"><h3>Interactive art</h3><p>8 sensors → 8 scenes → trigger light, sound, or motion.</p></div>
      <div class="scene"><h3>Industrial monitoring</h3><p>Vibration, pressure, and position anomalies as state classification.</p></div>
    </div>
  </div>
</section>

<section id="demo">
  <div class="wrap">
    <h2>Try it</h2>
    <p style="color:#6e6e6e;font-size:15px;max-width:560px;">Edit the eight readings below and hit predict. 1.0 means near, 0.0 means far.</p>
    <div class="demo-grid">
      <div class="demo-cell"><label>Front (2)</label><input id="r2" type="number" step="0.1" min="0" max="1" value="0.9"></div>
      <div class="demo-cell"><label>Front-right (3)</label><input id="r3" type="number" step="0.1" min="0" max="1" value="0.5"></div>
      <div class="demo-cell"><label>Right (6)</label><input id="r6" type="number" step="0.1" min="0" max="1" value="0.4"></div>
      <div class="demo-cell"><label>Back-right (9)</label><input id="r9" type="number" step="0.1" min="0" max="1" value="0.0"></div>
      <div class="demo-cell"><label>Back (8)</label><input id="r8" type="number" step="0.1" min="0" max="1" value="0.1"></div>
      <div class="demo-cell"><label>Back-left (7)</label><input id="r7" type="number" step="0.1" min="0" max="1" value="0.0"></div>
      <div class="demo-cell"><label>Left (4)</label><input id="r4" type="number" step="0.1" min="0" max="1" value="0.6"></div>
      <div class="demo-cell"><label>Front-left (1)</label><input id="r1" type="number" step="0.1" min="0" max="1" value="0.9"></div>
    </div>
    <button class="btn" id="btn" onclick="predict()">Predict</button>
    <div id="result" class="result">Result will appear here.</div>
  </div>
</section>

<section>
  <div class="wrap">
    <h2>FAQ</h2>
    <div class="faq-item"><h4>How much is free?</h4><p>1,000 calls per day. Enough for development and small deployments.</p></div>
    <div class="faq-item"><h4>What is the input?</h4><p>Eight readings in 0.0–1.0, one per direction: front, front-right, right, back-right, back, back-left, left, front-left.</p></div>
    <div class="faq-item"><h4>What is the output?</h4><p>A single scene label (one of eight) plus a confidence score.</p></div>
    <div class="faq-item"><h4>Do I need to train anything?</h4><p>No. Call the API directly. No labels, no fine-tuning.</p></div>
    <div class="faq-item"><h4>Which sensors work?</h4><p>Any sensor that outputs eight directional readings — ultrasonic, infrared, ToF, microphone arrays.</p></div>
    <div class="faq-item"><h4>How do I integrate it?</h4><p>Over HTTP. <code>requests</code> in Python, <code>libcurl</code> in C++, <code>WiFiClient</code> on Arduino.</p></div>
  </div>
</section>

<footer>
  <div class="wrap">
    <div class="row">
      <div>Spatial Dynamics Engine</div>
      <div><a href="/docs" target="_blank" style="color:#6e6e6e;text-decoration:none;">API Reference</a></div>
    </div>
  </div>
</footer>

<script>
function copyCode(btn) {
  const code = btn.previousElementSibling.textContent;
  navigator.clipboard.writeText(code).then(() => {
    btn.textContent = "copied";
    setTimeout(() => { btn.textContent = "copy"; }, 1500);
  });
}

async function predict() {
  const btn = document.getElementById("btn");
  const result = document.getElementById("result");
  btn.disabled = true;
  result.textContent = "Computing...";

  const readings = {};
  const fields = [2, 3, 6, 9, 8, 7, 4, 1];
  for (const f of fields) {
    const v = parseFloat(document.getElementById("r" + f).value);
    if (isNaN(v) || v < 0 || v > 1) {
      result.textContent = "Invalid input at position " + f + ". Must be 0.0–1.0.";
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
        "scene:      " + data.label + "\\n" +
        "confidence: " + data.confidence + "\\n" +
        "usage:      " + data.usage_today + " / " + data.quota;
    } else {
      result.textContent = "Error: " + (data.detail || JSON.stringify(data));
    }
  } catch (e) {
    result.textContent = "Network error: " + e.message;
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
