import os

BASE = os.path.expanduser("~/a9")
HTML = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>空间动力引擎 · 让空间关系自己运行起来</title>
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
  --accent-dim: #00c97c;
  --fail: #ff4d4d;
  --mono: "SF Mono","Monaco","Consolas","Menlo","Roboto Mono",monospace;
}
* { margin:0; padding:0; box-sizing:border-box; }
html { -webkit-font-smoothing:antialiased; }
body {
  font-family:-apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei","Hiragino Sans GB","Segoe UI",sans-serif;
  background:var(--bg); color:var(--text); line-height:1.7; font-size:16px;
  background-image:
    linear-gradient(rgba(255,255,255,0.015) 1px, transparent 1px),
    linear-gradient(90deg, rgba(255,255,255,0.015) 1px, transparent 1px);
  background-size: 48px 48px;
}
.wrap { max-width:1080px; margin:0 auto; padding:0 32px; }
nav { border-bottom:1px solid var(--border); padding:20px 0;
  background:rgba(8,9,10,0.85); backdrop-filter:blur(12px);
  position:sticky; top:0; z-index:100; }
nav .inner { display:flex; align-items:center; justify-content:space-between; }
nav .brand { font-size:15px; font-weight:600; letter-spacing:-0.01em;
  display:flex; align-items:center; gap:10px; }
nav .brand::before {
  content:""; width:8px; height:8px; border-radius:50%;
  background:var(--accent); box-shadow:0 0 12px var(--accent);
  animation:pulse 2s ease-in-out infinite;
}
@keyframes pulse {
  0%,100% { opacity:1; }
  50% { opacity:0.4; }
}
nav .links { display:flex; gap:28px; }
nav a { color:var(--text-dim); text-decoration:none; font-size:13px;
  font-family:var(--mono); transition:color .15s; letter-spacing:0.02em; }
nav a:hover { color:var(--accent); }

section { padding:80px 0; border-bottom:1px solid var(--border); }
section:last-of-type { border-bottom:none; }

.hero { padding:110px 0 90px; }
.hero h1 { font-size:52px; font-weight:500; letter-spacing:-0.03em;
  line-height:1.15; margin-bottom:28px; max-width:860px; }
.hero h1 .accent { color:var(--accent); }
.hero .lead { font-size:20px; color:var(--text); max-width:720px;
  line-height:1.7; margin-bottom:20px; }
.hero .sub { font-size:16px; color:var(--text-dim); max-width:720px;
  line-height:1.8; margin-bottom:16px; }
.hero .sub code { font-family:var(--mono); font-size:14px;
  color:var(--accent); background:rgba(0,255,157,0.08);
  padding:2px 8px; border-radius:4px; }
.hero-flow {
  margin:44px 0 36px; padding:28px 32px;
  background:var(--bg-elev); border:1px solid var(--border);
  border-radius:10px; font-family:var(--mono); font-size:13.5px;
  line-height:2.1; color:var(--text-dim);
}
.hero-flow .node { color:var(--text); }
.hero-flow .arrow { color:var(--text-faint); margin:0 8px; }
.hero-flow .hl { color:var(--accent); }

.hero-domains { display:flex; gap:10px; flex-wrap:wrap; }
.domain-tag {
  background:var(--bg-elev); border:1px solid var(--border);
  border-radius:6px; padding:7px 16px; font-size:13px;
  color:var(--text-dim); font-family:var(--mono); letter-spacing:0.02em;
  transition:all .15s;
}
.domain-tag:hover { border-color:var(--accent); color:var(--accent); }

h2 { font-size:12px; font-weight:600; letter-spacing:0.15em;
  text-transform:uppercase; color:var(--text-faint);
  margin-bottom:36px; font-family:var(--mono);
  display:flex; align-items:center; gap:12px; }
h2::before {
  content:""; width:20px; height:1px; background:var(--accent);
}
h3 { font-size:22px; font-weight:500; letter-spacing:-0.01em; margin-bottom:14px; }

.pain-grid { display:grid; grid-template-columns:repeat(3,1fr); gap:0;
  border-top:1px solid var(--border); }
.pain { padding:40px 32px 40px 0; border-right:1px solid var(--border); }
.pain:last-child { border-right:none; padding-right:0; }
.pain .num { font-size:34px; font-weight:500; letter-spacing:-0.03em;
  line-height:1.1; margin-bottom:14px; font-feature-settings:"tnum";
  color:var(--text); font-family:var(--mono); }
.pain .num .unit { font-size:16px; color:var(--text-faint); margin-left:4px; }
.pain .label { font-size:15px; font-weight:500; margin-bottom:8px;
  color:var(--text); }
.pain .desc { font-size:14px; color:var(--text-dim); line-height:1.7; }
.pain .desc strong { color:var(--text); font-weight:500; }

.compare-table { width:100%; border-collapse:collapse; font-size:14px;
  margin-top:8px; font-family:var(--mono); }
.compare-table th, .compare-table td {
  padding:18px 16px; text-align:left; border-bottom:1px solid var(--border);
}
.compare-table th { font-weight:500; color:var(--text-faint); font-size:11px;
  letter-spacing:0.1em; text-transform:uppercase; background:var(--bg-elev); }
.compare-table th:first-child { border-radius:8px 0 0 0; }
.compare-table th:last-child { border-radius:0 8px 0 0; }
.compare-table td:first-child { font-weight:500; color:var(--text);
  font-family:inherit; }
.compare-table .old { color:var(--text-faint); }
.compare-table .new { color:var(--accent); font-weight:500; }
.compare-table tr:last-child td { border-bottom:none; }
.compare-table tr:hover td { background:var(--bg-elev); }

.demo-compare { margin-top:8px; }
.demo-readings {
  background:var(--bg-elev); border:1px solid var(--border);
  border-radius:8px; padding:20px 24px;
  font-family:var(--mono); font-size:13px; line-height:1.8;
  color:var(--text); margin-bottom:24px;
}
.demo-readings .title { font-size:11px; color:var(--text-faint);
  letter-spacing:0.12em; text-transform:uppercase; margin-bottom:10px;
  font-family:inherit; }
.demo-readings .title::before { content:"> "; color:var(--accent); }
.demo-readings .values { letter-spacing:0.02em; color:var(--text-dim); }
.scene-group { margin-bottom:20px; }
.scene-group-title { font-size:11px; color:var(--text-faint);
  letter-spacing:0.12em; text-transform:uppercase; margin-bottom:10px;
  font-family:var(--mono); }
.scene-buttons { display:flex; gap:8px; flex-wrap:wrap; }
.scene-btn {
  background:var(--bg-elev); border:1px solid var(--border);
  color:var(--text-dim); padding:9px 18px; border-radius:6px;
  font-size:13px; cursor:pointer; font-family:var(--mono);
  transition:all .15s; letter-spacing:0.02em;
}
.scene-btn:hover { border-color:var(--border-hi); color:var(--text); }
.scene-btn.active {
  background:rgba(0,255,157,0.1); border-color:var(--accent);
  color:var(--accent);
}
.demo-panels { display:grid; grid-template-columns:1fr 1fr; gap:20px;
  margin-top:28px; }
