import os, re

BASE = os.path.expanduser("~/a9")
APP = os.path.join(BASE, "server/app.py")
STATIC = os.path.join(BASE, "server/static")

# ========== 1. 禁用 Swagger，改成自定义页面 ==========
with open(APP, "r", encoding="utf-8") as f:
    content = f.read()

# 替换 FastAPI 初始化
content = re.sub(
    r'app\s*=\s*FastAPI\([^)]*\)',
    'app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)',
    content,
    count=1,
)

# 替换 / 和 /docs 路由
content = re.sub(
    r'@app\.get\("/",\s*response_class=HTMLResponse,\s*include_in_schema=False\)\s*\ndef index\(\):\s*(?:.|\n)*?(?=\n\n@app\.|\Z)',
    '''@app.get("/", response_class=HTMLResponse, include_in_schema=False)
def index():
    with open("server/static/index.html", "r", encoding="utf-8") as f:
        return f.read()


@app.get("/docs", response_class=HTMLResponse, include_in_schema=False)
def docs_page():
    with open("server/static/docs.html", "r", encoding="utf-8") as f:
        return f.read()
''',
    content,
    count=1,
)

with open(APP, "w", encoding="utf-8") as f:
    f.write(content)
print("app.py updated: Swagger disabled, /docs -> custom page")

# ========== 2. 写中文说明页 ==========
DOCS_HTML = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>API 使用说明 · 空间动力引擎</title>
<style>
:root {
  --bg: #08090a;
  --bg-elev: #0e1011;
  --bg-elev2: #14161a;
  --border: #1c1f22;
  --border-hi: #2a2e33;
  --text: #e8e9ea;
  --text-dim: #8a8d91;
  --text-faint: #5a5d61;
  --accent: #00ff9d;
  --mono: "SF Mono","Monaco","Consolas","Menlo","Roboto Mono",monospace;
}
* { margin:0; padding:0; box-sizing:border-box; }
html { -webkit-font-smoothing:antialiased; }
body {
  font-family:-apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei","Hiragino Sans GB","Segoe UI",sans-serif;
  background:var(--bg); color:var(--text); line-height:1.75; font-size:17px;
  background-image:
    linear-gradient(rgba(255,255,255,0.015) 1px, transparent 1px),
    linear-gradient(90deg, rgba(255,255,255,0.015) 1px, transparent 1px);
  background-size: 48px 48px;
}
.wrap { max-width:900px; margin:0 auto; padding:0 40px; }
nav { border-bottom:1px solid var(--border); padding:24px 0;
  background:rgba(8,9,10,0.85); backdrop-filter:blur(12px);
  position:sticky; top:0; z-index:100; }
nav .inner { display:flex; align-items:center; justify-content:space-between; }
nav .brand { font-size:17px; font-weight:600;
  display:flex; align-items:center; gap:12px; }
nav .brand::before {
  content:""; width:9px; height:9px; border-radius:50%;
  background:var(--accent); box-shadow:0 0 12px var(--accent);
  animation:pulse 2s ease-in-out infinite;
}
@keyframes pulse {
  0%,100% { opacity:1; } 50% { opacity:0.4; }
}
nav a { color:var(--text-dim); text-decoration:none; font-size:15px;
  font-family:var(--mono); transition:color .15s; }
nav a:hover { color:var(--accent); }

.hero { padding:90px 0 60px; }
.hero h1 { font-size:48px; font-weight:500; letter-spacing:-0.03em;
  line-height:1.15; margin-bottom:20px; }
.hero p { font-size:19px; color:var(--text-dim);
  max-width:720px; line-height:1.7; }

section { padding:64px 0; border-bottom:1px solid var(--border); }
section:last-of-type { border-bottom:none; }

h2 { font-size:12px; font-weight:600; letter-spacing:0.18em;
  text-transform:uppercase; color:var(--text-faint);
  margin-bottom:32px; font-family:var(--mono);
  display:flex; align-items:center; gap:14px; }
h2::before {
  content:""; width:24px; height:1px; background:var(--accent);
}
h3 { font-size:24px; font-weight:500; letter-spacing:-0.01em;
  margin-bottom:16px; }
h3 .badge {
  display:inline-block; font-size:11px; font-weight:500;
  background:rgba(0,255,157,0.12); color:var(--accent);
  padding:3px 10px; border-radius:5px; margin-left:10px;
  font-family:var(--mono); letter-spacing:0.08em;
  vertical-align:middle;
}
h3 .badge.dim {
  background:rgba(138,141,145,0.12); color:var(--text-dim);
}

p { color:var(--text-dim); font-size:16px;
  line-height:1.85; margin-bottom:20px; }
p strong { color:var(--text); font-weight:500; }
p code {
  font-family:var(--mono); font-size:14px;
  background:var(--bg-elev); border:1px solid var(--border);
  padding:2px 8px; border-radius:4px; color:var(--accent);
}

