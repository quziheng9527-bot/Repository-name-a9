import numpy as np
from numba import njit

N = 9
CENTER = 5
OUTER = [1, 2, 3, 6, 9, 8, 7, 4]
POS_TO_IDX = {p: i for i, p in enumerate(range(1, 10))}
OUTER_ARR = np.array([POS_TO_IDX[p] for p in OUTER], dtype=np.int64)
OUTER_PREV = np.array([POS_TO_IDX[OUTER[(k-1)%8]] for k in range(8)], dtype=np.int64)
OUTER_NEXT = np.array([POS_TO_IDX[OUTER[(k+1)%8]] for k in range(8)], dtype=np.int64)
CENTER_IDX = POS_TO_IDX[CENTER]
LUOSHU_NUM = {1:1, 2:2, 3:3, 4:4, 5:5, 6:6, 7:7, 8:8, 9:9}
OMEGA = np.zeros(N)
for n in range(1, 10):
    OMEGA[POS_TO_IDX[n]] = (LUOSHU_NUM[n] - 5) * 0.1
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
                dtheta = omega[i] + k / 8.0 * (s_prev + s_next)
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