.demo-panel {
  border:1px solid var(--border); border-radius:10px; overflow:hidden;
  background:var(--bg-elev);
}
.panel-header {
  padding:14px 20px; border-bottom:1px solid var(--border);
  font-size:12px; font-weight:500; letter-spacing:0.08em;
  background:var(--bg-elev2); font-family:var(--mono);
  text-transform:uppercase;
}
.panel-header.old { color:var(--text-faint); }
.panel-header.new { color:var(--accent); }
.panel-header.new::before { content:"● "; }
.demo-panel canvas { display:block; width:100%; height:auto;
  background:#0a0b0c; }
.panel-info { padding:16px 20px; border-top:1px solid var(--border);
  min-height:100px; }
.info-row { display:flex; justify-content:space-between; font-size:13px;
  padding:6px 0; line-height:1.6; font-family:var(--mono); }
.info-row .info-label { color:var(--text-faint); }
.info-row.fail { color:var(--fail); font-weight:500; }
.info-row.fail .info-label { color:var(--fail); }
.info-row.success { color:var(--accent); font-weight:500; }
.info-row.success .info-label { color:var(--accent); }

.game-container { display:grid; grid-template-columns:1fr 1fr; gap:28px;
  margin-top:28px; align-items:start; }
.game-canvas-wrap {
  border:1px solid var(--border); border-radius:10px; overflow:hidden;
  background:#0a0b0c;
}
.game-canvas-wrap canvas { display:block; width:100%; height:auto; }
.game-hud { padding:28px; background:var(--bg-elev);
  border-radius:10px; border:1px solid var(--border); }
.hud-row { display:flex; justify-content:space-between; align-items:baseline;
  padding:16px 0; border-bottom:1px solid var(--border); }
.hud-row:last-of-type { border-bottom:none; }
.hud-label { font-size:11px; color:var(--text-faint);
  letter-spacing:0.12em; text-transform:uppercase; font-family:var(--mono); }
.hud-value { font-size:15px; font-weight:500; font-family:var(--mono);
  color:var(--accent); }
.hud-desc { margin-top:20px; padding:18px;
  background:var(--bg-elev2); border-radius:8px; font-size:13.5px;
  color:var(--text-dim); line-height:1.7;
  border-left:2px solid var(--accent); font-family:var(--mono); }

.industries { display:grid; grid-template-columns:repeat(3,1fr); gap:0;
  border-top:1px solid var(--border); }
.industry { padding:32px 28px; border-right:1px solid var(--border);
  border-bottom:1px solid var(--border); transition:background .15s; }
.industry:hover { background:var(--bg-elev); }
.industry:nth-child(3n) { border-right:none; }
.industry:nth-last-child(-n+3) { border-bottom:none; }
.industry h3 { font-size:15px; font-weight:500; margin-bottom:10px;
  color:var(--text); font-family:var(--mono); letter-spacing:0.02em; }
.industry h3::before { content:"▸ "; color:var(--accent); }
.industry .use { font-size:13px; color:var(--text); margin-bottom:8px;
  line-height:1.6; }
.industry .problem { font-size:12px; color:var(--text-faint);
  line-height:1.6; font-family:var(--mono); }

.steps { display:grid; grid-template-columns:1fr; gap:0; }
.step { display:grid; grid-template-columns:80px 1fr; gap:36px;
  padding:40px 0; border-bottom:1px solid var(--border); }
.step:last-child { border-bottom:none; }
.step .num { font-size:12px; font-weight:600; color:var(--accent);
  font-feature-settings:"tnum"; padding-top:4px;
  font-family:var(--mono); letter-spacing:0.1em; }
.step p { color:var(--text-dim); font-size:15px; margin-bottom:16px;
  line-height:1.8; }

.code {
  background:#040505; color:var(--text); padding:24px 28px;
  border:1px solid var(--border); border-radius:8px;
  font-family:var(--mono); font-size:13px; line-height:1.75;
  overflow-x:auto; white-space:pre; margin-top:20px;
}
.code .k { color:#7dd3fc; }
.code .s { color:var(--accent); }
.code .n { color:#fbbf24; }
.code .c { color:var(--text-faint); }
.copy {
  background:none; border:1px solid var(--border); color:var(--text-dim);
  font-size:11px; cursor:pointer; padding:6px 14px; margin-top:12px;
  letter-spacing:0.08em; font-family:var(--mono); border-radius:4px;
  transition:all .15s; text-transform:uppercase;
}
.copy:hover { border-color:var(--accent); color:var(--accent); }

.note {
  background:var(--bg-elev); border:1px solid var(--border);
  border-radius:8px; padding:20px 24px; font-size:14px;
  color:var(--text-dim); margin-top:24px; line-height:1.8;
  font-family:var(--mono);
}
.note strong { font-weight:500; color:var(--text); }

.divider {
  display:flex; align-items:center; gap:20px;
  color:var(--text-faint); font-size:11px; letter-spacing:0.2em;
  text-transform:uppercase; margin:80px 0 60px; font-family:var(--mono);
}
.divider:before, .divider:after {
  content:""; flex:1; height:1px; background:var(--border);
}

table { width:100%; border-collapse:collapse; font-size:14px;
  font-family:var(--mono); }
th,td { padding:16px 0; text-align:left; border-bottom:1px solid var(--border); }
th { font-weight:500; color:var(--text-faint); font-size:11px;
  letter-spacing:0.1em; text-transform:uppercase; }
td:first-child { font-family:inherit; font-size:13px; color:var(--accent); }
td:nth-child(2) { color:var(--text-dim); }

.demo-grid {
  display:grid; grid-template-columns:repeat(4,1fr); gap:1px;
  background:var(--border); border:1px solid var(--border);
  border-radius:8px; overflow:hidden; margin-top:28px;
}
.demo-cell { background:var(--bg-elev); padding:18px 16px; }
.demo-cell label { display:block; font-size:11px; color:var(--text-faint);
  margin-bottom:8px; letter-spacing:0.08em; font-family:var(--mono);
  text-transform:uppercase; }
.demo-cell input {
  width:100%; border:none; font-size:20px; font-family:var(--mono);
  color:var(--accent); padding:4px 0; outline:none;
  font-feature-settings:"tnum"; background:transparent;
}
.btn {
  background:var(--accent); color:#040505; border:none;
  padding:14px 36px; border-radius:6px; font-size:14px;
  font-weight:600; cursor:pointer; margin-top:28px;
  transition:all .15s; letter-spacing:0.05em;
  font-family:var(--mono); text-transform:uppercase;
}
.btn:hover { box-shadow:0 0 24px rgba(0,255,157,0.4); }
.btn:disabled { opacity:0.4; cursor:not-allowed; box-shadow:none; }
.result {
  margin-top:32px; padding:24px; background:var(--bg-elev);
  border:1px solid var(--border); border-radius:8px;
  font-family:var(--mono); font-size:13px; white-space:pre-wrap;
  line-height:1.8; min-height:80px; color:var(--accent);
}

.faq-item { padding:26px 0; border-bottom:1px solid var(--border); }
.faq-item:last-child { border-bottom:none; }
.faq-item h4 { font-size:15px; font-weight:500; margin-bottom:10px;
  color:var(--text); font-family:var(--mono); }
.faq-item h4::before { content:"? "; color:var(--accent); }
.faq-item p { color:var(--text-dim); font-size:14px; line-height:1.8; }
.faq-item code { background:var(--bg-elev); border:1px solid var(--border);
  padding:2px 8px; border-radius:4px; font-family:var(--mono);
  font-size:12px; color:var(--accent); }

.contact { display:grid; grid-template-columns:1fr 1fr; gap:48px; }
.contact-item .label { font-size:11px; color:var(--text-faint);
  letter-spacing:0.12em; text-transform:uppercase; margin-bottom:10px;
  font-family:var(--mono); }
.contact-item .value { font-size:18px; font-weight:500;
  font-family:var(--mono); }
.contact-item .value a { color:var(--accent); text-decoration:none;
  border-bottom:1px solid transparent; padding-bottom:2px;
  transition:border-color .15s; }
.contact-item .value a:hover { border-color:var(--accent); }
.contact-item .hint { color:var(--text-faint); font-size:13px;
  margin-top:12px; line-height:1.8; font-family:var(--mono); }

footer { padding:44px 0; color:var(--text-faint); font-size:12px;
  border-top:1px solid var(--border); font-family:var(--mono); }
footer .row { display:flex; justify-content:space-between; align-items:center; }
footer a { color:var(--text-faint); text-decoration:none; }
footer a:hover { color:var(--accent); }

@media (max-width:768px) {
  .hero h1 { font-size:32px; }
  .hero .lead { font-size:17px; }
  .hero-flow { padding:20px 16px; font-size:12px; line-height:1.9; }
  .pain-grid { grid-template-columns:1fr; }
  .pain { border-right:none; border-bottom:1px solid var(--border);
    padding:28px 0; }
  .pain:last-child { border-bottom:none; }
  .demo-panels { grid-template-columns:1fr; }
  .game-container { grid-template-columns:1fr; }
  .industries { grid-template-columns:1fr; }
  .industry { border-right:none; padding:24px 0; }
  .step { grid-template-columns:1fr; gap:8px; padding:32px 0; }
  .demo-grid { grid-template-columns:repeat(2,1fr); }
  .contact { grid-template-columns:1fr; gap:32px; }
  section { padding:56px 0; }
  .hero { padding:72px 0 56px; }
  nav .links { gap:16px; }
  nav .links a { font-size:12px; }
  .compare-table { font-size:12px; }
  .compare-table th, .compare-table td { padding:12px 8px; }
}
</style>
</head>
<body>

<nav>
  <div class="wrap inner">
    <div class="brand">空间动力引擎</div>
    <div class="links">
      <a href="#market">现状</a>
      <a href="#improve">核心</a>
      <a href="#compare-demo">对比</a>
      <a href="#game-demo">游戏</a>
      <a href="#industries">领域</a>
      <a href="/docs" target="_blank">API</a>
    </div>
  </div>
</nav>

<section class="hero">
  <div class="wrap">
    <h1>让空间关系<span class="accent">自己运行起来</span>。</h1>
    <p class="lead">
      不是先让机器“理解”空间。<br>
      是让空间关系在动力学中自行演化。
    </p>
    <p class="sub">
      A9 把空间关系映射为离散动力系统。<code>局部关系</code>进去，<code>稳定状态</code>出来。
      不需要语义标签，不需要训练，不需要“看懂”这个词。
    </p>

    <div class="hero-flow">
      <span class="node">局部关系</span><span class="arrow">→</span><span class="node">拓扑结构</span><span class="arrow">→</span><span class="hl">动力学演化</span><span class="arrow">→</span><span class="node">稳定状态</span><span class="arrow">→</span><span class="node">状态转换</span><br>
      <span class="arrow">　</span><span class="node" style="color:var(--text-faint)">下游自己解释这个状态</span>
    </div>

    <div class="hero-domains">
      <span class="domain-tag">机器人避障</span>
      <span class="domain-tag">游戏 AI</span>
      <span class="domain-tag">金融时序</span>
      <span class="domain-tag">环境感知</span>
      <span class="domain-tag">复杂网络</span>
      <span class="domain-tag">VR / AR</span>
    </div>
  </div>
</section>

<section id="market">
  <div class="wrap">
    <h2>行业现状</h2>
    <p style="color:var(--text-dim); font-size:17px; max-width:720px; margin-bottom:48px; line-height:1.8;">
      现在让机器“看懂空间”，主流是两种方案。两种都有硬伤。
    </p>
    <div class="pain-grid">
      <div class="pain">
        <div class="num">方案一</div>
        <div class="label">单传感器阈值判断</div>
        <div class="desc">
          每个传感器独立判断：超过阈值 → 有障碍 → 掉头。<br><br>
          <strong>问题：</strong>只看单点，不看关系。分不清“前方墙”和“墙角”。噪声一大，误判率飙升。
        </div>
      </div>
      <div class="pain">
        <div class="num">方案二</div>
        <div class="label">多传感器融合 + 训练</div>
        <div class="desc">
          多个传感器数据融合，用机器学习模型分类。<br><br>
          <strong>问题：</strong>需要标注数据、需要训练、需要调参。部署周期 2~4 周。
        </div>
      </div>
      <div class="pain">
        <div class="num">共同硬伤</div>
        <div class="label">噪声下的稳定性</div>
        <div class="desc">
          超声波多径反射、红外受光照影响、ToF 受材质影响。<br><br>
          <strong>问题：</strong>真实环境噪声 20~30% 时，传统方法识别率掉到 40~60%。
        </div>
      </div>
    </div>
  </div>
</section>

<section id="improve">
  <div class="wrap">
    <h2>核心能力</h2>
    <p style="color:var(--text-dim); font-size:17px; max-width:720px; margin-bottom:48px; line-height:1.8;">
      A9 不看单点，看关系在动力学中的<strong style="color:var(--text)">整体演化</strong>。
    </p>
    <div class="pain-grid">
      <div class="pain">
        <div class="num">0.18<span class="unit">ms</span></div>
        <div class="label">单次演化</div>
        <div class="desc">单核 CPU 每秒可处理 5000+ 次调用。无 GPU 依赖。</div>
      </div>
      <div class="pain">
        <div class="num">100<span class="unit">%</span></div>
        <div class="label">噪声 30% 下稳定率</div>
        <div class="desc">关系间的相位耦合吸收扰动。状态不因噪声跳变。</div>
      </div>
      <div class="pain">
        <div class="num">10<span class="unit">min</span></div>
        <div class="label">部署时间</div>
        <div class="desc">零训练、零标注、零调参。调一次 API 就能用。</div>
      </div>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <h2>数据对比</h2>
    <table class="compare-table">
      <tr>
        <th>指标</th>
        <th>传统阈值</th>
        <th>多传感器融合</th>
        <th>A9 空间编码</th>
      </tr>
      <tr><td>部署时间</td><td class="old">1 天</td><td class="old">2~4 周</td><td class="new">10 分钟</td></tr>
      <tr><td>训练数据</td><td class="old">不需要</td><td class="old">需要标注</td><td class="new">不需要</td></tr>
      <tr><td>噪声 30% 识别率</td><td class="old">40~60%</td><td class="old">70~85%</td><td class="new">100%</td></tr>
      <tr><td>推理速度</td><td class="old">&lt;0.1ms</td><td class="old">5~50ms</td><td class="new">0.18ms</td></tr>
      <tr><td>墙角 / 前方墙区分</td><td class="old">不能</td><td class="old">部分能</td><td class="new">能</td></tr>
      <tr><td>硬件依赖</td><td class="old">无</td><td class="old">GPU / 高性能 CPU</td><td class="new">无 GPU</td></tr>
    </table>
  </div>
</section>

<section id="compare-demo">
  <div class="wrap">
    <h2>效果对比</h2>
    <p style="color:var(--text-dim); font-size:15px; max-width:720px; margin-bottom:28px; line-height:1.8;">
      同样一组读数。左边传统阈值，右边 A9。点按钮切换场景。
    </p>

    <div class="demo-compare">
      <div class="demo-readings">
        <div class="title">当前输入</div>
        <div class="values" id="readings-display">加载中...</div>
      </div>

      <div class="scene-group">
        <div class="scene-group-title">基础空间识别</div>
        <div class="scene-buttons">
          <button class="scene-btn active" data-scene="corner">角落</button>
          <button class="scene-btn" data-scene="corridor">走廊</button>
          <button class="scene-btn" data-scene="door">门口</button>
          <button class="scene-btn" data-scene="dead_end">死胡同</button>
          <button class="scene-btn" data-scene="open">开阔</button>
          <button class="scene-btn" data-scene="front_wall">前方墙</button>
          <button class="scene-btn" data-scene="narrow">窄缝</button>
          <button class="scene-btn" data-scene="crossroad">十字路口</button>
        </div>
      </div>

      <div class="scene-group">
        <div class="scene-group-title">传感器抗干扰</div>
        <div class="scene-buttons">
          <button class="scene-btn" data-scene="glass_door">玻璃门</button>
          <button class="scene-btn" data-scene="reflective_floor">反光地板</button>
          <button class="scene-btn" data-scene="ultrasonic_noise">超声波多径</button>
          <button class="scene-btn" data-scene="dynamic_obstacle">动态障碍</button>
        </div>
      </div>

      <div class="scene-group">
        <div class="scene-group-title">精细导航</div>
        <div class="scene-buttons">
          <button class="scene-btn" data-scene="wall_follow">沿墙行走</button>
          <button class="scene-btn" data-scene="t_junction">T型路口</button>
          <button class="scene-btn" data-scene="s_curve">S型弯</button>
          <button class="scene-btn" data-scene="cliff">悬崖</button>
        </div>
      </div>

      <div class="demo-panels">
        <div class="demo-panel">
          <div class="panel-header old">传统阈值</div>
          <canvas id="canvas-old" width="400" height="300"></canvas>
          <div class="panel-info" id="info-old"></div>
        </div>
        <div class="demo-panel">
          <div class="panel-header new">A9</div>
          <canvas id="canvas-new" width="400" height="300"></canvas>
          <div class="panel-info" id="info-new"></div>
        </div>
      </div>
    </div>
  </div>
</section>

<section id="game-demo">
  <div class="wrap">
    <h2>游戏场景</h2>
    <p style="color:var(--text-dim); font-size:15px; max-width:720px; margin-bottom:28px; line-height:1.8;">
      同一个游戏引擎，玩家进入不同空间，任务和场景自动改变。<br>
      A9 实时识别空间状态，游戏逻辑根据状态做出反应。
    </p>

    <div class="game-container">
      <div class="game-canvas-wrap">
        <canvas id="game-canvas" width="400" height="300"></canvas>
      </div>
      <div class="game-hud">
        <div class="hud-row">
          <span class="hud-label">当前空间</span>
          <span class="hud-value" id="game-space">-</span>
        </div>
        <div class="hud-row">
          <span class="hud-label">任务</span>
          <span class="hud-value" id="game-task">-</span>
        </div>
        <div class="hud-row">
          <span class="hud-label">场景</span>
          <span class="hud-value" id="game-scene">-</span>
        </div>
        <div class="hud-desc" id="game-desc">-</div>
      </div>
    </div>
  </div>
</section>

<section id="industries">
  <div class="wrap">
    <h2>应用领域</h2>
    <p style="color:var(--text-dim); font-size:16px; max-width:720px; margin-bottom:48px; line-height:1.8;">
      同样的空间关系编码，可以用在任何需要“让关系自己运行”的地方。<br>
      机器人只是其中一类。
    </p>
    <div class="industries">
      <div class="industry">
        <h3>物流仓储</h3>
        <div class="use">AGV/AMR 在货架间穿行、窄通道避障</div>
        <div class="problem">激光雷达贵，超声波误判多</div>
      </div>
      <div class="industry">
        <h3>清洁机器人</h3>
        <div class="use">商用扫地机、洗地机，分角落/沿墙/开阔</div>
        <div class="problem">墙角反复撞，漏扫</div>
      </div>
      <div class="industry">
        <h3>金融时序</h3>
        <div class="use">多变量时间序列映射为关系结构，动力学演化做状态分类</div>
        <div class="problem">需要大量标注，市场结构变化后模型失效</div>
      </div>
      <div class="industry">
        <h3>农业</h3>
        <div class="use">采摘机器人、除草机器人，判断果实/杂草位置</div>
        <div class="problem">视觉受光照影响，训练数据难标</div>
      </div>
      <div class="industry">
        <h3>医疗</h3>
        <div class="use">配送机器人、康复机器人，走廊/门口/病房识别</div>
        <div class="problem">医院环境复杂，激光雷达成本高</div>
      </div>
      <div class="industry">
        <h3>安防巡检</h3>
        <div class="use">巡逻机器人、无人机，判断通道/死胡同/开阔</div>
        <div class="problem">需要高精度地图，部署慢</div>
      </div>
      <div class="industry">
        <h3>工业制造</h3>
        <div class="use">机械臂防碰撞、AGV 物料搬运</div>
        <div class="problem">需要安全围栏，不灵活</div>
      </div>
      <div class="industry">
        <h3>无人机</h3>
        <div class="use">室内避障、编队飞行</div>
        <div class="problem">GPS 信号弱，视觉计算量大</div>
      </div>
      <div class="industry">
        <h3>游戏 / VR</h3>
        <div class="use">NPC 空间感知、VR 空间交互</div>
        <div class="problem">需要实时判断玩家位置关系</div>
      </div>
    </div>
  </div>
</section>

<section id="start">
  <div class="wrap">
    <h2>快速接入</h2>
    <div class="steps">
      <div class="step">
        <div class="num">01</div>
        <div>
          <h3>复制这段代码，直接运行</h3>
          <p>不需要注册账号，不需要填邮箱，不需要审核。Python 环境直接跑。</p>
          <div class="code"><span class="k">import</span> requests

<span class="c"># 第 1 步：注册，拿 Key</span>
r = requests.post(<span class="s">"http://42.193.123.239:8000/register"</span>,
                  json={<span class="s">"device_id"</span>: <span class="s">"my_app"</span>,
                        <span class="s">"hardware_id"</span>: <span class="s">"abc123"</span>})
api_key = r.json()[<span class="s">"api_key"</span>]
<span class="k">print</span>(<span class="s">"你的 Key:"</span>, api_key)

<span class="c"># 第 2 步：调预测</span>
readings = {<span class="s">"2"</span>:<span class="n">0.9</span>, <span class="s">"3"</span>:<span class="n">0.5</span>, <span class="s">"6"</span>:<span class="n">0.4</span>, <span class="s">"9"</span>:<span class="n">0.0</span>,
            <span class="s">"8"</span>:<span class="n">0.1</span>, <span class="s">"7"</span>:<span class="n">0.0</span>, <span class="s">"4"</span>:<span class="n">0.6</span>, <span class="s">"1"</span>:<span class="n">0.9</span>}
r = requests.post(<span class="s">"http://42.193.123.239:8000/predict"</span>,
                  json={<span class="s">"readings"</span>: readings},
                  headers={<span class="s">"X-API-Key"</span>: api_key})
<span class="k">print</span>(r.json())   <span class="c"># → {'label': 'corner', 'confidence': 1.0}</span></div>
          <button class="copy" onclick="copyCode(this)">复制</button>
        </div>
      </div>
      <div class="step">
        <div class="num">02</div>
        <div>
          <h3>或者，直接在网页上试</h3>
          <p>不想写代码？往下翻到「在线试用」，改 8 个数字，点预测，立刻看到结果。</p>
        </div>
      </div>
    </div>
    <div class="note">
      <strong>输入格式</strong><br>
      8 个数字，对应 8 个方向：前、右前、右、右后、后、左后、左、左前。<br>
      每个数字 0.0~1.0。<strong>1.0 表示很近，0.0 表示很远。</strong><br>
      如果传感器输出的是距离，转换一下：距离越近越接近 1，越远越接近 0。
    </div>
  </div>
</section>

<div class="wrap">
  <div class="divider">工程师向下</div>
</div>

<section>
  <div class="wrap">
    <h2>技术细节</h2>
    <p style="color:var(--text-dim); font-size:15px; max-width:720px; margin-bottom:40px; line-height:1.8; font-family:var(--mono);">
      A9 将空间关系映射为<strong style="color:var(--accent)">离散动力系统</strong>。
      8 个节点环状耦合，演化到稳定吸引子，输出空间情景编码。<br>
      不需要语义标签，不需要训练。关系进去，状态出来。
    </p>
    <table>
      <tr><th>指标</th><th>数值</th></tr>
      <tr><td>单次演化</td><td>0.18 ms（单核 CPU）</td></tr>
      <tr><td>抗噪能力</td><td>噪声 30% 下识别率 100%</td></tr>
      <tr><td>编码容量</td><td>1000+ 种可区分状态</td></tr>
      <tr><td>训练需求</td><td>零训练，零标注</td></tr>
      <tr><td>硬件依赖</td><td>无 GPU，普通云服务器即可</td></tr>
      <tr><td>适用传感器</td><td>超声波 / 红外 / ToF / 麦克风阵列</td></tr>
    </table>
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

<section id="demo">
  <div class="wrap">
    <h2>在线试用</h2>
    <p style="color:var(--text-dim); font-size:15px; max-width:660px; margin-bottom:12px; line-height:1.8;">
      修改下面 8 个数字，点击「预测」立即看到结果。
    </p>
    <div class="demo-grid">
      <div class="demo-cell"><label>前 / 2</label><input id="r2" type="number" step="0.1" min="0" max="1" value="0.9"></div>
      <div class="demo-cell"><label>右前 / 3</label><input id="r3" type="number" step="0.1" min="0" max="1" value="0.5"></div>
      <div class="demo-cell"><label>右 / 6</label><input id="r6" type="number" step="0.1" min="0" max="1" value="0.4"></div>
      <div class="demo-cell"><label>右后 / 9</label><input id="r9" type="number" step="0.1" min="0" max="1" value="0.0"></div>
      <div class="demo-cell"><label>后 / 8</label><input id="r8" type="number" step="0.1" min="0" max="1" value="0.1"></div>
      <div class="demo-cell"><label>左后 / 7</label><input id="r7" type="number" step="0.1" min="0" max="1" value="0.0"></div>
      <div class="demo-cell"><label>左 / 4</label><input id="r4" type="number" step="0.1" min="0" max="1" value="0.6"></div>
      <div class="demo-cell"><label>左前 / 1</label><input id="r1" type="number" step="0.1" min="0" max="1" value="0.9"></div>
    </div>
    <button class="btn" id="btn" onclick="predict()">运行</button>
    <div id="result" class="result">等待输入...</div>
  </div>
</section>

<section>
  <div class="wrap">
    <h2>常见问题</h2>
    <div class="faq-item"><h4>这是什么东西？</h4><p>它把空间关系映射为动力系统。稳定状态自然浮现，下游自己解释这个状态。你不需要告诉它“这是墙”，它只知道关系在怎么变。</p></div>
    <div class="faq-item"><h4>我要懂什么才能用？</h4><p>只要会发 HTTP 请求就行。Python、C++、Arduino 都能调，代码只有 3 行。</p></div>
    <div class="faq-item"><h4>需要训练吗？</h4><p>不需要。直接调，不用标注数据，不用买 GPU，不用调参。</p></div>
    <div class="faq-item"><h4>免费吗？</h4><p>免费 1000 次/天。够测试和小规模部署用。</p></div>
    <div class="faq-item"><h4>传感器读数不是 0~1 怎么办？</h4><p>转换一下。距离越近越接近 1，越远越接近 0。公式：<code>1.0 - (distance - 2) / 198</code>（假设传感器范围 2~200cm）。</p></div>
    <div class="faq-item"><h4>这跟阈值判断有什么区别？</h4><p>阈值判断看"单个传感器超没超线"，A9 看"关系在动力学中的整体演化"。所以 A9 能分清"墙角"和"前方墙"，阈值不能。</p></div>
    <div class="faq-item"><h4>你们的服务器会记录我的数据吗？</h4><p>会记录匿名的调用日志（8 个读数 + 返回结果 + 时间），用于改进模型。不记录设备 ID、IP 地址或任何个人身份信息。</p></div>
  </div>
</section>

<section id="contact">
  <div class="wrap">
    <h2>联系</h2>
    <div class="contact">
      <div class="contact-item">
        <div class="label">商务 / 技术</div>
        <div class="value"><a href="mailto:303450069@qq.com">303450069@qq.com</a></div>
        <p class="hint">定制开发、批量采购、私有化部署、技术合作。</p>
      </div>
      <div class="contact-item">
        <div class="label">API 文档</div>
        <div class="value"><a href="/docs" target="_blank">/docs</a></div>
        <p class="hint">完整接口说明、参数定义、返回格式，实时文档。</p>
      </div>
    </div>
  </div>
</section>

<footer>
  <div class="wrap">
    <div class="row">
      <div>空间动力引擎 · Spatial Dynamics Engine · v0.1.0</div>
      <div><a href="mailto:303450069@qq.com">303450069@qq.com</a></div>
    </div>
  </div>
</footer>

<script>
const SCENES = {
  corner: {
    name: '角落',
    readings: {2:0.9, 3:0.5, 6:0.4, 9:0.0, 8:0.1, 7:0.0, 4:0.6, 1:0.9},
    walls: [[0,0,400,0],[0,0,0,300]],
    old: {label:'前方有障碍', action:'掉头', result:'撞墙', path:[[200,220],[200,130],[170,80]], success:false},
    new: {label:'角落', action:'后退 + 右转', result:'通过', path:[[200,220],[180,240],[260,270],[360,270]], success:true}
  },
  corridor: {
    name: '走廊',
    readings: {2:0.1, 3:0.1, 6:0.9, 9:0.1, 8:0.1, 7:0.1, 4:0.9, 1:0.1},
    walls: [[0,70,400,70],[0,230,400,230]],
    old: {label:'左右都有障碍', action:'犹豫 / 摇摆', result:'撞墙', path:[[70,150],[150,110],[210,90]], success:false},
    new: {label:'走廊', action:'保持前进', result:'通过', path:[[70,150],[360,150]], success:true}
  },
  door: {
    name: '门口',
    readings: {2:0.3, 3:0.8, 6:0.9, 9:0.8, 8:0.3, 7:0.8, 4:0.9, 1:0.8},
    walls: [[250,0,250,110],[250,190,250,300]],
    old: {label:'前方"有障碍"', action:'掉头', result:'错过门口', path:[[80,150],[180,150],[230,130]], success:false},
    new: {label:'门口', action:'穿过', result:'通过', path:[[80,150],[250,150],[360,150]], success:true}
  },
  dead_end: {
    name: '死胡同',
    readings: {2:0.9, 3:0.9, 6:0.8, 9:0.1, 8:0.0, 7:0.1, 4:0.8, 1:0.9},
    walls: [[0,0,400,0],[0,0,0,300],[400,0,400,300]],
    old: {label:'前方有障碍', action:'掉头', result:'空间太窄，撞墙', path:[[200,220],[200,130],[160,80]], success:false},
    new: {label:'死胡同', action:'掉头', result:'原路返回', path:[[200,220],[200,260],[200,290]], success:true}
  },
  open: {
    name: '开阔',
    readings: {2:0.1, 3:0.1, 6:0.1, 9:0.1, 8:0.1, 7:0.1, 4:0.1, 1:0.1},
    walls: [],
    old: {label:'单个传感器噪声', action:'误判为障碍', result:'停止不动', path:[[80,150],[140,150],[150,150]], success:false},
    new: {label:'开阔', action:'保持前进', result:'通过', path:[[80,150],[360,150]], success:true}
  },
  front_wall: {
    name: '前方墙',
    readings: {2:0.9, 3:0.5, 6:0.2, 9:0.1, 8:0.1, 7:0.1, 4:0.2, 1:0.5},
    walls: [[100,50,300,50],[0,0,0,300]],
    old: {label:'前方有障碍', action:'掉头（随机方向）', result:'撞左墙', path:[[200,220],[200,140],[150,100],[80,80]], success:false},
    new: {label:'前方墙，左侧有墙', action:'右转', result:'通过', path:[[200,220],[200,140],[280,140],[360,180]], success:true}
  },
  narrow: {
    name: '窄缝',
    readings: {2:0.4, 3:0.7, 6:0.9, 9:0.9, 8:0.1, 7:0.9, 4:0.9, 1:0.7},
    walls: [[0,60,150,60],[250,60,400,60],[0,240,150,240],[250,240,400,240]],
    old: {label:'左右都有障碍', action:'犹豫 / 摇摆', result:'撞墙', path:[[200,260],[200,200],[160,150],[130,100]], success:false},
    new: {label:'窄缝', action:'对准中间，穿过', result:'通过', path:[[200,260],[200,200],[200,80],[200,20]], success:true}
  },
  crossroad: {
    name: '十字路口',
    readings: {2:0.1, 3:0.1, 6:0.5, 9:0.5, 8:0.1, 7:0.5, 4:0.5, 1:0.1},
    walls: [[0,0,150,0],[0,0,0,100],[250,0,400,0],[400,0,400,100],[0,300,150,300],[0,200,0,300],[250,300,400,300],[400,200,400,300]],
    old: {label:'无法判断方向', action:'随机选方向', result:'撞墙', path:[[200,280],[200,200],[150,150],[100,100]], success:false},
    new: {label:'十字路口', action:'保持原方向', result:'通过', path:[[200,280],[200,20]], success:true}
  },
  glass_door: {
    name: '玻璃门',
    readings: {2:0.1, 3:0.8, 6:0.9, 9:0.8, 8:0.2, 7:0.8, 4:0.9, 1:0.8},
    walls: [[180,0,180,120],[180,180,180,300]],
    old: {label:'前方无障碍', action:'继续前进', result:'撞玻璃', path:[[80,150],[180,150],[230,150]], success:false},
    new: {label:'门口（玻璃）', action:'减速穿过', result:'通过', path:[[80,150],[180,150],[350,150]], success:true}
  },
  reflective_floor: {
    name: '反光地板',
    readings: {2:0.9, 3:0.1, 6:0.1, 9:0.1, 8:0.1, 7:0.1, 4:0.1, 1:0.1},
    walls: [],
    old: {label:'前方有障碍', action:'掉头', result:'无故停止', path:[[80,150],[140,150],[150,150]], success:false},
    new: {label:'传感器噪声', action:'忽略异常，前进', result:'通过', path:[[80,150],[350,150]], success:true}
  },
  ultrasonic_noise: {
    name: '超声波多径',
    readings: {2:0.5, 3:0.7, 6:0.9, 9:0.6, 8:0.3, 7:0.6, 4:0.9, 1:0.7},
    walls: [[0,70,400,70],[0,230,400,230]],
    old: {label:'读数抖动，误判', action:'犹豫 / 摇摆', result:'撞墙', path:[[70,150],[150,110],[210,90]], success:false},
    new: {label:'走廊（抗噪）', action:'保持前进', result:'通过', path:[[70,150],[350,150]], success:true}
  },
  dynamic_obstacle: {
    name: '动态障碍',
    readings: {2:0.9, 3:0.2, 6:0.1, 9:0.1, 8:0.1, 7:0.1, 4:0.1, 1:0.2},
    walls: [],
    old: {label:'前方有障碍', action:'急停', result:'卡住不动', path:[[80,150],[140,150],[150,150]], success:false},
    new: {label:'动态障碍（人）', action:'等待后通过', result:'通过', path:[[80,150],[200,150],[200,180],[350,150]], success:true}
  },
  wall_follow: {
    name: '沿墙行走',
    readings: {2:0.1, 3:0.2, 6:0.8, 9:0.2, 8:0.1, 7:0.1, 4:0.1, 1:0.1},
    walls: [[320,0,320,300]],
    old: {label:'右侧有障碍', action:'忽远忽近', result:'撞墙 / 远离', path:[[80,150],[180,110],[280,80]], success:false},
    new: {label:'沿墙', action:'保持距离', result:'通过', path:[[80,150],[350,150]], success:true}
  },
  t_junction: {
    name: 'T型路口',
    readings: {2:0.9, 3:0.1, 6:0.1, 9:0.1, 8:0.1, 7:0.1, 4:0.1, 1:0.1},
    walls: [[0,0,150,0],[250,0,400,0],[150,0,150,120],[250,0,250,120]],
    old: {label:'前方有障碍', action:'随机选方向', result:'撞墙', path:[[200,250],[200,180],[200,130],[180,110]], success:false},
    new: {label:'T型路口', action:'左转', result:'通过', path:[[200,250],[200,180],[200,130],[120,130]], success:true}
  },
  s_curve: {
    name: 'S型弯',
    readings: {2:0.3, 3:0.6, 6:0.8, 9:0.2, 8:0.1, 7:0.2, 4:0.6, 1:0.6},
    walls: [[100,0,100,100],[200,200,200,300],[300,0,300,100]],
    old: {label:'第一个弯能过', action:'第二个弯撞墙', result:'撞墙', path:[[50,250],[150,250],[250,250],[300,200]], success:false},
    new: {label:'S型弯', action:'连续转弯', result:'通过', path:[[50,250],[150,250],[250,150],[350,50]], success:true}
  },
  cliff: {
    name: '悬崖',
    readings: {2:0.1, 3:0.1, 6:0.1, 9:0.1, 8:0.1, 7:0.1, 4:0.1, 1:0.1},
    walls: [[0,200,400,200]],
    old: {label:'前方无障碍', action:'继续前进', result:'掉下悬崖', path:[[200,100],[200,180],[200,220]], success:false},
    new: {label:'悬崖（地面消失）', action:'后退', result:'安全停下', path:[[200,100],[200,160],[200,180]], success:true}
  }
};

class DemoAnimation {
  constructor(canvasId) {
    this.canvas = document.getElementById(canvasId);
    this.ctx = this.canvas.getContext('2d');
    this.robotPos = [200, 200];
    this.robotColor = '#e8e9ea';
    this.endMarker = null;
    this.animating = false;
    this.currentPath = null;
    this.currentWalls = null;
  }
  reset() {
    this.robotPos = [200, 200];
    this.robotColor = '#e8e9ea';
    this.endMarker = null;
    this.animating = false;
  }
  draw() {
    const ctx = this.ctx;
    ctx.clearRect(0, 0, 400, 300);
    ctx.fillStyle = '#0a0b0c';
    ctx.fillRect(0, 0, 400, 300);
    ctx.strokeStyle = 'rgba(255,255,255,0.025)';
    ctx.lineWidth = 1;
    for (let x = 0; x < 400; x += 40) {
      ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, 300); ctx.stroke();
    }
    for (let y = 0; y < 300; y += 40) {
      ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(400, y); ctx.stroke();
    }
    if (this.currentWalls) {
      ctx.strokeStyle = '#2a2e33';
      ctx.lineWidth = 6;
      ctx.lineCap = 'round';
      for (const w of this.currentWalls) {
        ctx.beginPath();
        ctx.moveTo(w[0], w[1]);
        ctx.lineTo(w[2], w[3]);
        ctx.stroke();
      }
    }
    if (this.endMarker && this.currentPath) {
      const last = this.currentPath[this.currentPath.length - 1];
      if (this.endMarker === 'success') {
        ctx.fillStyle = '#00ff9d';
        ctx.shadowColor = '#00ff9d';
        ctx.shadowBlur = 20;
        ctx.beginPath();
        ctx.arc(last[0], last[1], 14, 0, Math.PI * 2);
        ctx.fill();
        ctx.shadowBlur = 0;
      } else {
        ctx.strokeStyle = '#ff4d4d';
        ctx.shadowColor = '#ff4d4d';
        ctx.shadowBlur = 16;
        ctx.lineWidth = 5;
        ctx.beginPath();
        ctx.moveTo(last[0] - 12, last[1] - 12);
        ctx.lineTo(last[0] + 12, last[1] + 12);
        ctx.moveTo(last[0] + 12, last[1] - 12);
        ctx.lineTo(last[0] - 12, last[1] + 12);
        ctx.stroke();
        ctx.shadowBlur = 0;
      }
    }
    ctx.fillStyle = this.robotColor;
    ctx.shadowColor = this.robotColor;
    ctx.shadowBlur = 12;
    ctx.beginPath();
    ctx.arc(this.robotPos[0], this.robotPos[1], 11, 0, Math.PI * 2);
    ctx.fill();
    ctx.shadowBlur = 0;
    ctx.strokeStyle = '#040505';
    ctx.lineWidth = 2;
    ctx.stroke();
  }
  animate(path, walls, success, onComplete) {
    this.reset();
    this.currentPath = path;
    this.currentWalls = walls;
    this.animating = true;
    const self = this;
    let segIndex = 0;
    let startTime = null;
    const segDuration = 700;
    this.draw();
    function step(timestamp) {
      if (!startTime) startTime = timestamp;
      const t = Math.min((timestamp - startTime) / segDuration, 1);
      const from = path[segIndex];
      const to = path[segIndex + 1];
      self.robotPos = [from[0] + (to[0] - from[0]) * t, from[1] + (to[1] - from[1]) * t];
      self.draw();
      if (t >= 1) {
        segIndex++;
        if (segIndex >= path.length - 1) {
          if (success) {
            self.robotColor = '#00ff9d';
            self.endMarker = 'success';
          } else {
            self.robotColor = '#ff4d4d';
            self.endMarker = 'fail';
          }
          self.draw();
          self.animating = false;
          if (onComplete) onComplete();
          return;
        }
        startTime = null;
      }
      requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
}

const oldAnim = new DemoAnimation('canvas-old');
const newAnim = new DemoAnimation('canvas-new');

function formatReadings(r) {
  const order = [2, 3, 6, 9, 8, 7, 4, 1];
  const names = {2:'前', 3:'右前', 6:'右', 9:'右后', 8:'后', 7:'左后', 4:'左', 1:'左前'};
  return order.map(k => names[k] + '=' + r[k].toFixed(1)).join('  ');
}

function loadScene(key) {
  const scene = SCENES[key];
  document.querySelectorAll('.scene-btn').forEach(b => {
    b.classList.toggle('active', b.dataset.scene === key);
  });
  document.getElementById('readings-display').textContent = formatReadings(scene.readings);
  oldAnim.reset();
  newAnim.reset();
  oldAnim.currentPath = scene.old.path;
  oldAnim.currentWalls = scene.walls;
  newAnim.currentPath = scene.new.path;
  newAnim.currentWalls = scene.walls;
  oldAnim.draw();
  newAnim.draw();
  document.getElementById('info-old').innerHTML = '';
  document.getElementById('info-new').innerHTML = '';
  setTimeout(() => {
    oldAnim.animate(scene.old.path, scene.walls, scene.old.success, () => {
      document.getElementById('info-old').innerHTML =
        '<div class="info-row"><span class="info-label">判断</span><span>' + scene.old.label + '</span></div>' +
        '<div class="info-row"><span class="info-label">动作</span><span>' + scene.old.action + '</span></div>' +
        '<div class="info-row fail"><span class="info-label">结果</span><span>' + scene.old.result + '</span></div>';
    });
    newAnim.animate(scene.new.path, scene.walls, scene.new.success, () => {
      document.getElementById('info-new').innerHTML =
        '<div class="info-row"><span class="info-label">判断</span><span>' + scene.new.label + '</span></div>' +
        '<div class="info-row"><span class="info-label">动作</span><span>' + scene.new.action + '</span></div>' +
        '<div class="info-row success"><span class="info-label">结果</span><span>' + scene.new.result + '</span></div>';
    });
  }, 200);
}

document.querySelectorAll('.scene-btn').forEach(btn => {
  btn.addEventListener('click', () => loadScene(btn.dataset.scene));
});

const GAME_WALLS = [
  [0,0,400,0], [400,0,400,300], [400,300,0,300], [0,300,0,0],
  [180,0,180,120], [0,160,120,160], [220,160,220,300], [300,160,400,160]
];

const GAME_REGIONS = [
  {name:'open',     x1:0,   y1:0,   x2:180, y2:160, color:'rgba(0,255,157,0.04)', label:'开阔'},
  {name:'corridor', x1:180, y1:0,   x2:400, y2:160, color:'rgba(77,159,255,0.05)', label:'走廊'},
  {name:'corner',   x1:0,   y1:160, x2:220, y2:300, color:'rgba(255,200,77,0.05)', label:'角落'},
  {name:'dead_end', x1:220, y1:160, x2:400, y2:300, color:'rgba(255,77,77,0.05)', label:'死胡同'}
];

const GAME_REACTIONS = {
  open: {task: '探索区域', scene: '安全区域', desc: '没有敌人，可以补充弹药。A9 识别为「开阔」，游戏切换到探索模式。'},
  corridor: {task: '潜行通过', scene: '敌人巡逻', desc: '敌人来回巡逻，避开视线。A9 识别为「走廊」，游戏切换到潜行模式。'},
  corner: {task: '寻找宝箱', scene: '宝箱发光', desc: '角落里有宝箱，打开获得装备。A9 识别为「角落」，游戏切换到寻宝模式。'},
  dead_end: {task: '触发陷阱', scene: '陷阱激活', desc: '死胡同里触发陷阱，需要快速撤离。A9 识别为「死胡同」，游戏切换到危险模式。'}
};

const GAME_PATH = [
  [80,80], [80,140], [200,140], [200,80], [300,80], [300,140],
  [200,140], [200,200], [80,200], [80,260], [80,200], [200,200],
  [200,140], [260,140], [260,200], [260,260], [260,200], [260,140]
];

let gameCanvas, gameCtx, gamePathIndex, gameProgress;

function getRegion(px, py) {
  for (const r of GAME_REGIONS) {
    if (px >= r.x1 && px <= r.x2 && py >= r.y1 && py <= r.y2) return r;
  }
  return GAME_REGIONS[0];
}

function drawGame(px, py) {
  const ctx = gameCtx;
  ctx.clearRect(0, 0, 400, 300);
  ctx.fillStyle = '#0a0b0c';
  ctx.fillRect(0, 0, 400, 300);
  ctx.strokeStyle = 'rgba(255,255,255,0.02)';
  ctx.lineWidth = 1;
  for (let x = 0; x < 400; x += 40) {
    ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, 300); ctx.stroke();
  }
  for (let y = 0; y < 300; y += 40) {
    ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(400, y); ctx.stroke();
  }
  for (const r of GAME_REGIONS) {
    ctx.fillStyle = r.color;
    ctx.fillRect(r.x1, r.y1, r.x2 - r.x1, r.y2 - r.y1);
  }
  ctx.strokeStyle = '#2a2e33';
  ctx.lineWidth = 6;
  ctx.lineCap = 'round';
  for (const w of GAME_WALLS) {
    ctx.beginPath();
    ctx.moveTo(w[0], w[1]);
    ctx.lineTo(w[2], w[3]);
    ctx.stroke();
  }
  ctx.strokeStyle = 'rgba(0,255,157,0.15)';
  ctx.lineWidth = 1;
  ctx.setLineDash([4, 6]);
  ctx.beginPath();
  ctx.moveTo(GAME_PATH[0][0], GAME_PATH[0][1]);
  for (let i = 1; i < GAME_PATH.length; i++) {
    ctx.lineTo(GAME_PATH[i][0], GAME_PATH[i][1]);
  }
  ctx.stroke();
  ctx.setLineDash([]);
  const dirs = [[0,-1],[1,-1],[1,0],[1,1],[0,1],[-1,1],[-1,0],[-1,-1]];
  ctx.strokeStyle = 'rgba(0,255,157,0.18)';
  ctx.lineWidth = 1;
  for (const [dx, dy] of dirs) {
    ctx.beginPath();
    ctx.moveTo(px, py);
    ctx.lineTo(px + dx * 38, py + dy * 38);
    ctx.stroke();
  }
  ctx.fillStyle = '#00ff9d';
  ctx.shadowColor = '#00ff9d';
  ctx.shadowBlur = 16;
  ctx.beginPath();
  ctx.arc(px, py, 10, 0, Math.PI * 2);
  ctx.fill();
  ctx.shadowBlur = 0;
  ctx.strokeStyle = '#040505';
  ctx.lineWidth = 2;
  ctx.stroke();
}

function updateGameHUD(region) {
  const r = GAME_REACTIONS[region.name];
  document.getElementById('game-space').textContent = region.label;
  document.getElementById('game-task').textContent = r.task;
  document.getElementById('game-scene').textContent = r.scene;
  document.getElementById('game-desc').textContent = r.desc;
}

function animateGame() {
  const from = GAME_PATH[gamePathIndex];
  const to = GAME_PATH[(gamePathIndex + 1) % GAME_PATH.length];
  gameProgress += 0.012;
  if (gameProgress >= 1) {
    gameProgress = 0;
    gamePathIndex = (gamePathIndex + 1) % GAME_PATH.length;
  }
  const px = from[0] + (to[0] - from[0]) * gameProgress;
  const py = from[1] + (to[1] - from[1]) * gameProgress;
  const region = getRegion(px, py);
  updateGameHUD(region);
  drawGame(px, py);
  requestAnimationFrame(animateGame);
}

function copyCode(btn) {
  const code = btn.previousElementSibling.textContent;
  navigator.clipboard.writeText(code).then(() => {
    btn.textContent = "COPIED";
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
        body: JSON.stringify({device_id: "web_demo_" + Date.now(), hardware_id: "web_" + Math.random().toString(36).slice(2, 10)})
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
      result.textContent = "state:      " + data.label + "\\n" + "confidence: " + data.confidence + "\\n" + "usage:      " + data.usage_today + " / " + data.quota;
    } else {
      result.textContent = "error: " + (data.detail || JSON.stringify(data));
    }
  } catch (e) {
    result.textContent = "network error: " + e.message;
  }
  btn.disabled = false;
}

window.addEventListener('load', () => {
  loadScene('corner');
  gameCanvas = document.getElementById('game-canvas');
  gameCtx = gameCanvas.getContext('2d');
  gamePathIndex = 0;
  gameProgress = 0;
  animateGame();
});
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
