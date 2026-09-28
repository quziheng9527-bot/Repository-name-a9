import sys
import os
import csv
import numpy as np

# 加上项目路径
sys.path.insert(0, os.path.expanduser("~/a9"))

from sensors.fake import get_scenes

scenes = get_scenes()

print("A9 内部的场景定义：")
print("=" * 60)
for name, template in scenes.items():
    print(f"{name:15s}  {[round(v,2) for v in template]}")
print("=" * 60)

N = 30
noise_level = 0.1

out_dir = os.path.expanduser("~/a9/data")
os.makedirs(out_dir, exist_ok=True)
out_file = os.path.join(out_dir, "a9_sim_v3.csv")

np.random.seed(42)

positions = [2, 3, 6, 9, 8, 7, 4, 1]  # 前 右前 右 右后 后 左后 左 左前

with open(out_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["r0","r1","r2","r3","r4","r5","r6","r7","label"])
    for name, template in scenes.items():
        for _ in range(N):
            noisy = [max(0.0, min(1.0, v + np.random.normal(0, noise_level))) for v in template]
            writer.writerow([round(v, 2) for v in noisy] + [name])

print()
print("生成完成：", out_file)
print("总样本：", len(scenes) * N)
print("场景：", ", ".join(scenes.keys()))
