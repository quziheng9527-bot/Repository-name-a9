import os, re

BASE = os.path.expanduser("~/a9")
HTML_PATH = os.path.join(BASE, "server/static/index.html")

with open(HTML_PATH, "r", encoding="utf-8") as f:
    html = f.read()

new_section = '''<section id="start">
  <div class="wrap">
    <h2>快速接入</h2>
    <p style="color:var(--text-dim); font-size:22px; max-width:880px; margin-bottom:72px; line-height:1.7;">
      先看一个具体场景，再决定要不要用。
    </p>

    <!-- 场景 -->
    <div style="margin-bottom:96px;">
      <div style="display:flex; align-items:baseline; gap:20px; margin-bottom:32px;">
        <span style="font-family:var(--mono); font-size:15px; color:var(--text-faint); letter-spacing:0.1em;">场景</span>
        <h3 style="margin:0; font-size:32px;">一台扫地机器人，正在走向墙角</h3>
      </div>

      <p style="color:var(--text-dim); font-size:19px; line-height:1.85; max-width:880px; margin-bottom:16px;">
        它身上有 8 个超声波传感器，分别朝 8 个方向。每个都在实时报一个数——
        <strong style="color:var(--text);">离那边的东西有多近。</strong>
      </p>

      <p style="color:var(--text-faint); font-size:17px; line-height:1.85; max-width:880px; margin-bottom:40px;">
        数越小越远，越大越近。0.0 = 前方空旷，1.0 = 贴上了。
      </p>

      <div style="background:var(--bg-elev); border:1px solid var(--border); border-radius:14px; padding:40px 48px; font-family:var(--mono); font-size:18px; line-height:2.4; max-width:720px;">
        <div style="display:flex; justify-content:space-between;"><span>左前</span><span style="color:var(--text);">0.9</span><span style="color:var(--text-faint); font-size:14px;">← 左边很近了</span></div>
        <div style="display:flex; justify-content:space-between;"><span>前　</span><span style="color:var(--text);">0.9</span><span style="color:var(--text-faint); font-size:14px;">← 前方也很近</span></div>
        <div style="display:flex; justify-content:space-between;"><span>右前</span><span style="color:var(--text);">0.5</span><span style="color:var(--text-faint); font-size:14px;"></span></div>
        <div style="display:flex; justify-content:space-between;"><span>右　</span><span style="color:var(--text);">0.4</span><span style="color:var(--text-faint); font-size:14px;"></span></div>
        <div style="display:flex; justify-content:space-between;"><span>右后</span><span style="color:var(--text);">0.0</span><span style="color:var(--text-faint); font-size:14px;">← 右边空旷</span></div>
        <div style="display:flex; justify-content:space-between;"><span>后　</span><span style="color:var(--text);">0.1</span><span style="color:var(--text-faint); font-size:14px;"></span></div>
        <div style="display:flex; justify-content:space-between;"><span>左后</span><span style="color:var(--text);">0.0</span><span style="color:var(--text-faint); font-size:14px;"></span></div>
        <div style="display:flex; justify-content:space-between;"><span>左　</span><span style="color:var(--text);">0.6</span><span style="color:var(--text-faint); font-size:14px;">← 左边也有点近</span></div>
      </div>

      <p style="color:var(--text-dim); font-size:19px; line-height:1.85; max-width:880px; margin-top:40px;">
        传统做法是：前方有数超过 0.8 → 有障碍 → 掉头。
      </p>

      <p style="color:var(--text-dim); font-size:19px; line-height:1.85; max-width:880px; margin-top:8px;">
        但它分不清——这是<strong style="color:var(--text);">墙角</strong>，还是<strong style="color:var(--text);">一堵墙</strong>？
        墙角该后退转弯，一堵墙该右转绕开。做错了，就撞。
      </p>

      <p style="color:var(--text); font-size:20px; line-height:1.85; max-width:880px; margin-top:32px; font-weight:500;">
        把这 8 个数发给 A9，它回一个字：<span style="font-family:var(--mono); background:var(--bg-elev2); padding:4px 14px; border-radius:6px;">corner</span>
      </p>

      <p style="color:var(--text-dim); font-size:19px; line-height:1.85; max-width:880px; margin-top:16px;">
        机器人一看：哦，是墙角。于是它后退、右转，一次通过。<br>
        不是瞎掉头，是知道自己在哪。
      </p>
    </div>

    <!-- 怎么用 -->
    <div style="margin-bottom:96px;">
      <div style="display:flex; align-items:baseline; gap:20px; margin-bottom:32px;">
        <span style="font-family:var(--mono); font-size:15px; color:var(--text-faint); letter-spacing:0.1em;">怎么用</span>
        <h3 style="margin:0; font-size:32px;">在你机器人主循环里，加两行</h3>
      </div>

      <p style="color:var(--text-dim); font-size:19px; line-height:1.85; max-width:880px; margin-bottom:24px;">
        你的传感器已经在读那 8 个数了。把它们排成一排，发给 A9。
      </p>

      <div class="code" style="font-size:16px; line-height:2.1; padding:36px 44px;"><span class="c"># 主循环里，读 8 个传感器</span>
readings = [左前, 前, 右前, 右, 右后, 后, 左后, 左]

<span class="c"># 发给 A9，拿回一个标签</span>
r = requests.post(<span class="s">"http://42.193.123.239:8000/demo"</span>,
                  json={<span class="s">"readings"</span>: readings})
label = r.json()[<span class="s">"label"</span>]

<span class="c"># label 就是 corner / corridor / door / ...</span>
<span class="c"># 你的控制逻辑照旧，只是判断依据从"前方数"变成了"label"</span>
<span class="k">if</span> label == <span class="s">"corner"</span>:
    robot.backward(); robot.turn(<span class="n">90</span>)
<span class="k">elif</span> label == <span class="s">"corridor"</span>:
    robot.forward()</div>
      <button class="copy" onclick="copyCode(this)">复制</button>

      <div class="note" style="font-size:17px; line-height:1.95; padding:32px 40px; margin-top:32px;">
        <strong style="font-size:18px;">顺序不能反</strong>
        这 8 个数在 A9 里按固定顺序对应 8 个方向：<br>
        <span style="font-family:var(--mono); color:var(--text);">左前、前、右前、右、右后、后、左后、左</span><br><br>
        跟你的传感器摆放顺序对齐。摆错了，识别就错了。
      </div>
    </div>

    <!-- 先试 -->
    <div style="margin-bottom:96px;">
      <div style="display:flex; align-items:baseline; gap:20px; margin-bottom:32px;">
        <span style="font-family:var(--mono); font-size:15px; color:var(--text-faint); letter-spacing:0.1em;">先试</span>
        <h3 style="margin:0; font-size:32px;">不想写代码？拖一下就知道</h3>
      </div>

      <p style="color:var(--text-dim); font-size:19px; line-height:1.85; max-width:880px; margin-bottom:40px;">
        下面 8 个滑块 = 你机器人的 8 个方向。<br>
        随便拖几下，点运行，看 A9 给你什么标签。
      </p>

      <div style="display:grid; grid-template-columns:1fr 1fr; gap:20px 56px; margin-bottom:40px;">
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

    <!-- 测自己的数据 -->
    <div>
      <div style="display:flex; align-items:baseline; gap:20px; margin-bottom:32px;">
        <span style="font-family:var(--mono); font-size:15px; color:var(--text-faint); letter-spacing:0.1em;">验证</span>
        <h3 style="margin:0; font-size:32px;">拿你自己的数据测</h3>
      </div>

      <p style="color:var(--text-dim); font-size:19px; line-height:1.85; max-width:880px; margin-bottom:24px;">
        上面都是我们给的数。要真信，得看你自己的。
      </p>

      <p style="color:var(--text-dim); font-size:19px; line-height:1.85; max-width:880px; margin-bottom:40px;">
        从你的机器人日志里导出 200 条数据，存成 CSV，拖进测试器。
        A9 会在你的数据上逐条跑，给你准确率报告。
      </p>

      <a href="/test" style="display:inline-block; background:var(--text); color:#fff;
         padding:20px 56px; border-radius:10px; font-size:18px; font-weight:500;
         text-decoration:none; transition:opacity .15s; font-family:inherit;">
        打开 A9 测试器 →
      </a>

      <div class="note" style="font-size:17px; line-height:1.95; padding:32px 40px; margin-top:40px; max-width:880px;">
        <strong style="font-size:18px;">CSV 长这样</strong>
        <span style="font-family:var(--mono); color:var(--text);">r0,r1,r2,r3,r4,r5,r6,r7,label</span><br>
        每一行是你机器人的一组读数 + 一个真值标签。<br>
        测试器会算出准确率、混淆矩阵、错误样本。
      </div>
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
    print("WARNING: section not found")
else:
    with open(HTML_PATH, "w", encoding="utf-8") as f:
        f.write(html_new)
    print("Updated 快速接入 section")

print("")
print("Done. Restart service.")
