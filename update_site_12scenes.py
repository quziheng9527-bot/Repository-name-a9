import os, re

BASE = os.path.expanduser("~/a9")
HTML_PATH = f"{BASE}/server/static/index.html"

with open(HTML_PATH, "r", encoding="utf-8") as f:
    html = f.read()

# ========== 1. 新的 compare-demo section ==========
NEW_SECTION = '''<section id="compare-demo">
  <div class="wrap">
    <h2>效果对比</h2>
    <p style="color:var(--text-dim); font-size:17px; max-width:820px; margin-bottom:36px; line-height:1.85;">
      同样一组读数。左边传统阈值，右边 A9。点按钮切换场景。
    </p>

    <div class="demo-compare">
      <div class="demo-readings">
        <div class="title">当前输入</div>
        <div class="values" id="readings-display">加载中...</div>
      </div>

      <div class="scene-group">
        <div class="scene-group-title">基础方向</div>
        <div class="scene-buttons">
          <button class="scene-btn active" data-scene="open">开阔</button>
          <button class="scene-btn" data-scene="front_wall">前方墙</button>
          <button class="scene-btn" data-scene="left_wall">左墙</button>
          <button class="scene-btn" data-scene="right_wall">右墙</button>
        </div>
      </div>

      <div class="scene-group">
        <div class="scene-group-title">四个角落</div>
        <div class="scene-buttons">
          <button class="scene-btn" data-scene="corner">左前角</button>
          <button class="scene-btn" data-scene="corner_fr">右前角</button>
          <button class="scene-btn" data-scene="corner_bl">左后角</button>
          <button class="scene-btn" data-scene="corner_br">右后角</button>
        </div>
      </div>

      <div class="scene-group">
        <div class="scene-group-title">特殊场景</div>
        <div class="scene-buttons">
          <button class="scene-btn" data-scene="corridor">走廊</button>
          <button class="scene-btn" data-scene="dead_end">死胡同</button>
          <button class="scene-btn" data-scene="door">门口</button>
          <button class="scene-btn" data-scene="glass_door">玻璃门</button>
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
</section>'''

html = re.sub(
    r'<section id="compare-demo">.*?</section>',
    NEW_SECTION,
    html,
    count=1,
    flags=re.DOTALL
)
print("✓ 效果对比 section 已替换（12 场景按钮）")

