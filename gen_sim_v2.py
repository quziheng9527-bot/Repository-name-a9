import csv
import numpy as np
import os

# 只用 A9 支持的 8 个标签
# 方向：r0=前 r1=右前 r2=右 r3=右后 r4=后 r5=左后 r6=左 r7=左前
scenes = {
    #               前   右前  右   右后  后   左后  左   左前
    "open":       [0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1],
    "front_wall": [0.9, 0.3, 0.1, 0.1, 0.1, 0.1, 0.1, 0.3],
    "left_wall":  [0.1, 0.1, 0.1, 0.1, 0.1, 0.3, 0.9, 0.3],
    "right_wall": [0.1, 0.3, 0.9, 0.3, 0.1, 0.1, 0.1, 0.1],
    "corner":     [0.9, 0.4, 0.1, 0.1, 0.1, 0.1, 0.9, 0.9],  # 左前角
    "corridor":   [0.1, 0.3, 0.9, 0.3, 0.1, 0.3, 0.9, 0.3],  # 左右都有墙
    "dead_end":   [0.9, 0.9, 0.9, 0.4, 0.1, 0.4, 0.9, 0.9],  # 前左前右都堵
    "door":       [0.3, 0.9, 0.9, 0.4, 0.1, 0.4, 0.9, 0.9],  # 前较远，两侧墙近
}

N = 30
noise_level = 0.08

out_dir = os.path.expanduser("~/a9/data")
os.makedirs(out_dir, exist_ok=True)
out_file = os.path.join(out_dir, "a9_sim_v2.csv")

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
