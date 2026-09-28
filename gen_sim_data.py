import csv
import numpy as np
import os

# 8 个方向：前、右前、右、右后、后、左后、左、左前
# 每个场景的"标准读数"（0=很远，1=很近）
scenes = {
    "corner":     [0.9, 0.5, 0.3, 0.1, 0.1, 0.1, 0.7, 0.9],  # 墙角
    "corridor":   [0.1, 0.2, 0.9, 0.3, 0.1, 0.3, 0.9, 0.2],  # 走廊
    "open":       [0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1],  # 开阔
    "front_wall": [0.9, 0.5, 0.2, 0.1, 0.1, 0.1, 0.2, 0.5],  # 前方墙
    "dead_end":   [0.9, 0.6, 0.8, 0.3, 0.1, 0.3, 0.8, 0.6],  # 死胡同
    "door":       [0.4, 0.8, 0.9, 0.7, 0.2, 0.7, 0.9, 0.8],  # 门口
    "narrow":     [0.4, 0.7, 0.9, 0.8, 0.1, 0.8, 0.9, 0.7],  # 窄缝
    "crossroad":  [0.1, 0.1, 0.5, 0.5, 0.1, 0.5, 0.5, 0.1],  # 十字路口
}

N = 30  # 每个场景 30 组
noise_level = 0.08  # 噪声大小

out_dir = os.path.expanduser("~/a9/data")
os.makedirs(out_dir, exist_ok=True)
out_file = os.path.join(out_dir, "a9_sim.csv")

np.random.seed(42)

with open(out_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["r0","r1","r2","r3","r4","r5","r6","r7","label"])
    for name, base in scenes.items():
        for _ in range(N):
            noisy = [max(0.0, min(1.0, v + np.random.normal(0, noise_level))) for v in base]
            writer.writerow([round(v, 2) for v in noisy] + [name])

print("生成完成：", out_file)
print("总样本：", 8 * N)
print("场景：", ", ".join(scenes.keys()))
