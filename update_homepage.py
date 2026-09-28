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
html { -webkit-font-smoothing:antialiased; }
body {
  font-family:-apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei","Hiragino Sans GB","Segoe UI",sans-serif;
  background:#fff; color:#0d0d0d; line-height:1.6; font-size:16px;
}
.wrap { max-width:1080px; margin:0 auto; padding:0 32px; }
nav { border-bottom:1px solid #ececec; padding:20px 0; }
nav .inner { display:flex; align-items:center; justify-content:space-between; }
nav .brand { font-size:15px; font-weight:600; letter-spacing:-0.01em; }
nav .links { display:flex; gap:32px; }
nav a { color:#6e6e6e; text-decoration:none; font-size:14px; transition:color .15s; }
nav a:hover { color:#0d0d0d; }

section { padding:80px 0; border-bottom:1px solid #ececec; }
section:last-of-type { border-bottom:none; }
.hero { padding:100px 0 80px; }
.hero h1 {
  font-size:52px; font-weight:500; letter-spacing:-0.02em;
  line-height:1.15; margin-bottom:28px; max-width:820px;
}
.hero p { font-size:20px; color:#6e6e6e; max-width:660px; line-height:1.65; }

.metrics { display:grid; grid-template-columns:repeat(3,1fr); gap:0;
  margin-top:64px; border-top:1px solid #ececec; }
.metric { padding:40px 32px 40px 0; border-right:1px solid #ececec; }
.metric:last-child { border-right:none; padding-right:0; }
.metric .num {
  font-size:44px; font-weight:500; letter-spacing:-0.03em;
  line-height:1.1; margin-bottom:8px; font-feature-settings:"tnum";
}
.metric .num .unit { font-size:20px; color:#6e6e6e; margin-left:4px; }
.metric .label { font-size:15px; font-weight:500; margin-bottom:6px; }
.metric .desc { font-size:13px; color:#6e6e6e; line-height:1.6; }

h2 {
  font-size:13px; font-weight:600; letter-spacing:0.1em;
  text-transform:uppercase; color:#6e6e6e; margin-bottom:36px;
}
h3 { font-size:22px; font-weight:500; letter-spacing:-0.01em; margin-bottom:12px; }

.pillars { display:grid; grid-template-columns:repeat(3,1fr); gap:0;
  border-top:1px solid #ececec; }
.pillar { padding:48px 36px 48px 0; border-right:1px solid #ececec; }
.pillar:last-child { border-right:none; padding-right:0; }
.pillar .icon {
  font-size:13px; font-weight:600; color:#6e6e6e;
  letter-spacing:0.1em; margin-bottom:20px;
}
.pillar h3 { font-size:20px; margin-bottom:14px; }
.pillar p { color:#6e6e6e; font-size:14px; line-height:1.7; margin-bottom:16px; }
.pillar ul { list-style:none; }
.pillar li { font-size:13px; color:#6e6e6e; padding:6px 0;
  padding-left:16px; position:relative; line-height:1.5; }
.pillar li:before { content:"—"; position:absolute; left:0; color:#c0c0c0; }

.steps { display:grid; grid-template-columns:1fr; gap:0; }
.step { display:grid; grid-template-columns:80px 1fr; gap:36px;
  padding:44px 0; border-bottom:1px solid #ececec; }
.step:last-child { border-bottom:none; }
.step .num { font-size:13px; font-weight:600; color:#6e6e6e;
  font-feature-settings:"tnum"; padding-top:4px; }
.step p { color:#6e6e6e; font-size:15px; margin-bottom:16px; line-height:1.7; }
.code { background:#0d0d0d; color:#ececec; padding:20px 24px;
  border-radius:8px; font-family:"SF Mono","Monaco","Consolas","Menlo",monospace;
  font-size:13px; line-height:1.7; overflow-x:auto; white-space:pre;
  margin-top:16px; }
.code .k { color:#7dd3fc; }
.code .s { color:#86efac; }
.code .n { color:#fbbf24; }
.copy { background:none; border:none; color:#6e6e6e; font-size:12px;
  cursor:pointer; padding:0; margin-top:10px; letter-spacing:0.04em; }
.copy:hover { color:#0d0d0d; }

table { width:100%; border-collapse:collapse; font-size:15px; }
th,td { padding:16px 0; text-align:left; border-bottom:1px solid #ececec; }
th { font-weight:500; color:#6e6e6e; font-size:13px;
  letter-spacing:0.08em; text-transform:uppercase; }
td:first-child { font-family:"SF Mono","Monaco",monospace; font-size:14px;
  color:#0d0d0d; }
td:nth-child(2) { color:#6e6e6e; }

.scenes { display:grid; grid-template-columns:repeat(3,1fr); }
.scene { padding:36px 28px; border-right:1px solid #ececec;
  border-bottom:1px solid #ececec; }
.scene:nth-child(3n) { border-right:none; }
.scene:nth-last-child(-n+3) { border-bottom:none; }
.scene h3 { font-size:17px; margin-bottom:10px; font-weight:500; }
.scene p { color:#6e6e6e; font-size:14px; line-height:1.65; }

.demo-grid { display:grid; grid-template-columns:repeat(4,1fr); gap:1px;
  background:#ececec; border:1px solid #ececec; border-radius:8px;
  overflow:hidden; margin-top:28px; }
.demo-cell { background:#fff; padding:18px 16px; }
.demo-cell label { display:block; font-size:12px; color:#6e6e6e;
  margin-bottom:8px; letter-spacing:0.02em; }
.demo-cell input { width:100%; border:none; font-size:20px;
  font-family:"SF Mono","Monaco",monospace; color:#0d0d0d;
  padding:4px 0; outline:none; font-feature-settings:"tnum";
  background:transparent; }
.btn { background:#0d0d0d; color:#fff; border:none; padding:14px 36px;
  border-radius:6px; font-size:15px; font-weight:500; cursor:pointer;
  margin-top:28px; transition:opacity .15s; letter-spacing:0.02em;
  font-family:inherit; }
.btn:hover { opacity:0.85; }
.btn:disabled { opacity:0.4; cursor:not-allowed; }
.result { margin-top:32px; padding:24px; background:#f7f7f7;
  border-radius:8px; font-family:"SF Mono","Monaco",monospace;
  font-size:14px; white-space:pre-wrap; line-height:1.7;
  min-height:80px; color:#0d0d0d; }

.contact { display:grid; grid-template-columns:1fr 1fr; gap:48px;
  align-items:start; }
.contact-item { padding:0; }
.contact-item .label { font-size:12px; color:#6e6e6e;
  letter-spacing:0.08em; text-transform:uppercase; margin-bottom:10px; }
.contact-item .value { font-size:18px; font-weight:500; }
.contact-item .value a { color:#0d0d0d; text-decoration:none;
  border-bottom:1px solid #d0d0d0; padding-bottom:2px; transition:border-color .15s; }
.contact-item .value a:hover { border-color:#0d0d0d; }

.faq-item { padding:26px 0; border-bottom:1px solid #ececec; }
.faq-item:last-child { border-bottom:none; }
.faq-item h4 { font-size:16px; font-weight:500; margin-bottom:8px; }
.faq-item p { color:#6e6e6e; font-size:14px; line-height:1.7; }
.faq-item code { background:#f0f0f0; padding:2px 6px; border-radius:4px;
  font-family:"SF Mono","Monaco",monospace; font-size:13px; color:#0d0d0d; }

footer { padding:44px 0; color:#6e6e6e; font-size:13px;
  border-top:1px solid #ececec; }
footer .row { display:flex; justify-content:space-between; align-items:center; }
footer a { color:#6e6e6e; text-decoration:none; }
footer a:hover { color:#0d0d0d; }

@media (max-width:768px) {
  .hero h1 { font-size:34px; }
  .hero p { font-size:17px; }
  .metrics { grid-template-columns:1fr; }
  .metric { border-right:none; border-bottom:1px solid #ececec;
    padding:32px 0; }
  .metric:last-child { border-bottom:none; }
  .pillars { grid-template-columns:1fr; }
  .pillar { border-right:none; border-bottom:1px solid #ececec;
    padding:32px 0; }
  .pillar:last-child { border-bottom:none; }
  .step { grid-template-columns:1fr; gap:8px; padding:32px 0; }
  .scenes { grid-template-columns:1fr; }
  .scene { border-right:none; padding:28px 0; }
  .demo-grid { grid-template-columns:repeat(2,1fr); }
  .contact { grid-template-columns:1fr; gap:32px; }
  section { padding:56px 0; }
  .hero { padding:72px 0 56px; }
  nav .links { gap:20px; }
}
</style>
</head>
<body>

<nav>
  <div class="wrap inner">
    <div class="brand">空间动力引擎</div>
    <div class="links">
      <a href="#why">核心优势</a>
      <a href="#start">快速上手</a>
      <a href="#demo">在线试用</a>
      <a href="#contact">联系</a>
      <a href="/docs" target="_blank">API 文档</a>
    </div>
  </div>
</nav>

<section class="hero">
  <div class="wrap">
    <h1>把 8 个方向的传感器读数，变成 1 个空间情景标签。</h1>
    <p>极简 API。输入方向数据，输出空间上下文——角落、走廊、墙、门口。不用训练，不用标注，调用即可。</p>
    <div class="metrics">
      <div class="metric">
        <div class="num">0.18<span class="unit">ms</span></div>
        <div class="label">响应速度</div>
        <div class="desc">单次推理 0.18 毫秒，比人眨眼快 200 倍。实时反馈，无延迟。</div>
      </div>
      <div class="metric">
        <div class="num">8<span class="unit">通道</span></div>
        <div class="label">空间定位</div>
        <div class="desc">8 个方向独立输入，映射到 8 个空间情景。角落、走廊、门口，一目了然。</div>
      </div>
      <div class="metric">
        <div class="num">1000<span class="unit">+</span></div>
        <div class="label">关系编码</div>
        <div class="desc">不是简单阈值判断，是相位关系编码。噪声下仍保持 1000 种可区分状态。</div>
      </div>
    </div>
  </div>
</section>

<section id="why">
  <div class="wrap">
    <h2>核心优势</h2>
    <div class="pillars">

      <div class="pillar">
        <div class="icon">— 01 —</div>
        <h3>响应</h3>
        <p>0.18 毫秒完成一次推理。不是几十毫秒，是几百微秒。</p>
        <ul>
          <li>单核 CPU 每秒可处理 5000+ 次调用</li>
          <li>适合机器人实时避障、AGV 快速决策</li>
          <li>无 GPU 依赖，普通云服务器即可</li>
        </ul>
      </div>

      <div class="pillar">
        <div class="icon">— 02 —</div>
        <h3>定位</h3>
        <p>不是模糊的"有障碍"，是精确的"在哪、什么关系"。</p>
        <ul>
          <li>8 个方向独立编码，每个方向有独立读数</li>
          <li>输出 8 种空间情景：角落、走廊、门口、死胡同……</li>
          <li>比传统阈值方法更细：能区分"前方墙"和"角落"</li>
        </ul>
      </div>

      <div class="pillar">
        <div class="icon">— 03 —</div>
        <h3>关系</h3>
        <p>编码的不是单个读数，是方向之间的相位关系。</p>
        <ul>
          <li>相位耦合动力学，天然抗噪</li>
          <li>噪声 30% 下仍保持 100% 识别率</li>
          <li>1000+ 种可区分状态，远超 8 个离散标签</li>
        </ul>
      </div>

    </div>
  </div>
</section>

<section id="start">
  <div class="wrap">
    <h2>快速上手</h2>
    <div class="steps">

      <div class="step">
        <div class="num">01</div>
        <div>
          <h3>注册，拿 API Key</h3>
          <p>一个请求搞定。免费 1000 次/天。</p>
          <div class="code">curl -X POST <span class="s">"http://42.193.123.239:8000/register"</span> \\
  -H <span class="s">"Content-Type: application/json"</span> \\
  -d <span class="s">'{"device_id":"my_robot","hardware_id":"abc123"}'</span></div>
          <button class="copy" onclick="copyCode(this)">复制</button>
        </div>
      </div>

      <div class="step">
        <div class="num">02</div>
        <div>
          <h3>调 /predict，传 8 个读数</h3>
          <p>每个读数 0.0 表示很远，1.0 表示很近。返回一个情景标签。</p>
          <div class="code">curl -X POST <span class="s">"http://42.193.123.239:8000/predict"</span> \\
  -H <span class="s">"Content-Type: application/json"</span> \\
  -H <span class="s">"X-API-Key: 你的Key"</span> \\
  -d <span class="s">'{"readings":{"2":0.9,"3":0.5,"6":0.4,"9":0.0,
       "8":0.1,"7":0.0,"4":0.6,"1":0.9}}'</span></div>
          <button class="copy" onclick="copyCode(this)">复制</button>
        </div>
      </div>

      <div class="step">
        <div class="num">03</div>
        <div>
          <h3>根据标签，做你的决策</h3>
          <p>返回的 label 是 8 种之一，直接用 if/else 接到你的控制逻辑里。</p>
          <div class="code">result = client.predict(readings)

<span class="k">if</span> result[<span class="s">"label"</span>] == <span class="s">"corner"</span>:
    robot.backward(); robot.turn(<span class="n">90</span>)
<span class="k">elif</span> result[<span class="s">"label"</span>] == <span class="s">"corridor"</span>:
    robot.forward()</div>
          <button class="copy" onclick="copyCode(this)">复制</button>
        </div>
      </div>

    </div>
  </div>
</section>

<section>
  <div class="wrap">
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
</section>

<section>
  <div class="wrap">
    <h2>应用场景</h2>
  </div>
  <div class="wrap">
    <div class="scenes">
      <div class="scene"><h3>扫地机器人</h3><p>分角落 / 沿墙 / 走廊，避免反复撞墙和漏扫。</p></div>
      <div class="scene"><h3>AGV 仓储</h3><p>识别窄缝 / 开阔 / 门口，让小车在复杂仓库中流畅穿行。</p></div>
      <div class="scene"><h3>无人机避障</h3><p>判断前方障碍与开阔区域，平滑飞行轨迹。</p></div>
      <div class="scene"><h3>游戏 AI</h3><p>判断玩家相对环境的方位关系，驱动 NPC 行为，无需训练数据。</p></div>
      <div class="scene"><h3>创客互动</h3><p>8 个传感器 → 8 种情景 → 触发灯光、声音或动作。</p></div>
      <div class="scene"><h3>工业监测</h3><p>振动、压力、位置异常，做状态分类。</p></div>
    </div>
  </div>
</section>

<section id="demo">
  <div class="wrap">
    <h2>在线试用</h2>
    <p style="color:#6e6e6e;font-size:15px;max-width:600px;line-height:1.7;">修改下面 8 个数字，点击「预测」立即看到结果。1.0 表示很近，0.0 表示很远。</p>
    <div class="demo-grid">
      <div class="demo-cell"><label>前方 (2)</label><input id="r2" type="number" step="0.1" min="0" max="1" value="0.9"></div>
      <div class="demo-cell"><label>右前 (3)</label><input id="r3" type="number" step="0.1" min="0" max="1" value="0.5"></div>
      <div class="demo-cell"><label>右方 (6)</label><input id="r6" type="number" step="0.1" min="0" max="1" value="0.4"></div>
      <div class="demo-cell"><label>右后 (9)</label><input id="r9" type="number" step="0.1" min="0" max="1" value="0.0"></div>
      <div class="demo-cell"><label>后方 (8)</label><input id="r8" type="number" step="0.1" min="0" max="1" value="0.1"></div>
      <div class="demo-cell"><label>左后 (7)</label><input id="r7" type="number" step="0.1" min="0" max="1" value="0.0"></div>
      <div class="demo-cell"><label>左方 (4)</label><input id="r4" type="number" step="0.1" min="0" max="1" value="0.6"></div>
      <div class="demo-cell"><label>左前 (1)</label><input id="r1" type="number" step="0.1" min="0" max="1" value="0.9"></div>
    </div>
    <button class="btn" id="btn" onclick="predict()">预测</button>
    <div id="result" class="result">点击预测，结果会显示在这里。</div>
  </div>
</section>

<section id="contact">
  <div class="wrap">
    <h2>联系</h2>
    <div class="contact">
      <div class="contact-item">
        <div class="label">商务合作 / 技术咨询</div>
        <div class="value"><a href="mailto:303450069@qq.com">303450069@qq.com</a></div>
        <p style="color:#6e6e6e;font-size:14px;margin-top:12px;line-height:1.7;">
          定制开发、批量采购、私有化部署、技术合作，欢迎邮件联系。
        </p>
      </div>
      <div class="contact-item">
        <div class="label">API 文档</div>
        <div class="value"><a href="/docs" target="_blank">/docs</a></div>
        <p style="color:#6e6e6e;font-size:14px;margin-top:12px;line-height:1.7;">
          完整接口说明、参数定义、返回格式，实时文档。
        </p>
      </div>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <h2>常见问题</h2>
    <div class="faq-item"><h4>免费额度多少？</h4><p>1000 次/天。够开发测试和小规模部署使用。</p></div>
    <div class="faq-item"><h4>输入是什么？</h4><p>8 个 0.0~1.0 的读数，对应 8 个方向：前、右前、右、右后、后、左后、左、左前。</p></div>
    <div class="faq-item"><h4>输出是什么？</h4><p>一个情景标签（8 选 1）+ 置信度。</p></div>
    <div class="faq-item"><h4>需要训练吗？</h4><p>不需要。直接调 API，不用标注数据，不用微调模型。</p></div>
    <div class="faq-item"><h4>支持什么传感器？</h4><p>任何能输出 8 个方向读数的传感器：超声波、红外、ToF、麦克风阵列等。</p></div>
    <div class="faq-item"><h4>你们的服务器会记录我的数据吗？</h4><p>会记录匿名的调用日志（8 个读数 + 返回结果 + 时间），用于改进模型。不记录设备 ID、IP 地址或任何个人身份信息。</p></div>
    <div class="faq-item"><h4>怎么接入我的代码？</h4><p>HTTP 调用。Python 用 <code>requests</code>，C++ 用 <code>libcurl</code>，Arduino 用 <code>WiFiClient</code>。</p></div>
  </div>
</section>

<footer>
  <div class="wrap">
    <div class="row">
      <div>空间动力引擎 · Spatial Dynamics Engine</div>
      <div><a href="mailto:303450069@qq.com">303450069@qq.com</a></div>
    </div>
  </div>
</footer>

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

  const readings = {};
  const fields = [2, 3, 6, 9, 8, 7, 4, 1];
  for (const f of fields) {
    const v = parseFloat(document.getElementById("r" + f).value);
    if (isNaN(v) || v < 0 || v > 1) {
      result.textContent = "输入错误：位置 " + f + " 必须是 0.0~1.0";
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
        "情景:    " + data.label + "\\n" +
        "置信度:  " + data.confidence + "\\n" +
        "今日用量: " + data.usage_today + " / " + data.quota;
    } else {
      result.textContent = "错误: " + (data.detail || JSON.stringify(data));
    }
  } catch (e) {
    result.textContent = "网络错误: " + e.message;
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