# ========== 2. 新的 SCENES 对象 ==========
NEW_SCENES = '''const SCENES = {
  open: {
    name: '开阔',
    readings: {2:0.0, 3:0.0, 6:0.0, 9:0.0, 8:0.0, 7:0.0, 4:0.0, 1:0.0},
    walls: [],
    old: {label:'单个传感器噪声', action:'误判为障碍', result:'停止不动', path:[[80,150],[140,150],[150,150]], success:false},
    new: {label:'开阔', action:'保持前进', result:'通过', path:[[80,150],[360,150]], success:true}
  },
  front_wall: {
    name: '前方墙',
    readings: {2:1.0, 3:0.3, 6:0.0, 9:0.0, 8:0.0, 7:0.0, 4:0.0, 1:0.3},
    walls: [[0,80,400,80]],
    old: {label:'前方有障碍', action:'掉头（随机方向）', result:'撞左墙', path:[[200,240],[200,120],[140,90],[80,80]], success:false},
    new: {label:'前方墙', action:'右转', result:'通过', path:[[200,240],[200,140],[340,140]], success:true}
  },
  left_wall: {
    name: '左墙',
    readings: {2:0.2, 3:0.0, 6:0.0, 9:0.0, 8:0.2, 7:0.3, 4:1.0, 1:0.5},
    walls: [[80,0,80,300]],
    old: {label:'读数抖动', action:'摇摆不定', result:'撞左墙', path:[[200,240],[150,180],[100,120],[80,100]], success:false},
    new: {label:'左墙', action:'靠右通过', result:'通过', path:[[200,240],[300,180],[370,150]], success:true}
  },
  right_wall: {
    name: '右墙',
    readings: {2:0.2, 3:0.5, 6:1.0, 9:0.3, 8:0.2, 7:0.0, 4:0.0, 1:0.0},
    walls: [[320,0,320,300]],
    old: {label:'读数抖动', action:'摇摆不定', result:'撞右墙', path:[[200,240],[250,180],[300,120],[320,100]], success:false},
    new: {label:'右墙', action:'靠左通过', result:'通过', path:[[200,240],[100,180],[30,150]], success:true}
  },
  corner: {
    name: '左前角',
    readings: {2:1.0, 3:0.5, 6:0.5, 9:0.0, 8:0.0, 7:0.0, 4:0.5, 1:1.0},
    walls: [[0,80,400,80],[80,0,80,300]],
    old: {label:'前方有障碍', action:'掉头', result:'撞左墙', path:[[200,240],[200,150],[140,110],[80,80]], success:false},
    new: {label:'左前角', action:'后退 + 右转', result:'通过', path:[[200,240],[220,260],[300,270],[370,270]], success:true}
  },
  corner_fr: {
    name: '右前角',
    readings: {2:1.0, 3:1.0, 6:0.5, 9:0.0, 8:0.0, 7:0.0, 4:0.0, 1:0.5},
    walls: [[0,80,400,80],[320,0,320,300]],
    old: {label:'前方有障碍', action:'掉头', result:'撞右墙', path:[[200,240],[200,150],[260,110],[320,80]], success:false},
    new: {label:'右前角', action:'后退 + 左转', result:'通过', path:[[200,240],[180,260],[100,270],[30,270]], success:true}
  },
  corner_bl: {
    name: '左后角',
    readings: {2:0.0, 3:0.0, 6:0.0, 9:0.5, 8:1.0, 7:1.0, 4:0.5, 1:0.0},
    walls: [[80,0,80,300],[0,220,400,220]],
    old: {label:'前方"无障碍"', action:'继续前进', result:'回头撞墙', path:[[200,100],[200,200],[160,240],[80,240]], success:false},
    new: {label:'左后角', action:'保持方向 + 右移', result:'通过', path:[[200,100],[250,100],[340,130],[380,160]], success:true}
  },
  corner_br: {
    name: '右后角',
    readings: {2:0.0, 3:0.5, 6:1.0, 9:1.0, 8:0.5, 7:0.0, 4:0.0, 1:0.0},
    walls: [[320,0,320,300],[0,220,400,220]],
    old: {label:'前方"无障碍"', action:'继续前进', result:'回头撞墙', path:[[200,100],[200,200],[240,240],[320,240]], success:false},
    new: {label:'右后角', action:'保持方向 + 左移', result:'通过', path:[[200,100],[150,100],[60,130],[20,160]], success:true}
  },
  corridor: {
    name: '走廊',
    readings: {2:0.0, 3:0.0, 6:1.0, 9:0.0, 8:0.0, 7:0.0, 4:1.0, 1:0.0},
    walls: [[0,100,400,100],[0,200,400,200]],
    old: {label:'左右都有障碍', action:'犹豫 / 摇摆', result:'撞墙', path:[[80,150],[150,110],[210,90]], success:false},
    new: {label:'走廊', action:'保持前进', result:'通过', path:[[80,150],[360,150]], success:true}
  },
  dead_end: {
    name: '死胡同',
    readings: {2:1.0, 3:0.8, 6:0.8, 9:0.8, 8:1.0, 7:0.8, 4:0.8, 1:0.8},
    walls: [[0,60,400,60],[60,60,60,300],[340,60,340,300]],
    old: {label:'前方有障碍', action:'掉头', result:'撞墙', path:[[200,240],[200,140],[200,70]], success:false},
    new: {label:'死胡同', action:'主动掉头', result:'安全退出', path:[[200,240],[200,270],[200,290]], success:true}
  },
  door: {
    name: '门口',
    readings: {2:0.0, 3:0.8, 6:1.0, 9:0.8, 8:0.0, 7:0.8, 4:1.0, 1:0.8},
    walls: [[0,60,180,60],[220,60,400,60],[0,240,180,240],[220,240,400,240]],
    old: {label:'前方"有障碍"', action:'掉头', result:'错过门口', path:[[80,150],[160,150],[200,130]], success:false},
    new: {label:'门口', action:'穿过', result:'通过', path:[[80,150],[200,150],[300,150],[370,150]], success:true}
  },
  glass_door: {
    name: '玻璃门',
    readings: {2:1.0, 3:1.0, 6:1.0, 9:1.0, 8:0.0, 7:1.0, 4:1.0, 1:1.0},
    walls: [[180,0,180,300]],
    old: {label:'前方有障碍', action:'掉头', result:'绕远路', path:[[80,150],[150,150],[170,120]], success:false},
    new: {label:'玻璃门', action:'减速穿过', result:'通过', path:[[80,150],[180,150],[300,150],[380,150]], success:true}
  }
};'''

html = re.sub(
    r'const SCENES = \{.*?\n\};',
    NEW_SCENES,
    html,
    count=1,
    flags=re.DOTALL
)
print("✓ SCENES 对象已替换（12 场景）")

# ========== 3. 8 个情景标签表格 → 12 个 ==========
OLD_TABLE_HEADER = '<h2>8 个情景标签</h2>'
NEW_TABLE_HEADER = '<h2>12 个情景标签</h2>'
if OLD_TABLE_HEADER in html:
    html = html.replace(OLD_TABLE_HEADER, NEW_TABLE_HEADER, 1)
    print("✓ 表格标题 8 → 12")

with open(HTML_PATH, "w", encoding="utf-8") as f:
    f.write(html)

print()
print("=" * 60)
print("网站已更新到 12 场景")
print("=" * 60)
print()
print("现在重启服务：")
print("  pkill -f uvicorn")
print("  cd ~/a9")
print("  nohup python3 -m uvicorn server.app:app --host 0.0.0.0 --port 8000 > uvicorn.log 2>&1 &")
print()
print("然后浏览器访问 http://42.193.123.239:8000/ 看效果")
