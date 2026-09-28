"""
16 通道八芒星实验（独立测试，不修改生产文件）
- 复制 dynamics.py 和 fake.py 到临时模块
- 改了副本，不动原文件
- 直接调用编码器，不经过 FastAPI
"""
import os, sys, shutil, importlib.util
import numpy as np

BASE = os.path.expanduser("~/a9")
TMP = os.path.expanduser("~/a9/_tmp_16ch")
os.makedirs(TMP, exist_ok=True)

# ========== 1. 复制原文件到临时目录 ==========
shutil.copy(f"{BASE}/a9_core/dynamics.py", f"{TMP}/dynamics_16.py")
shutil.copy(f"{BASE}/sensors/fake.py", f"{TMP}/fake_16.py")

# ========== 2. 修改副本：dynamics_16.py ==========
with open(f"{TMP}/dynamics_16.py", "r", encoding="utf-8") as f:
    content = f.read()

# 替换 9 节点为 17 节点
new_dynamics = '''import numpy as np
from numba import njit

N = 17
CENTER_IDX = 16
OUTER_ARR = np.arange(16, dtype=np.int64)
OUTER_PREV = np.array([(k - 1) % 16 for k in range(16)], dtype=np.int64)
OUTER_NEXT = np.array([(k + 1) % 16 for k in range(16)], dtype=np.int64)

POS_TO_IDX = {
    1: 0, 10: 1, 2: 2, 11: 3, 3: 4, 12: 5, 6: 6, 13: 7,
    9: 8, 14: 9, 8: 10, 15: 11, 7: 12, 16: 13, 4: 14, 17: 15,
}

OMEGA = np.zeros(N)

_rng = np.random.default_rng(20260923)
V_D16 = _rng.normal(size=(N, 16))
for k in range(N):
    V_D16[k] /= (np.sqrt(np.mean(V_D16[k]**2)) + 1e-12)
V_D1 = V_D16[:, 0].copy()

@njit(cache=True)
def simulate_a9(thetas, n_steps, omega, outer_arr, prev_arr, next_arr,
                layer_k, layer_phi, dt, center_idx):
    n_layers = thetas.shape[0]
    n_outer = outer_arr.shape[0]
    for step in range(n_steps):
        new_thetas = thetas.copy()
        for li in range(n_layers):
            k = layer_k[li]
            phi = layer_phi[li]
            for oi in range(n_outer):
                i = outer_arr[oi]
                pi = prev_arr[oi]
                ni = next_arr[oi]
                s_prev = np.sin(thetas[li, pi] - thetas[li, i] - phi)
                s_next = np.sin(thetas[li, ni] - thetas[li, i] + phi)
                dtheta = omega[i] + k / 16.0 * (s_prev + s_next)
                new_thetas[li, i] = thetas[li, i] + dt * dtheta
            cos_sum = 0.0
            sin_sum = 0.0
            for oi in range(n_outer):
                i = outer_arr[oi]
                cos_sum += np.cos(thetas[li, i])
                sin_sum += np.sin(thetas[li, i])
            ring_mean = np.arctan2(sin_sum, cos_sum)
            new_thetas[li, center_idx] = (
                thetas[li, center_idx]
                + dt * 0.5 * np.sin(ring_mean - thetas[li, center_idx])
            )
        thetas = new_thetas
    return thetas
'''
with open(f"{TMP}/dynamics_16.py", "w", encoding="utf-8") as f:
    f.write(new_dynamics)

# ========== 3. 修改副本：fake_16.py ==========
new_fake = '''import numpy as np

SENSOR_POSITIONS = [1, 10, 2, 11, 3, 12, 6, 13, 9, 14, 8, 15, 7, 16, 4, 17]

SCENES_8 = {
    "open":       [0.0,  0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],
    "front_wall": [1.0,  0.3, 0.0, 0.0, 0.0, 0.0, 0.0, 0.3],
    "left_wall":  [0.2,  0.0, 0.0, 0.0, 0.2, 0.3, 1.0, 0.5],
    "right_wall": [0.2,  0.5, 1.0, 0.3, 0.2, 0.0, 0.0, 0.0],
    "corner":     [1.0,  0.5, 0.5, 0.0, 0.0, 0.0, 0.5, 1.0],
    "corridor":   [0.0,  0.0, 1.0, 0.0, 0.0, 0.0, 1.0, 0.0],
    "dead_end":   [1.0,  0.8, 0.8, 0.8, 1.0, 0.8, 0.8, 0.8],
    "door":       [0.0,  0.8, 1.0, 0.8, 0.0, 0.8, 1.0, 0.8],
    "corner_fr":  [1.0,  1.0, 0.5, 0.0, 0.0, 0.0, 0.0, 0.5],
    "corner_bl":  [0.0,  0.0, 0.0, 0.5, 1.0, 1.0, 0.5, 0.0],
    "corner_br":  [0.0,  0.5, 1.0, 1.0, 0.5, 0.0, 0.0, 0.0],
    "glass_door": [1.0,  1.0, 1.0, 1.0, 0.0, 1.0, 1.0, 1.0],
}

ORIG_IDX = [0, 2, 4, 6, 8, 10, 12, 14]

def expand_8_to_16(v8):
    v16 = [0.0] * 16
    for i, idx in enumerate(ORIG_IDX):
        v16[idx] = v8[i]
    for i in range(8):
        next_i = (i + 1) % 8
        mid_idx = ORIG_IDX[i] + 1
        if mid_idx >= 16:
            mid_idx = 0
        v16[mid_idx] = (v8[i] + v8[next_i]) / 2.0
    return v16

SCENES = {name: expand_8_to_16(v) for name, v in SCENES_8.items()}

def get_scenes():
    return SCENES
'''
with open(f"{TMP}/fake_16.py", "w", encoding="utf-8") as f:
    f.write(new_fake)

