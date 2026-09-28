import os, re

BASE = os.path.expanduser("~/a9")
APP = os.path.join(BASE, "server/app.py")
STATIC = os.path.join(BASE, "server/static")

# ========== 1. 给 app.py 加 /test 端点 ==========
with open(APP, "r", encoding="utf-8") as f:
    app_content = f.read()

if '@app.post("/test")' not in app_content:
    # 加 imports
    if "from fastapi import UploadFile, File" not in app_content:
        app_content = app_content.replace(
            "from fastapi import FastAPI, HTTPException, Header",
            "from fastapi import FastAPI, HTTPException, Header, UploadFile, File"
        )
    app_content += '''

# ============ A9 测试器 ============

@app.get("/test", response_class=HTMLResponse, include_in_schema=False)
def test_page():
    with open("server/static/test.html", "r", encoding="utf-8") as f:
        return f.read()


@app.post("/test")
async def run_test(file: UploadFile = File(...)):
    """上传 CSV，返回准确率报告。"""
    import csv
    import io

    content = await file.read()
    try:
        text = content.decode("utf-8")
    except UnicodeDecodeError:
        text = content.decode("gbk", errors="ignore")

    reader = csv.DictReader(io.StringIO(text))
    rows = list(reader)

    if not rows:
        raise HTTPException(400, "CSV 是空的")

    # 检查列名
    headers = [h.strip().lower() for h in rows[0].keys()]
    needed = ["r0","r1","r2","r3","r4","r5","r6","r7","label"]
    missing = [n for n in needed if n not in headers]
    if missing:
        raise HTTPException(400, "缺少列: " + ", ".join(missing))

    positions = [2, 3, 6, 9, 8, 7, 4, 1]

    total = 0
    correct = 0
    per_label = {}
    errors = []

    for i, row in enumerate(rows):
        try:
            readings_list = [float(row["r" + str(j)]) for j in range(8)]
        except (ValueError, KeyError):
            continue
        truth = str(row["label"]).strip()
        if not truth:
            continue

        rd = {}
        for j, p in enumerate(positions):
            v = max(0.0, min(1.0, readings_list[j]))
            rd[p] = v

        code = encoder.encode(rd)
        feat = extract_features(code)
        pred = clf.predict(feat)
        proba = clf.predict_proba(feat)

        total += 1
        if truth not in per_label:
            per_label[truth] = {"correct": 0, "total": 0}
        per_label[truth]["total"] += 1
        if pred == truth:
            correct += 1
            per_label[truth]["correct"] += 1
        else:
            if len(errors) < 20:
                errors.append({
                    "truth": truth,
                    "pred": pred,
                    "confidence": round(float(proba.get(pred, 0.0)), 4),
                    "readings": [round(v, 2) for v in readings_list],
                })

    accuracy = round(correct / total * 100, 1) if total > 0 else 0

    by_label = []
    for name, d in sorted(per_label.items()):
        by_label.append({
            "label": name,
            "correct": d["correct"],
            "total": d["total"],
            "accuracy": round(d["correct"] / d["total"] * 100, 1) if d["total"] > 0 else 0,
        })

    return {
        "total": total,
        "correct": correct,
        "accuracy": accuracy,
        "by_label": by_label,
        "errors": errors,
    }
'''
    with open(APP, "w", encoding="utf-8") as f:
        f.write(app_content)
    print("Added /test endpoint")
else:
    print("/test already exists")

# ========== 2. 写 test.html ==========
TEST_HTML = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>A9 测试器 · 用你自己的数据测</title>
<style>
:root {
  --bg: #ffffff; --bg-elev: #fafafa; --bg-elev2: #f4f4f4;
  --border: #ececec; --border-hi: #d4d4d4;
  --text: #0d0d0d; --text-dim: #555; --text-faint: #888;
  --fail: #d32f2f; --ok: #2e7d32;
  --mono: "SF Mono","Monaco","Consolas","Menlo",monospace;
}
* { margin:0; padding:0; box-sizing:border-box; }
body {
  font-family:-apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",sans-serif;
  background:var(--bg); color:var(--text); line-height:1.7; font-size:17px;
}
.wrap { max-width:960px; margin:0 auto; padding:0 32px; }
nav { border-bottom:1px solid var(--border); padding:20px 0;
  background:rgba(255,255,255,0.92); backdrop-filter:blur(12px);
  position:sticky; top:0; z-index:100; }
nav .inner { display:flex; align-items:center; justify-content:space-between; }
nav .brand { font-size:18px; font-weight:600; }
nav a { color:var(--text-dim); text-decoration:none; font-size:16px; }
nav a:hover { color:var(--text); }

