import os
import shutil
import sys

FAKE = os.path.expanduser("~/a9/sensors/fake.py")
BACKUP = os.path.expanduser("~/a9/sensors/fake_backup_8scenes.py")

# 1. 备份原文件
if not os.path.exists(BACKUP):
    shutil.copy(FAKE, BACKUP)
    print(f"✓ 备份原文件到 {BACKUP}")
else:
    print(f"○ 备份已存在，跳过")

# 2. 写新的 16 场景
NEW_FAKE = '''import numpy as np

SENSOR_POSITIONS = [2, 3, 6, 9, 8, 7, 4, 1]

SCENES = {
    # ===== 原有 8 个 =====
    "open":       [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],
    "front_wall": [1.0, 0.3, 0.0, 0.0, 0.0, 0.0, 0.0, 0.3],
    "left_wall":  [0.2, 0.0, 0.0, 0.0, 0.2, 0.3, 1.0, 0.5],
    "right_wall": [0.2, 0.5, 1.0, 0.3, 0.2, 0.0, 0.0, 0.0],
    "corner":     [1.0, 0.5, 0.5, 0.0, 0.0, 0.0, 0.5, 1.0],
    "corridor":   [0.3, 0.0, 0.5, 0.0, 0.3, 0.0, 0.5, 0.0],
    "dead_end":   [1.0, 0.8, 0.8, 0.8, 1.0, 0.8, 0.8, 0.8],
    "door":       [0.0, 0.8, 1.0, 0.8, 0.0, 0.8, 1.0, 0.8],
    # ===== 新增 8 个 =====
    "corner_fr":  [1.0, 1.0, 0.5, 0.0, 0.0, 0.0, 0.0, 0.5],
    "corner_bl":  [0.0, 0.0, 0.0, 0.5, 1.0, 1.0, 0.5, 0.0],
    "corner_br":  [0.0, 0.5, 1.0, 1.0, 0.5, 0.0, 0.0, 0.0],
    "crossroad":  [0.5, 0.1, 0.5, 0.1, 0.5, 0.1, 0.5, 0.1],
    "t_junction": [1.0, 0.2, 0.2, 0.2, 0.2, 0.2, 0.2, 0.2],
    "narrow":     [0.5, 0.9, 1.0, 0.9, 0.5, 0.9, 1.0, 0.9],
    "glass_door": [0.0, 0.9, 1.0, 0.9, 0.0, 0.9, 1.0, 0.9],
    "dynamic":    [1.0, 0.1, 0.0, 0.0, 0.0, 0.0, 0.0, 0.1],
}

def get_scenes():
    return SCENES
'''

with open(FAKE, "w", encoding="utf-8") as f:
    f.write(NEW_FAKE)
print(f"✓ 写入新文件（16 场景）")

# 3. 检查场景数量
sys.path.insert(0, os.path.expanduser("~/a9"))
import importlib
if "sensors.fake" in sys.modules:
    importlib.reload(sys.modules["sensors.fake"])
from sensors.fake import get_scenes
scenes = get_scenes()
print(f"✓ 新场景数量：{len(scenes)}")
for name, t in scenes.items():
    print(f"  {name:15s} {t}")