# ========== 4. 动态加载临时模块 ==========
def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

dyn16 = load_module("dynamics_16", f"{TMP}/dynamics_16.py")
fake16 = load_module("fake_16", f"{TMP}/fake_16.py")

# ========== 5. 从原编码器加载配置 ==========
import json
with open(f"{BASE}/configs/a9_params.json", "r", encoding="utf-8") as f:
    config = json.load(f)

# ========== 6. 写一个 16 通道版编码器（内联） ==========
class Encoder16:
    def __init__(self, config, dyn):
        self.n_layers = config["n_layers"]
        self.n_steps = config["n_steps"]
        self.dt = config.get("dt", 0.05)
        self.layer_k = np.array([c["k"] for c in config["layer_configs"]])
        self.layer_phi = np.array([c["phi"] for c in config["layer_configs"]])
        self.dyn = dyn

    def encode(self, sensor_values):
        thetas = np.zeros((self.n_layers, self.dyn.N))
        for pos, val in sensor_values.items():
            if val > 0:
                idx = self.dyn.POS_TO_IDX[pos]
                thetas[:, idx] = self.dyn.V_D1[idx] * np.pi * np.clip(val, 0, 2.0)
        return self.dyn.simulate_a9(
            thetas, self.n_steps, self.dyn.OMEGA,
            self.dyn.OUTER_ARR, self.dyn.OUTER_PREV, self.dyn.OUTER_NEXT,
            self.layer_k, self.layer_phi, self.dt, self.dyn.CENTER_IDX
        )

encoder = Encoder16(config, dyn16)

# ========== 7. 用 KNN 分类器测准确率 ==========
# 复用项目里的 KNN
sys.path.insert(0, BASE)
from a9_core.features import extract_features
from classifiers.knn import KNNClassifier

scenes = fake16.get_scenes()
POSITIONS = fake16.SENSOR_POSITIONS

# 生成训练数据
np.random.seed(42)
X_train, y_train = [], []
for name, template in scenes.items():
    for _ in range(30):
        noisy = [max(0.0, min(1.0, v + np.random.normal(0, 0.1))) for v in template]
        readings = dict(zip(POSITIONS, noisy))
        code = encoder.encode(readings)
        X_train.append(extract_features(code))
        y_train.append(name)

clf = KNNClassifier(k=3)
clf.train(X_train, y_train)
print(f"✓ 训练完成：{len(X_train)} 个样本，{len(scenes)} 个场景")

# 生成测试数据
np.random.seed(999)
X_test, y_test = [], []
for name, template in scenes.items():
    for _ in range(30):
        noisy = [max(0.0, min(1.0, v + np.random.normal(0, 0.1))) for v in template]
        readings = dict(zip(POSITIONS, noisy))
        code = encoder.encode(readings)
        X_test.append(extract_features(code))
        y_test.append(name)

# 测准确率
correct = 0
by_label = {}
for x, y in zip(X_test, y_test):
    pred = clf.predict(x)
    if y not in by_label:
        by_label[y] = {"correct": 0, "total": 0}
    by_label[y]["total"] += 1
    if pred == y:
        correct += 1
        by_label[y]["correct"] += 1

total = len(X_test)
print()
print("=" * 60)
print(f"16 通道八芒星拓扑 · 仿真测试")
print("=" * 60)
print(f"总样本：{total}")
print(f"正确：{correct}")
print(f"准确率：{correct / total * 100:.1f}%")
print("=" * 60)
print()
for name, d in sorted(by_label.items()):
    acc = d["correct"] / d["total"] * 100
    mark = "✓" if acc == 100 else ("○" if acc >= 80 else "✗")
    print(f"  {mark} {name:12s} {d['correct']}/{d['total']}  {acc:.0f}%")
print()
print("=" * 60)
print(f"完整输出见上。生产文件未修改。")
print(f"临时文件：{TMP}/")
print("=" * 60)