.endpoint {
  display:flex; align-items:center; gap:14px;
  background:var(--bg-elev); border:1px solid var(--border);
  border-radius:8px; padding:16px 22px; margin-bottom:28px;
  font-family:var(--mono); font-size:15px;
}
.method {
  font-size:12px; font-weight:600; letter-spacing:0.1em;
  padding:4px 12px; border-radius:5px;
  background:rgba(0,255,157,0.15); color:var(--accent);
}
.endpoint .url { color:var(--text); }

.code {
  background:#040505; color:var(--text); padding:24px 28px;
  border:1px solid var(--border); border-radius:10px;
  font-family:var(--mono); font-size:14px; line-height:1.8;
  overflow-x:auto; white-space:pre; margin-top:16px;
  margin-bottom:12px;
}
.code .k { color:#7dd3fc; }
.code .s { color:var(--accent); }
.code .n { color:#fbbf24; }
.code .c { color:var(--text-faint); }
.copy {
  background:none; border:1px solid var(--border); color:var(--text-dim);
  font-size:12px; cursor:pointer; padding:7px 16px;
  letter-spacing:0.1em; font-family:var(--mono); border-radius:5px;
  transition:all .15s; text-transform:uppercase;
}
.copy:hover { border-color:var(--accent); color:var(--accent); }

.note {
  background:var(--bg-elev); border:1px solid var(--border);
  border-radius:10px; padding:24px 28px; font-size:15px;
  color:var(--text-dim); margin-top:24px; line-height:1.85;
  font-family:var(--mono);
}
.note strong { font-weight:500; color:var(--text); display:block;
  margin-bottom:8px; }
.note.tip { border-left:2px solid var(--accent); }

table { width:100%; border-collapse:collapse; font-size:15px;
  font-family:var(--mono); margin-top:16px; }
th,td { padding:14px 0; text-align:left;
  border-bottom:1px solid var(--border); }
th { font-weight:500; color:var(--text-faint); font-size:12px;
  letter-spacing:0.12em; text-transform:uppercase; }
td:first-child { color:var(--accent); }
td { color:var(--text-dim); }

footer { padding:48px 0; color:var(--text-faint); font-size:13px;
  border-top:1px solid var(--border); font-family:var(--mono); }
footer .row { display:flex; justify-content:space-between;
  align-items:center; }
footer a { color:var(--text-faint); text-decoration:none; }
footer a:hover { color:var(--accent); }

@media (max-width:768px) {
  .wrap { padding:0 24px; }
  .hero h1 { font-size:32px; }
  .hero p { font-size:17px; }
  .hero { padding:60px 0 40px; }
  section { padding:48px 0; }
  h3 { font-size:20px; }
  .code { font-size:12.5px; padding:18px 20px; }
  .endpoint { font-size:13px; padding:14px 16px; }
}
</style>
</head>
<body>

<nav>
  <div class="wrap inner">
    <div class="brand">空间动力引擎</div>
    <div><a href="/">← 回首页</a></div>
  </div>
</nav>

<section class="hero">
  <div class="wrap">
    <h1>API 使用说明</h1>
    <p>三段代码。想直接试，看第一段。<br>
       想正式接入，看第二、三段。</p>
  </div>
</section>

<section>
  <div class="wrap">
    <h2>一 · 先试一试</h2>
    <h3>POST /demo <span class="badge">不需要 Key</span></h3>
    <p>发 8 个数，拿回一个情景标签。复制下面代码，直接运行。</p>

    <div class="code"><span class="k">import</span> requests

r = requests.post(<span class="s">"http://42.193.123.239:8000/demo"</span>,
                  json={<span class="s">"readings"</span>: [<span class="n">0.9</span>, <span class="n">0.5</span>, <span class="n">0.4</span>, <span class="n">0.0</span>,
                                <span class="n">0.1</span>, <span class="n">0.0</span>, <span class="n">0.6</span>, <span class="n">0.9</span>]})

<span class="k">print</span>(r.json())
<span class="c"># → {'label': 'corner', 'confidence': 1.0}</span></div>
    <button class="copy" onclick="copyCode(this)">复制</button>

    <div class="note">
      <strong>输入说明</strong>
      8 个数，对应 8 个方向，按顺序：前、右前、右、右后、后、左后、左、左前。<br>
      每个数 0.0~1.0。<strong style="display:inline;">1.0 = 很近，0.0 = 很远。</strong>
    </div>

    <div class="note tip">
      <strong>输出说明</strong>
      label：8 种之一 — open / front_wall / left_wall / right_wall /
      corner / corridor / dead_end / door<br>
      confidence：置信度，0.0~1.0
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <h2>二 · 正式接入</h2>
    <h3>POST /register <span class="badge dim">拿 Key</span></h3>
    <p>正式接入前，先注册拿一个 API Key。免费 1000 次/天。</p>

    <div class="code"><span class="k">import</span> requests

r = requests.post(<span class="s">"http://42.193.123.239:8000/register"</span>,
                  json={<span class="s">"device_id"</span>: <span class="s">"my_app"</span>,
                        <span class="s">"hardware_id"</span>: <span class="s">"abc123"</span>})

api_key = r.json()[<span class="s">"api_key"</span>]
<span class="k">print</span>(api_key)   <span class="c"># → 'sk_live_xxxxxxxxxxxx'</span></div>
    <button class="copy" onclick="copyCode(this)">复制</button>

    <div class="note">
      <strong>两个字段随便填</strong>
      device_id：给你的设备起个名字，比如 my_robot、web_app。<br>
      hardware_id：一串随机字符，用来绑定设备。<br>
      只要唯一，不重复就行。以后换设备要换 hardware_id。
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <h2>三 · 带着 Key 调用</h2>
    <h3>POST /predict <span class="badge dim">需要 Key</span></h3>
    <p>跟 /demo 一样，只是多了一个 header：<code>X-API-Key</code>。</p>

    <div class="code"><span class="k">import</span> requests

r = requests.post(<span class="s">"http://42.193.123.239:8000/predict"</span>,
                  json={<span class="s">"readings"</span>: [<span class="n">0.9</span>, <span class="n">0.5</span>, <span class="n">0.4</span>, <span class="n">0.0</span>,
                                <span class="n">0.1</span>, <span class="n">0.0</span>, <span class="n">0.6</span>, <span class="n">0.9</span>]},
                  headers={<span class="s">"X-API-Key"</span>: api_key})

<span class="k">print</span>(r.json())
<span class="c"># → {'label': 'corner', 'confidence': 1.0,</span>
<span class="c">#    'usage_today': 1, 'quota': 1000}</span></div>
    <button class="copy" onclick="copyCode(this)">复制</button>

    <div class="note">
      <strong>跟 /demo 的区别</strong>
      /demo 不需要 Key，适合快速测试，不限次数（但请别刷）。<br>
      /predict 需要 Key，每天 1000 次，返回里多了 usage_today 和 quota。
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <h2>四 · 其他语言怎么调</h2>

    <h3>curl</h3>
    <div class="code">curl -X POST <span class="s">"http://42.193.123.239:8000/demo"</span> \\
  -H <span class="s">"Content-Type: application/json"</span> \\
  -d <span class="s">'{"readings":[0.9,0.5,0.4,0.0,0.1,0.0,0.6,0.9]}'</span></div>
    <button class="copy" onclick="copyCode(this)">复制</button>

    <h3 style="margin-top:40px;">JavaScript</h3>
    <div class="code"><span class="k">const</span> r = <span class="k">await</span> fetch(<span class="s">"http://42.193.123.239:8000/demo"</span>, {
  method: <span class="s">"POST"</span>,
  headers: {<span class="s">"Content-Type"</span>: <span class="s">"application/json"</span>},
  body: JSON.stringify({readings: [<span class="n">0.9</span>,<span class="n">0.5</span>,<span class="n">0.4</span>,<span class="n">0.0</span>,<span class="n">0.1</span>,<span class="n">0.0</span>,<span class="n">0.6</span>,<span class="n">0.9</span>]})
});
<span class="k">const</span> data = <span class="k">await</span> r.json();
console.log(data);  <span class="c">// {label: "corner", confidence: 1.0}</span></div>
    <button class="copy" onclick="copyCode(this)">复制</button>
  </div>
</section>

<section>
  <div class="wrap">
    <h2>五 · 常见问题</h2>

    <p><strong>我的传感器读数不是 0~1 怎么办？</strong><br>
    转换一下。距离越近越接近 1，越远越接近 0。<br>
    公式：<code>1.0 - (distance - 2) / 198</code>（假设传感器范围 2~200cm）。</p>

    <p><strong>返回的 label 是什么意思？</strong></p>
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

    <p style="margin-top:32px;"><strong>key 丢了怎么办？</strong><br>
    重新调一次 <code>/register</code>，会给你发一个新的。</p>

    <p><strong>免费额度用完了？</strong><br>
    会返回 429。第二天自动恢复。或者联系邮箱申请提额。</p>
  </div>
</section>

<footer>
  <div class="wrap">
    <div class="row">
      <div>空间动力引擎 · API 说明</div>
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
</script>
</body>
</html>
"""

with open(os.path.join(STATIC, "docs.html"), "w", encoding="utf-8") as f:
    f.write(DOCS_HTML)
print("Created: server/static/docs.html")

print("")
print("Done. Restart service.")
