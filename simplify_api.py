import os, re

BASE = os.path.expanduser("~/a9")
HTML_PATH = os.path.join(BASE, "server/static/index.html")

with open(HTML_PATH, "r", encoding="utf-8") as f:
    html = f.read()

new_section = '''<section id="start">
  <div class="wrap">
    <h2>快速接入</h2>
    <p style="color:var(--text-dim); font-size:22px; max-width:860px; margin-bottom:16px; line-height:1.7;">
      复制下面这段代码。运行。
    </p>
    <p style="color:var(--text-faint); font-size:18px; max-width:860px; margin-bottom:48px; line-height:1.8;">
      不用注册。不用 Key。不用读文档。8 个数进去，一个标签出来。
    </p>

    <div class="code" style="font-size:17px; line-height:2; padding:40px 48px;"><span class="k">import</span> requests

r = requests.post(<span class="s">"http://42.193.123.239:8000/demo"</span>,
                  json={<span class="s">"readings"</span>: [<span class="n">0.9</span>, <span class="n">0.5</span>, <span class="n">0.4</span>, <span class="n">0.0</span>,
                                <span class="n">0.1</span>, <span class="n">0.0</span>, <span class="n">0.6</span>, <span class="n">0.9</span>]})

<span class="k">print</span>(r.json())
<span class="c"># → {'label': 'corner', 'confidence': 1.0}</span></div>
    <button class="copy" onclick="copyCode(this)">复制</button>

    <div class="note" style="font-size:18px; line-height:1.95; padding:32px 40px; margin-top:48px;">
      <strong style="font-size:19px;">8 个数是什么意思？</strong>
      按顺序对应 8 个方向：<br>
      <span style="font-family:var(--mono); color:var(--text);">前、右前、右、右后、后、左后、左、左前</span><br><br>
      每个数 0.0~1.0。<span style="color:var(--text); font-weight:600;">1.0 = 很近，0.0 = 很远。</span>
    </div>

    <details style="margin-top:40px; padding:28px 32px; background:var(--bg-elev); border:1px solid var(--border); border-radius:10px;">
      <summary style="font-size:17px; font-weight:500; color:var(--text); cursor:pointer; outline:none;">
        要正式接入自己的系统？点这里 →
      </summary>
      <div style="margin-top:28px; color:var(--text-dim); font-size:16px; line-height:1.85;">
        <p style="margin-bottom:20px;">
          <code>/demo</code> 适合试用，不限次数（但别刷）。正式接入用 <code>/register</code> 拿 Key，然后调 <code>/predict</code>。
        </p>

        <p style="font-weight:600; color:var(--text); margin-bottom:12px; font-size:17px;">第一步：拿 Key（只做一次）</p>
        <div class="code" style="font-size:15px;"><span class="k">import</span> requests

r = requests.post(<span class="s">"http://42.193.123.239:8000/register"</span>,
                  json={<span class="s">"device_id"</span>: <span class="s">"my_app"</span>,
                        <span class="s">"hardware_id"</span>: <span class="s">"abc123"</span>})
api_key = r.json()[<span class="s">"api_key"</span>]
<span class="k">print</span>(api_key)   <span class="c"># → 'sk_live_xxxx'  ← 存起来</span></div>
        <button class="copy" onclick="copyCode(this)">复制</button>

        <p style="font-weight:600; color:var(--text); margin-top:28px; margin-bottom:12px; font-size:17px;">第二步：拿 Key 调用（每次用）</p>
        <div class="code" style="font-size:15px;"><span class="k">import</span> requests

r = requests.post(<span class="s">"http://42.193.123.239:8000/predict"</span>,
                  json={<span class="s">"readings"</span>: [<span class="n">0.9</span>, <span class="n">0.5</span>, <span class="n">0.4</span>, <span class="n">0.0</span>,
                                <span class="n">0.1</span>, <span class="n">0.0</span>, <span class="n">0.6</span>, <span class="n">0.9</span>]},
                  headers={<span class="s">"X-API-Key"</span>: api_key})
<span class="k">print</span>(r.json())</div>
        <button class="copy" onclick="copyCode(this)">复制</button>

        <p style="margin-top:24px; color:var(--text-faint); font-size:15px; font-family:var(--mono);">
          /register 只做一次，/predict 每次用。免费 1000 次/天。
        </p>
      </div>
    </details>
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
    print("Updated 快速接入 section")

print("")
print("Done. Restart service.")
