import os, re

BASE = os.path.expanduser("~/a9")
HTML_PATH = os.path.join(BASE, "server/static/index.html")

with open(HTML_PATH, "r", encoding="utf-8") as f:
    html = f.read()

new_section = '''<section id="start">
  <div class="wrap">
    <h2>三步上手</h2>
    <p style="color:var(--text-dim); font-size:22px; max-width:860px; margin-bottom:64px; line-height:1.7;">
      不用注册，不用 Key，不用读文档。<br>
      先玩一下，再看怎么接到你自己的程序里。
    </p>

    <!-- 第 1 步：直接玩 -->
    <div style="margin-bottom:96px;">
      <div style="display:flex; align-items:baseline; gap:20px; margin-bottom:28px;">
        <span style="font-family:var(--mono); font-size:15px; color:var(--text-faint); letter-spacing:0.1em;">第一步</span>
        <h3 style="margin:0; font-size:30px;">先试试</h3>
      </div>
      <p style="color:var(--text-dim); font-size:19px; margin-bottom:12px; line-height:1.75; max-width:820px;">
        下面 8 个滑块，对应 8 个方向。
        <strong style="color:var(--text);">滑块拖到右边 = 很近，拖到左边 = 很远。</strong>
      </p>
      <p style="color:var(--text-faint); font-size:17px; margin-bottom:40px; line-height:1.75;">
        随便拖几个，点「运行」，看它给你什么标签。
      </p>

      <div style="display:grid; grid-template-columns:1fr 1fr; gap:16px 48px; margin-bottom:40px;">
        <div>
          <div style="display:flex; justify-content:space-between; align-items:baseline; margin-bottom:10px;">
            <span style="font-size:17px; font-weight:500;">前方</span>
            <span style="font-family:var(--mono); font-size:16px; color:var(--text-dim);" id="rv2">0.9</span>
          </div>
          <input type="range" id="sr2" min="0" max="1" step="0.1" value="0.9" oninput="syncInput(2)" style="width:100%; height:6px; accent-color:#0d0d0d;">
        </div>
        <div>
          <div style="display:flex; justify-content:space-between; align-items:baseline; margin-bottom:10px;">
            <span style="font-size:17px; font-weight:500;">右前</span>
            <span style="font-family:var(--mono); font-size:16px; color:var(--text-dim);" id="rv3">0.5</span>
          </div>
          <input type="range" id="sr3" min="0" max="1" step="0.1" value="0.5" oninput="syncInput(3)" style="width:100%; height:6px; accent-color:#0d0d0d;">
        </div>
        <div>
          <div style="display:flex; justify-content:space-between; align-items:baseline; margin-bottom:10px;">
            <span style="font-size:17px; font-weight:500;">右方</span>
            <span style="font-family:var(--mono); font-size:16px; color:var(--text-dim);" id="rv6">0.4</span>
          </div>
          <input type="range" id="sr6" min="0" max="1" step="0.1" value="0.4" oninput="syncInput(6)" style="width:100%; height:6px; accent-color:#0d0d0d;">
        </div>
        <div>
          <div style="display:flex; justify-content:space-between; align-items:baseline; margin-bottom:10px;">
            <span style="font-size:17px; font-weight:500;">右后</span>
            <span style="font-family:var(--mono); font-size:16px; color:var(--text-dim);" id="rv9">0.0</span>
          </div>
          <input type="range" id="sr9" min="0" max="1" step="0.1" value="0.0" oninput="syncInput(9)" style="width:100%; height:6px; accent-color:#0d0d0d;">
        </div>
        <div>
          <div style="display:flex; justify-content:space-between; align-items:baseline; margin-bottom:10px;">
            <span style="font-size:17px; font-weight:500;">后方</span>
            <span style="font-family:var(--mono); font-size:16px; color:var(--text-dim);" id="rv8">0.1</span>
          </div>
          <input type="range" id="sr8" min="0" max="1" step="0.1" value="0.1" oninput="syncInput(8)" style="width:100%; height:6px; accent-color:#0d0d0d;">
        </div>
        <div>
          <div style="display:flex; justify-content:space-between; align-items:baseline; margin-bottom:10px;">
            <span style="font-size:17px; font-weight:500;">左后</span>
            <span style="font-family:var(--mono); font-size:16px; color:var(--text-dim);" id="rv7">0.0</span>
          </div>
          <input type="range" id="sr7" min="0" max="1" step="0.1" value="0.0" oninput="syncInput(7)" style="width:100%; height:6px; accent-color:#0d0d0d;">
        </div>
        <div>
          <div style="display:flex; justify-content:space-between; align-items:baseline; margin-bottom:10px;">
            <span style="font-size:17px; font-weight:500;">左方</span>
            <span style="font-family:var(--mono); font-size:16px; color:var(--text-dim);" id="rv4">0.6</span>
          </div>
          <input type="range" id="sr4" min="0" max="1" step="0.1" value="0.6" oninput="syncInput(4)" style="width:100%; height:6px; accent-color:#0d0d0d;">
        </div>
        <div>
          <div style="display:flex; justify-content:space-between; align-items:baseline; margin-bottom:10px;">
            <span style="font-size:17px; font-weight:500;">左前</span>
            <span style="font-family:var(--mono); font-size:16px; color:var(--text-dim);" id="rv1">0.9</span>
          </div>
          <input type="range" id="sr1" min="0" max="1" step="0.1" value="0.9" oninput="syncInput(1)" style="width:100%; height:6px; accent-color:#0d0d0d;">
        </div>
      </div>

      <input type="hidden" id="r2" value="0.9">
      <input type="hidden" id="r3" value="0.5">
      <input type="hidden" id="r6" value="0.4">
      <input type="hidden" id="r9" value="0.0">
      <input type="hidden" id="r8" value="0.1">
      <input type="hidden" id="r7" value="0.0">
      <input type="hidden" id="r4" value="0.6">
      <input type="hidden" id="r1" value="0.9">

      <button class="btn" id="btn" onclick="predict()" style="font-size:18px; padding:20px 56px;">运行 →</button>

      <div id="result" class="result" style="font-size:20px; padding:40px; margin-top:40px; min-height:130px; line-height:1.8;">
        点上面「运行」，结果会显示在这里。
      </div>
    </div>

    <!-- 第 2 步：接入 -->
    <div style="margin-bottom:96px;">
      <div style="display:flex; align-items:baseline; gap:20px; margin-bottom:28px;">
        <span style="font-family:var(--mono); font-size:15px; color:var(--text-faint); letter-spacing:0.1em;">第二步</span>
        <h3 style="margin:0; font-size:30px;">接到你自己的程序里</h3>
      </div>
      <p style="color:var(--text-dim); font-size:19px; margin-bottom:32px; line-height:1.75; max-width:820px;">
        就用你刚才拖的那 8 个数。一行代码发出去，一行代码拿结果。
      </p>

      <div class="code" style="font-size:16px; line-height:2.1; padding:36px 44px;"><span class="c"># 只需要这两行</span>
<span class="k">import</span> requests

r = requests.post(<span class="s">"http://42.193.123.239:8000/demo"</span>,
                  json={<span class="s">"readings"</span>: [<span class="n">0.9</span>, <span class="n">0.5</span>, <span class="n">0.4</span>, <span class="n">0.0</span>,
                                <span class="n">0.1</span>, <span class="n">0.0</span>, <span class="n">0.6</span>, <span class="n">0.9</span>]})

<span class="k">print</span>(r.json())
<span class="c"># → {'label': 'corner', 'confidence': 1.0}</span></div>
      <button class="copy" onclick="copyCode(this)">复制</button>

      <div class="note" style="font-size:17px; line-height:1.9; padding:30px 40px; margin-top:36px;">
        <strong style="font-size:18px;">这段代码在做什么？</strong>
        把 8 个数发给 <span style="font-family:var(--mono); color:var(--text);">/demo</span>，它返回一个标签。<br>
        就这么简单。不需要注册，不需要 Key。<br><br>
        如果你的程序不是 Python，用 curl 或 JavaScript 也一样：
      </div>

      <div class="code" style="font-size:15px; line-height:1.95; padding:28px 36px; margin-top:24px;"><span class="c"># curl 版本</span>
curl -X POST <span class="s">"http://42.193.123.239:8000/demo"</span> \\
  -H <span class="s">"Content-Type: application/json"</span> \\
  -d <span class="s">'{"readings":[0.9,0.5,0.4,0.0,0.1,0.0,0.6,0.9]}'</span></div>
      <button class="copy" onclick="copyCode(this)">复制</button>

      <div class="code" style="font-size:15px; line-height:1.95; padding:28px 36px; margin-top:24px;"><span class="c">// JavaScript 版本</span>
<span class="k">const</span> r = <span class="k">await</span> fetch(<span class="s">"http://42.193.123.239:8000/demo"</span>, {
  method: <span class="s">"POST"</span>,
  headers: {<span class="s">"Content-Type"</span>: <span class="s">"application/json"</span>},
  body: JSON.stringify({readings: [<span class="n">0.9</span>,<span class="n">0.5</span>,<span class="n">0.4</span>,<span class="n">0.0</span>,<span class="n">0.1</span>,<span class="n">0.0</span>,<span class="n">0.6</span>,<span class="n">0.9</span>]})
});
console.log(<span class="k">await</span> r.json());</div>
      <button class="copy" onclick="copyCode(this)">复制</button>
    </div>

    <!-- 第 3 步：正式用 -->
    <div>
      <div style="display:flex; align-items:baseline; gap:20px; margin-bottom:28px;">
        <span style="font-family:var(--mono); font-size:15px; color:var(--text-faint); letter-spacing:0.1em;">第三步</span>
        <h3 style="margin:0; font-size:30px;">要正式用，加一把 Key</h3>
      </div>
      <p style="color:var(--text-dim); font-size:19px; margin-bottom:32px; line-height:1.75; max-width:820px;">
        上面的 <span style="font-family:var(--mono); color:var(--text);">/demo</span> 不限次数，适合试。
        真正上线前，注册拿一把 Key，后面调 <span style="font-family:var(--mono); color:var(--text);">/predict</span>。
        免费 1000 次/天。
      </p>

      <details style="padding:32px 40px; background:var(--bg-elev); border:1px solid var(--border); border-radius:12px;">
        <summary style="font-size:18px; font-weight:500; color:var(--text); cursor:pointer; outline:none;">
          点开看：怎么拿 Key，怎么用 Key
        </summary>
        <div style="margin-top:32px; color:var(--text-dim); font-size:17px; line-height:1.9;">
          <p style="font-weight:600; color:var(--text); margin-bottom:16px; font-size:19px;">① 拿 Key（只做一次）</p>
          <div class="code" style="font-size:15px; line-height:2;"><span class="k">import</span> requests

r = requests.post(<span class="s">"http://42.193.123.239:8000/register"</span>,
                  json={<span class="s">"device_id"</span>: <span class="s">"my_app"</span>,
                        <span class="s">"hardware_id"</span>: <span class="s">"abc123"</span>})

api_key = r.json()[<span class="s">"api_key"</span>]
<span class="k">print</span>(api_key)
<span class="c"># → 'sk_live_xxxx'  ← 把它存起来，以后不用再注册</span></div>
          <button class="copy" onclick="copyCode(this)">复制</button>

          <p style="color:var(--text-faint); font-size:16px; margin-top:20px; line-height:1.8;">
            <strong style="color:var(--text);">device_id 和 hardware_id 随便填。</strong>
            给你的设备起个名，配一串随机字符。只要唯一就行。
          </p>

          <p style="font-weight:600; color:var(--text); margin-top:44px; margin-bottom:16px; font-size:19px;">② 用 Key 调用（每次用）</p>
          <div class="code" style="font-size:15px; line-height:2;"><span class="k">import</span> requests

r = requests.post(<span class="s">"http://42.193.123.239:8000/predict"</span>,
                  json={<span class="s">"readings"</span>: [<span class="n">0.9</span>, <span class="n">0.5</span>, <span class="n">0.4</span>, <span class="n">0.0</span>,
                                <span class="n">0.1</span>, <span class="n">0.0</span>, <span class="n">0.6</span>, <span class="n">0.9</span>]},
                  headers={<span class="s">"X-API-Key"</span>: api_key})

<span class="k">print</span>(r.json())
<span class="c"># → {'label': 'corner', 'confidence': 1.0,</span>
<span class="c">#    'usage_today': 1, 'quota': 1000}</span></div>
          <button class="copy" onclick="copyCode(this)">复制</button>

          <p style="color:var(--text-faint); font-size:16px; margin-top:20px; line-height:1.8;">
            跟 <span style="font-family:var(--mono); color:var(--text);">/demo</span> 一样，只是多了一个 header。
            返回里多了 <span style="font-family:var(--mono); color:var(--text);">usage_today</span>（今天用了多少次）和 <span style="font-family:var(--mono); color:var(--text);">quota</span>（上限）。
          </p>
        </div>
      </details>
    </div>
  </div>
</section>'''

