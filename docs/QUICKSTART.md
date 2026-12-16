# A9 快速开始与 API 使用说明

**适用范围：** 当前仓库中的 `server/app.py` 场景识别服务。  
**文档核对日期：** 2026-12-16。  
**提醒：** 本文示例中的 `BASE_URL` 需要替换成你自己的部署地址；不要依赖旧网页里曾出现的固定 IP。文档核对不代表线上服务当前可用。源码获取、首次本地安装、从 Git/ZIP 更新与回滚见[本地安装与更新指南](INSTALL_UPDATE.md)。

## 1. 输入格式

服务接收 8 个方向的距离/接近度读数。统一使用 0.0 到 1.0：

- `0.0`：较远/较空；
- `1.0`：较近/接近障碍物。

数组顺序必须严格遵循服务端映射：

| 数组索引 | 位置编号 | 方向 |
|---:|---:|---|
| 0 | 2 | 前 |
| 1 | 3 | 右前 |
| 2 | 6 | 右 |
| 3 | 9 | 右后 |
| 4 | 8 | 后 |
| 5 | 7 | 左后 |
| 6 | 4 | 左 |
| 7 | 1 | 左前 |

顺序来自 `server/app.py` 的 `/demo` 映射、`sensors/fake.py` 的 `SENSOR_POSITIONS` 和主页在线输入框。请按机器人实际传感器安装方向映射；不要直接照搬不同项目自己的传感器排列。

如果传感器输出厘米距离，需按你的传感器量程自行归一化。示例：假设有效范围为 2–200 cm，可使用：

```python
def normalize_distance(distance_cm, near_cm=2.0, far_cm=200.0):
    value = 1.0 - (distance_cm - near_cm) / (far_cm - near_cm)
    return max(0.0, min(1.0, value))
```

这只是量程转换示例；请根据真实传感器的最小/最大有效距离、异常值和标定结果调整。

## 2. 最快体验：不需要 API Key 的 /demo

本地服务默认启动后，地址示例为 `http://127.0.0.1:8000`。远程部署请替换为自己的 HTTPS 地址。

```python
import requests

BASE_URL = "http://127.0.0.1:8000"

readings = [0.9, 0.5, 0.4, 0.0, 0.1, 0.0, 0.6, 0.9]

response = requests.post(
    f"{BASE_URL}/demo",
    json={"readings": readings},
    timeout=10,
)
response.raise_for_status()
result = response.json()

print(result)
# {"label": "...", "confidence": 0.0}
```

`/demo` 要求恰好 8 个数值，每个值必须在 0.0–1.0 之间。响应包含：

- `label`：预测的场景标签；
- `confidence`：KNN 邻居投票比例（不是校准后的成功概率）。

## 3. 正式接口：注册设备并调用 /predict

### 第一步：取得 API Key

```bash
curl -X POST "$BASE_URL/register" \
  -H "Content-Type: application/json" \
  -d '{"device_id":"robot-lab-01","hardware_id":"your-device-hardware-id"}'
```

成功响应包含 `api_key`。将 Key 保存在服务器端密钥管理工具或环境变量中，不要提交到 Git、前端代码、日志或公开 Issue。示例中的设备标识应使用你自己的非敏感标识。

当前源码将注册 Key 的默认计划设为 `free`，配额为每日 1,000 次；实际可用配额以部署版本和服务端配置为准。

### 第二步：调用预测接口

`/predict` 接受位置编号为键的对象，而不是数组：

```bash
curl -X POST "$BASE_URL/predict" \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $A9_API_KEY" \
  -d '{
    "readings": {
      "2": 0.9,
      "3": 0.5,
      "6": 0.4,
      "9": 0.0,
      "8": 0.1,
      "7": 0.0,
      "4": 0.6,
      "1": 0.9
    }
  }'
```

成功响应的主要字段：

```json
{
  "label": "corner",
  "confidence": 1.0,
  "usage_today": 1,
  "quota": 1000
}
```

以上 JSON 仅展示响应字段形状；实际标签和置信度取决于输入及当前部署中的分类器。

## 4. 场景标签

当前源码中的场景集合共 12 类：

