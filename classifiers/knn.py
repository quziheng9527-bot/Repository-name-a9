import numpy as np
from collections import Counter

class KNNClassifier:
    def __init__(self, k=3):
        self.k = k
        self.X_train = None
        self.y_train = None

    def train(self, X, y):
        self.X_train = np.array(X)
        self.y_train = list(y)

    def predict(self, x):
        dists = np.linalg.norm(self.X_train - x, axis=1)
        k_idx = np.argsort(dists)[:self.k]
        votes = [self.y_train[i] for i in k_idx]
        return Counter(votes).most_common(1)[0][0]

    def predict_proba(self, x):
        dists = np.linalg.norm(self.X_train - x, axis=1)
        k_idx = np.argsort(dists)[:self.k]
        votes = [self.y_train[i] for i in k_idx]
        c = Counter(votes)
        total = sum(c.values())
        return {k: v / total for k, v in c.items()}
