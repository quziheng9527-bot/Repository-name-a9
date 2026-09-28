import numpy as np
from .dynamics import OUTER_ARR

def extract_features(code):
    n_layers = code.shape[0]
    feats = []
    for li in range(n_layers):
        for i in OUTER_ARR:
            feats.append(np.cos(code[li, i]))
            feats.append(np.sin(code[li, i]))
        ring_theta = np.array([code[li, i] for i in OUTER_ARR])
        feats.append(abs(np.mean(np.exp(1j * ring_theta))))
    return np.array(feats)
