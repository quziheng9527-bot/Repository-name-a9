import sys, os, csv
import numpy as np
sys.path.insert(0, os.path.expanduser("~/a9"))
from sensors.fake import get_scenes

scenes = get_scenes()
N = 30
noise = 0.1

out = os.path.expanduser("~/a9/data/a9_16scenes.csv")
np.random.seed(42)
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["r0","r1","r2","r3","r4","r5","r6","r7","label"])
    for name, t in scenes.items():
        for _ in range(N):
            noisy = [max(0.0, min(1.0, v + np.random.normal(0, noise))) for v in t]
            w.writerow([round(v, 2) for v in noisy] + [name])

print(f"生成完成：{out}")
print(f"总样本：{len(scenes) * N}（{len(scenes)} 场景 × {N} 组）")