.hero { padding:80px 0 48px; }
.hero h1 { font-size:52px; font-weight:500; letter-spacing:-0.03em;
  line-height:1.15; margin-bottom:24px; }
.hero p { font-size:20px; color:var(--text-dim); max-width:720px;
  line-height:1.75; }

section { padding:48px 0; }
section.border { border-top:1px solid var(--border); }

.dropzone {
  border:2px dashed var(--border-hi); border-radius:14px;
  padding:80px 40px; text-align:center; cursor:pointer;
  transition:all .2s; background:var(--bg-elev); margin-top:24px;
}
.dropzone:hover { border-color:var(--text); background:var(--bg-elev2); }
.dropzone.dragging { border-color:var(--text); background:var(--bg-elev2); }
.dropzone .big { font-size:22px; font-weight:500; margin-bottom:12px; }
.dropzone .small { font-size:15px; color:var(--text-faint); font-family:var(--mono); }

.csv-help {
  background:var(--bg-elev); border:1px solid var(--border);
  border-radius:10px; padding:24px 28px; margin-top:28px;
  font-family:var(--mono); font-size:14.5px; line-height:1.9;
  color:var(--text-dim); white-space:pre; overflow-x:auto;
}
.csv-help .hl { color:var(--text); font-weight:600; }

.report { margin-top:48px; }
.report h2 { font-size:20px; font-weight:600; margin-bottom:28px;
  color:var(--text); letter-spacing:-0.01em; }
.big-acc {
  display:flex; align-items:baseline; gap:20px; margin-bottom:40px;
  padding:36px 40px; background:var(--bg-elev);
  border-radius:14px; border:1px solid var(--border);
}
.big-acc .num { font-size:72px; font-weight:500; letter-spacing:-0.04em;
  font-family:var(--mono); line-height:1; }
.big-acc .unit { font-size:32px; color:var(--text-dim); font-family:var(--mono); }
.big-acc .label { font-size:17px; color:var(--text-dim); margin-left:auto; text-align:right; line-height:1.6; }

.label-table { width:100%; border-collapse:collapse; font-size:16px;
  font-family:var(--mono); margin-bottom:40px; }
.label-table th, .label-table td { padding:16px 14px; text-align:left;
  border-bottom:1px solid var(--border); }
.label-table th { font-weight:500; color:var(--text-faint); font-size:13px;
  letter-spacing:0.1em; text-transform:uppercase; }
.label-table td:first-child { color:var(--text); font-weight:600; }
.label-table td.ok { color:var(--ok); font-weight:600; }
.label-table td.bad { color:var(--fail); font-weight:600; }

.errors h3 { font-size:18px; font-weight:600; margin-bottom:20px; }
.error-item { padding:20px 24px; background:var(--bg-elev);
  border:1px solid var(--border); border-radius:10px;
  margin-bottom:14px; font-family:var(--mono); font-size:14.5px; line-height:1.8; }
.error-item .row { display:flex; gap:16px; }
.error-item .k { color:var(--text-faint); min-width:70px; }
.error-item .v { color:var(--text); }
.error-item .truth { color:var(--fail); font-weight:600; }
.error-item .pred { color:var(--text); font-weight:600; }

.btn { background:var(--text); color:#fff; border:none;
  padding:14px 32px; border-radius:8px; font-size:16px;
  font-weight:500; cursor:pointer; margin-top:20px;
  transition:all .15s; }
.btn:hover { opacity:0.85; }

footer { padding:56px 0; color:var(--text-faint); font-size:14px;
  border-top:1px solid var(--border); font-family:var(--mono);
  margin-top:80px; }
footer a { color:var(--text-faint); text-decoration:none; }