| 标签 | 含义 |
|---|---|
| `open` | 开阔 |
| `front_wall` | 前方有墙 |
| `left_wall` | 左侧有墙 |
| `right_wall` | 右侧有墙 |
| `corner` | 左前角 |
| `corner_fr` | 右前角 |
| `corner_bl` | 左后角 |
| `corner_br` | 右后角 |
| `corridor` | 走廊 |
| `dead_end` | 死胡同 |
| `door` | 门口 |
| `glass_door` | 玻璃门/前方近距离场景 |

返回标签仅提供场景分类，不是导航规划或动作命令。你需要在自己的控制系统中定义动作映射，并先在仿真和受控测试环境验证，不要将未经验证的分类输出直接用于安全关键动作。

## 5. 用自己的标注数据评估：/test

当前服务提供 `POST /test` 文件上传接口。CSV 第一行应包含：

```csv
r0,r1,r2,r3,r4,r5,r6,r7,label
0.9,0.5,0.4,0.0,0.1,0.0,0.6,0.9,corner
0.1,0.1,0.9,0.1,0.1,0.1,0.9,0.1,corridor
```

`r0` 至 `r7` 的顺序就是上一节的方向顺序；`label` 是样本真值标签。接口会返回总样本数、正确数、总体准确率、分标签统计和部分错误样例。

CSV 评估结果只反映上传数据集上的表现。请保留独立测试集，避免用训练模板或同源样本评估泛化能力。上传前请清理个人信息、家庭/工厂敏感地图和不必要的设备标识。

网页入口为 `/test`。

## 6. 常用接口

| 方法 | 路径 | 说明 |
|---|---|---|
| GET | `/health` | 返回服务健康状态 |
| POST | `/demo` | 无 Key 的 8 数值快速演示 |
| POST | `/register` | 注册设备并获取 Key |
| POST | `/predict` | 使用 Key 进行场景分类 |
| POST | `/test` | 上传 CSV 评估数据集 |
| GET | `/` | 主页 |
| GET | `/docs` | 跳转主页快速接入部分 |

当前 `/docs` 是自定义跳转，不是 FastAPI Swagger/OpenAPI 文档页。

## 7. 错误排查

| HTTP 状态 | 常见原因 |
|---:|---|
| 400 | `/demo` 输入不是 8 个数、值不是数字或超出 0.0–1.0 |
| 401 | `/predict` 缺少或使用了无效 API Key |
| 403 | Key 被禁用，或设备未注册/不可用 |
| 429 | 当日配额已用完 |
| 5xx | 服务端异常；检查启动日志、依赖和配置文件 |

`/predict` 当前源码的输入校验不如 `/demo` 完整。调用方仍应自行保证 8 个合法位置键和值域正确。若发现服务端对格式有不同要求，请以目标部署版本源码为准并提交问题。

## 8. 本地启动（源码运行）

先按[本地安装与更新指南](INSTALL_UPDATE.md)克隆仓库或下载 ZIP，并从解压/克隆后的仓库根目录执行：

```bash
python -m pip install fastapi "uvicorn[standard]" pydantic numpy numba requests cryptography python-multipart
python -m uvicorn server.app:app --host 127.0.0.1 --port 8000
```

必须从仓库根目录启动，因为当前代码使用相对路径读取 `configs/a9_params.json`、`server/data` 和静态页面。

当前仓库未提供完整的依赖版本锁定文件；以上安装清单按源码直接导入整理，尚不等同于经过 CI 验证的锁定环境。若启动失败，请记录 Python/依赖版本和完整报错，不要在生产环境直接试改服务。

## 9. 关于其他 A9 / 少昊能力

本页仅说明这个公开仓库当前提供的场景识别原型。仓库中另有独立的 `api_v1/main.py` 计算 API 草稿，但它不是默认 `server.app:app` 服务的路由，本指南不把它列为已验证的可用接口。

少昊内部对话、经验消费、OIC 协作、全球节点网络等研究能力，只有在形成独立可发布版本、接口、权限边界和可复现用户验收后，才会加入公开能力清单。内部研究、隔离测试和路线图不等于当前公开服务已经开放。
