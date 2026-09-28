from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, Field
from typing import Dict, List, Optional
import secrets
import time
import sys
import os

# ============================================================
# A9 API v1
# ============================================================

BASE = os.path.expanduser("~/a9")

if BASE not in sys.path:
    sys.path.insert(0, BASE)

import a9_core as a9


app = FastAPI(
    title="A9 Spatial Dynamics Engine",
    description="A9 空间动力引擎 Compute API",
    version="0.1.0",
)


# ============================================================
# 简单 API Key 存储
# 第一版先放内存，跑通后再换 SQLite
# ============================================================

API_KEYS = {}

DEMO_KEY = "a9_demo_" + secrets.token_hex(16)
API_KEYS[DEMO_KEY] = {
    "name": "demo",
    "quota": 10000,
    "used": 0,
}


# ============================================================
# 数据结构
# ============================================================

class ComputeParams(BaseModel):
    alpha: float = Field(0.5003)
    beta: float = Field(0.001)
    gamma: float = Field(0.001)
    steps: int = Field(1000, ge=1, le=100000)
    sample_every: int = Field(100, ge=1)


class ComputeRequest(BaseModel):
    state: Optional[Dict[str, float]] = None
    seed: int = 20260927
    params: ComputeParams = ComputeParams()


class ComputeResponse(BaseModel):
    request_id: str
    steps: int
    final_state: List[float]
    S: float
    M: float
    samples: List[List[float]]
    usage: int
    quota: int


class KeyRequest(BaseModel):
    name: str = "anonymous"


# ============================================================
# API Key
# ============================================================

@app.post("/v1/keys")
def create_key(req: KeyRequest):

    key = "a9_live_" + secrets.token_hex(24)

    API_KEYS[key] = {
        "name": req.name,
        "quota": 10000,
        "used": 0,
    }

    return {
        "api_key": key,
        "name": req.name,
        "quota": 10000,
    }


def check_key(api_key: Optional[str]):

    if not api_key:
        raise HTTPException(
            status_code=401,
            detail="Missing X-API-Key"
        )

    if api_key not in API_KEYS:
        raise HTTPException(
            status_code=401,
            detail="Invalid API key"
        )

    info = API_KEYS[api_key]

    if info["used"] >= info["quota"]:
        raise HTTPException(
            status_code=429,
            detail="API quota exceeded"
        )

    return info


# ============================================================
# A9 状态
# ============================================================

def build_initial_state(req: ComputeRequest):

    if req.state is None:
        return a9.make_initial_state(req.seed)

    x = [0.0] * 9

    for k, v in req.state.items():

        i = int(k)

        if i < 1 or i > 9:
            raise HTTPException(
                status_code=400,
                detail=f"Invalid position: {i}"
            )

        x[i - 1] = float(v)

    return x


# ============================================================
# Compute
# ============================================================

@app.post("/v1/compute", response_model=ComputeResponse)
def compute(
    req: ComputeRequest,
    x_api_key: Optional[str] = Header(default=None)
):

    info = check_key(x_api_key)

    x = build_initial_state(req)

    p = req.params

    alpha = p.alpha
    beta = p.beta
    gamma = p.gamma

    steps = p.steps
    sample_every = p.sample_every

    samples = []

    # 初始状态
    samples.append(list(x))

    # ========================================================
    # A9 动力学
    # ========================================================

    for step_index in range(steps):

        x = a9.step(
            x,
            alpha=alpha,
            beta=beta,
            gamma=gamma
        )

        if (
            (step_index + 1) % sample_every == 0
            and len(samples) < 1000
        ):
            samples.append(list(x))

    S = float(a9.compute_S(x))
    M = float(a9.compute_maxabs(x))

    # ========================================================
    # 计算量
    # ========================================================

    info["used"] += 1

    request_id = "a9_" + secrets.token_hex(12)

    return {
        "request_id": request_id,
        "steps": steps,
        "final_state": [float(v) for v in x],
        "S": S,
        "M": M,
        "samples": samples,
        "usage": info["used"],
        "quota": info["quota"],
    }


# ============================================================
# Health
# ============================================================

@app.get("/health")
def health():

    return {
        "status": "ok",
        "engine": "A9",
        "version": "0.1.0",
        "timestamp": time.time(),
    }


# ============================================================
# 根目录
# ============================================================

@app.get("/")
def root():

    return {
        "name": "A9 Spatial Dynamics Engine",
        "version": "0.1.0",
        "message": "A9 Compute API",
        "docs": "/docs",
        "health": "/health",
    }