@media (max-width:768px) {
  .wrap { padding:0 20px; }
  .hero h1 { font-size:36px; }
  .hero p { font-size:17px; }
  .dropzone { padding:48px 20px; }
  .big-acc { padding:24px 22px; flex-wrap:wrap; }
  .big-acc .num { font-size:52px; }
  .big-acc .label { margin-left:0; width:100%; text-align:left; margin-top:12px; }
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
    <h1>用你自己的数据测。</h1>
    <p>把扫地机、AGV 或者任何机器人的传感器日志拖进来。
       3 秒后，看 A9 在你场景下的准确率。</p>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="dropzone" id="dropzone">
      <div class="big">拖 CSV 到这里</div>
      <div class="small">或者点击选择文件</div>
      <input type="file" id="file-input" accept=".csv" style="display:none;">
    </div>

    <div class="csv-help"><span class="hl">CSV 格式（第一行是列名）：</span>
r0,r1,r2,r3,r4,r5,r6,r7,label
0.9,0.5,0.4,0.0,0.1,0.0,0.6,0.9,corner
0.1,0.1,0.9,0.1,0.1,0.1,0.9,0.1,corridor
0.9,0.9,0.8,0.1,0.0,0.1,0.8,0.9,dead_end

<span class="hl">r0~r7：</span>8 个方向，顺序是 前、右前、右、右后、后、左后、左、左前
<span class="hl">label：</span>真值标签，8 种之一
  open / front_wall / left_wall / right_wall
  corner / corridor / dead_end / door</div>
  </div>
</section>

<section class="border" id="report-section" style="display:none;">
  <div class="wrap">
    <div class="report" id="report"></div>
  </div>
</section>

<footer>
  <div class="wrap">
    <div>空间动力引擎 · A9 测试器</div>
    <div style="margin-top:8px;">
      <a href="mailto:303450069@qq.com">303450069@qq.com</a>
    </div>
  </div>
</footer>

<script>
const dz = document.getElementById("dropzone");
const input = document.getElementById("file-input");
const reportSection = document.getElementById("report-section");
const report = document.getElementById("report");

dz.addEventListener("click", () => input.click());
dz.addEventListener("dragover", e => {
  e.preventDefault();
  dz.classList.add("dragging");
});
dz.addEventListener("dragleave", () => dz.classList.remove("dragging"));
dz.addEventListener("drop", e => {
  e.preventDefault();
  dz.classList.remove("dragging");
  const file = e.dataTransfer.files[0];
  if (file) upload(file);
});
input.addEventListener("change", e => {
  const file = e.target.files[0];
  if (file) upload(file);
});

async function upload(file) {
  dz.querySelector(".big").textContent = "正在测试 " + file.name + " ...";
  dz.querySelector(".small").textContent = "请稍候";

  const fd = new FormData();
  fd.append("file", file);

  try {
    const res = await fetch("/test", { method: "POST", body: fd });
    const data = await res.json();
    if (!res.ok) {
      alert("出错了：" + (data.detail || JSON.stringify(data)));
      dz.querySelector(".big").textContent = "拖 CSV 到这里";
      dz.querySelector(".small").textContent = "或者点击选择文件";
      return;
    }
    renderReport(data, file.name);
    reportSection.style.display = "block";
    reportSection.scrollIntoView({ behavior: "smooth" });
  } catch (e) {
    alert("网络错误：" + e.message);
    dz.querySelector(".big").textContent = "拖 CSV 到这里";
    dz.querySelector(".small").textContent = "或者点击选择文件";
  }
}

function renderReport(data, filename) {
  let html = "";
  html += '<h2>测试报告 · ' + filename + '</h2>';

  html += '<div class="big-acc">';
  html += '<span class="num">' + data.accuracy + '</span>';
  html += '<span class="unit">%</span>';
  html += '<span class="label">总样本 ' + data.total +
          '<br>正确 ' + data.correct +
          '<br>错误 ' + (data.total - data.correct) + '</span>';
  html += '</div>';

  html += '<h3 style="font-size:18px; font-weight:600; margin-bottom:18px;">按标签拆分</h3>';
  html += '<table class="label-table">';
  html += '<tr><th>标签</th><th>正确 / 总数</th><th>准确率</th></tr>';
  for (const row of data.by_label) {
    const cls = row.accuracy >= 90 ? "ok" : (row.accuracy >= 70 ? "" : "bad");
    html += '<tr>';
    html += '<td>' + row.label + '</td>';
    html += '<td>' + row.correct + ' / ' + row.total + '</td>';
    html += '<td class="' + cls + '">' + row.accuracy + '%</td>';
    html += '</tr>';
  }
  html += '</table>';

  if (data.errors && data.errors.length > 0) {
    html += '<div class="errors">';
    html += '<h3>错误样本（最多显示 20 个）</h3>';
    for (const e of data.errors) {
      html += '<div class="error-item">';
      html += '<div class="row"><span class="k">真值</span><span class="truth">' + e.truth + '</span></div>';
      html += '<div class="row"><span class="k">预测</span><span class="pred">' + e.pred + '</span> <span style="color:var(--text-faint);">置信度 ' + e.confidence + '</span></div>';
      html += '<div class="row"><span class="k">读数</span><span class="v">[' + e.readings.join(", ") + ']</span></div>';
      html += '</div>';
    }
    html += '</div>';
  } else {
    html += '<p style="color:var(--ok); font-weight:600; font-size:16px;">全部正确，没有错误样本。</p>';
  }

  report.innerHTML = html;
}
</script>
</body>
</html>
"""

with open(os.path.join(STATIC, "test.html"), "w", encoding="utf-8") as f:
    f.write(TEST_HTML)
print("Created: server/static/test.html")

print("")
print("Done. Restart service.")
