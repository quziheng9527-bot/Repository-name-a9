import numpy as np
from .dynamics import (simulate_a9, POS_TO_IDX, OUTER_ARR,
                        OUTER_PREV, OUTER_NEXT, CENTER_IDX,
                        OMEGA, V_D1, N)

class A9Encoder:
    def __init__(self, config):
        self.n_layers = config["n_layers"]
        self.n_steps = config["n_steps"]
        self.dt = config.get("dt", 0.05)
        self.layer_k = np.array([c["k"] for c in config["layer_configs"]])
        self.layer_phi = np.array([c["phi"] for c in config["layer_configs"]])

    def encode(self, sensor_values):
        thetas = np.zeros((self.n_layers, N))
        for pos, val in sensor_values.items():
            if val > 0:
                idx = POS_TO_IDX[pos]
                thetas[:, idx] = V_D1[idx] * np.pi * np.clip(val, 0, 2.0)
        return simulate_a9(thetas, self.n_steps, OMEGA,
                           OUTER_ARR, OUTER_PREV, OUTER_NEXT,
                           self.layer_k, self.layer_phi,
                           self.dt, CENTER_IDX)