html_new = re.sub(
    r'<section id="start">.*?</section>\s*<div class="wrap">\s*<div class="divider">在线试用</div>\s*</div>\s*<section id="demo">.*?</section>',
    new_section,
    html,
    count=1,
    flags=re.DOTALL
)

if html_new == html:
    print("Pattern 1 failed, trying fallback...")
    html_new = re.sub(
        r'<section id="start">.*?</section>',
        new_section,
        html,
        count=1,
        flags=re.DOTALL
    )

if html_new == html:
    print("WARNING: section not found")
else:
    with open(HTML_PATH, "w", encoding="utf-8") as f:
        f.write(html_new)
    print("Updated 三步上手 section")

# 加上 syncInput 函数
with open(HTML_PATH, "r", encoding="utf-8") as f:
    html2 = f.read()

if "function syncInput" not in html2:
    html2 = html2.replace(
        "function copyCode(btn) {",
        '''function syncInput(n) {
  const slider = document.getElementById("sr" + n);
  const hidden = document.getElementById("r" + n);
  const label = document.getElementById("rv" + n);
  const v = parseFloat(slider.value);
  hidden.value = v;
  label.textContent = v.toFixed(1);
}

function copyCode(btn) {''',
        1
    )
    with open(HTML_PATH, "w", encoding="utf-8") as f:
        f.write(html2)
    print("Added syncInput()")
else:
    print("syncInput already exists")

print("")
print("Done. Restart service.")
