"""
A9 + RL 实验
对比：原始传感器 vs A9 编码，作为 RL 的状态表示
"""
import sys, os, random
import numpy as np
sys.path.insert(0, os.path.expanduser("~/a9"))

from a9_core.encoding import A9Encoder
from a9_core.features import extract_features
from classifiers.knn import KNNClassifier
import json

# ============ 1. 环境：20x20 网格世界 ============
class GridWorld:
    def __init__(self, size=20):
        self.size = size
        self.goal = (18, 18)
        self.obstacles = set()
        # 放几个障碍
        for x in range(5, 16):
            self.obstacles.add((x, 10))
        for y in range(3, 9):
            self.obstacles.add((10, y))
        for y in range(12, 17):
            self.obstacles.add((15, y))

    def reset(self):
        while True:
            pos = (random.randint(0, 3), random.randint(0, 3))
            if pos not in self.obstacles:
                self.pos = pos
                return

    def step(self, action):
        """action: 0=上, 1=右, 2=下, 3=左"""
        dx, dy = [(-1,0),(0,1),(1,0),(0,-1)][action]
        nx, ny = self.pos[0]+dx, self.pos[1]+dy
        if nx < 0 or nx >= self.size or ny < 0 or ny >= self.size:
            return -0.1, False  # 撞墙
        if (nx, ny) in self.obstacles:
            return -0.1, False  # 撞障碍
        self.pos = (nx, ny)
        if self.pos == self.goal:
            return 1.0, True
        return -0.01, False

    def get_readings(self):
        """8 个方向的传感器读数（0=远, 1=近）"""
        x, y = self.pos
        # 8 个方向：前右前右右后后左后左左前
        dirs = [(1,0),(1,1),(0,1),(-1,1),(-1,0),(-1,-1),(0,-1),(1,-1)]
        readings = []
        for dx, dy in dirs:
            dist = 0
            for step in range(1, 6):  # 最大探测距离 5
                nx, ny = x+dx*step, y+dy*step
                if nx < 0 or nx >= self.size or ny < 0 or ny >= self.size:
                    break
                if (nx, ny) in self.obstacles:
                    break
                dist = step
            readings.append(1.0 - dist / 5.0)
        return readings


# ============ 2. 状态编码 ============
POSITIONS = [2, 3, 6, 9, 8, 7, 4, 1]

def encode_raw(readings):
    """A 组：原始 8 个读数 → 每维离散成 3 档 → 字符串状态"""
    return tuple(int(r * 3) for r in readings)

def encode_a9(readings, encoder, clf):
    """B 组：8 个读数 → A9 → KNN 标签"""
    rd = dict(zip(POSITIONS, readings))
    code = encoder.encode(rd)
    feat = extract_features(code)
    return clf.predict(feat)


# ============ 3. Q-learning ============
class QAgent:
    def __init__(self, n_actions=4, alpha=0.1, gamma=0.95, epsilon=0.2):
        self.q = {}
        self.n_actions = n_actions
        self.alpha = alpha
        self.gamma = gamma
        self.epsilon = epsilon

    def get_q(self, state):
        if state not in self.q:
            self.q[state] = np.zeros(self.n_actions)
        return self.q[state]

    def act(self, state):
        if random.random() < self.epsilon:
            return random.randint(0, self.n_actions - 1)
        return int(np.argmax(self.get_q(state)))

    def update(self, s, a, r, s_next):
        q_sa = self.get_q(s)[a]
        q_next = np.max(self.get_q(s_next))
        self.get_q(s)[a] = q_sa + self.alpha * (r + self.gamma * q_next - q_sa)


# ============ 4. 训练 A9 分类器 ============
print("加载 A9 编码器...")
with open(os.path.expanduser("~/a9/configs/a9_params.json")) as f:
    config = json.load(f)
encoder = A9Encoder(config)

from sensors.fake import get_scenes
scenes = get_scenes()

print("训练 A9 KNN 分类器...")
X, y = [], []
for name, template in scenes.items():
    for _ in range(30):
        noisy = [max(0.0, min(1.0, v + np.random.normal(0, 0.1))) for v in template]
        rd = dict(zip(POSITIONS, noisy))
        code = encoder.encode(rd)
        X.append(extract_features(code))
        y.append(name)
clf = KNNClassifier(k=3)
clf.train(X, y)
print(f"  A9 训练完成：{len(X)} 样本，{len(scenes)} 场景")


# ============ 5. 训练 RL（两组） ============
def train_rl(encoder_fn, n_episodes=2000, label=""):
    env = GridWorld()
    agent = QAgent()
    success_history = []

    for ep in range(n_episodes):
        env.reset()
        readings = env.get_readings()
        state = encoder_fn(readings)
        total_reward = 0
        done = False
        steps = 0
        while not done and steps < 100:
            a = agent.act(state)
            r, done = env.step(a)
            readings_next = env.get_readings()
            state_next = encoder_fn(readings_next)
            agent.update(state, a, r, state_next)
            state = state_next
            total_reward += r
            steps += 1
        success_history.append(1 if done and total_reward > 0.5 else 0)

        if (ep + 1) % 200 == 0:
            recent = np.mean(success_history[-200:])
            print(f"  {label} ep={ep+1}: 最近200回合成功率={recent*100:.1f}%")

    return success_history


# ============ 6. 两组对比 ============
print()
print("=" * 60)
print("A 组：原始 8 个读数（离散化）")
print("=" * 60)
hist_a = train_rl(encode_raw, n_episodes=2000, label="A")

print()
print("=" * 60)
print("B 组：A9 编码 + KNN 标签")
print("=" * 60)
hist_b = train_rl(lambda r: encode_a9(r, encoder, clf), n_episodes=2000, label="B")

# ============ 7. 结果 ============
print()
print("=" * 60)
print("结果对比")
print("=" * 60)

def first_reach(hist, threshold=0.9, window=100):
    for i in range(window, len(hist)):
        if np.mean(hist[i-window:i]) >= threshold:
            return i
    return None

ra = first_reach(hist_a)
rb = first_reach(hist_b)

print(f"A 组（原始）达到 90% 成功率：{'第 '+str(ra)+' 回合' if ra else '未达到'}")
print(f"B 组（A9）达到 90% 成功率：{'第 '+str(rb)+' 回合' if rb else '未达到'}")

print()
print(f"A 组最终 500 回合成功率：{np.mean(hist_a[-500:])*100:.1f}%")
print(f"B 组最终 500 回合成功率：{np.mean(hist_b[-500:])*100:.1f}%")

if ra and rb:
    speedup = ra / rb
    print()
    print(f"B 组学习速度是 A 组的 {speedup:.2f} 倍")
elif rb and not ra:
    print()
    print("B 组学会了，A 组没学会")
elif ra and not rb:
    print()
    print("A 组学会了，B 组没学会")
else:
    print()
    print("两组都没学会")
