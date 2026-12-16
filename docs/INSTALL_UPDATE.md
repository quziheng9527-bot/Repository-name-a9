# A9 获取、安装、本地运行与更新说明

**核对日期：** 2026-12-16  
**适用范围：** 公开仓库 `quziheng9527-bot/Repository-name-a9` 的源码版本。  
**当前分发状态：** 源码仓库；尚无已发布的 GitHub Release 安装包。

## 1. 先确认你要使用哪一种方式

| 方式 | 适合谁 | 当前状态 |
|---|---|---|
| 浏览器体验本地页面 | 想先看演示的人 | 需要先在本机启动服务；本指南不保证任何远程演示服务器在线 |
| API 调用 | 希望把场景识别接入自己程序的人 | 可使用当前仓库的 `/demo`、`/register`、`/predict` |
| 下载源码在本地运行 | 开发者、集成者 | 可从 GitHub 克隆仓库或下载 ZIP |
| 一键安装程序 / 版本化安装包 | 不想配置 Python 环境的普通用户 | 当前尚未提供 |
| 自动更新程序 | 希望应用自行检查并升级的用户 | 当前尚未提供 |

当前公开仓库提供的是八方向输入的空间场景分类原型，不是完整少昊运行时，也不是机器人控制软件。

## 2. 获取源码

### 方式 A：使用 Git 克隆（适合后续更新）

在终端执行：

```bash
git clone https://github.com/quziheng9527-bot/Repository-name-a9.git
cd Repository-name-a9
```

默认分支为 `master`。如果仓库后续发布了正式版本，应优先按该版本 Release 页面给出的 tag 或下载包操作，不要把未发布的开发分支当成稳定版本。

### 方式 B：从 GitHub 下载 ZIP

1. 打开 [A9 公共仓库](https://github.com/quziheng9527-bot/Repository-name-a9)。
2. 点击文件列表上方的 **Code**。
3. 选择 **Download ZIP**。
4. 解压到一个新的目录，再从该目录运行。

ZIP 是所选分支/版本的源码快照，不是安装程序。不要把新 ZIP 直接覆盖到旧目录；更新时先保留旧目录和本地配置/数据。

### 当前没有正式 Release 安装包

截至 2026-12-16，仓库 Releases 页面没有已发布 Release。因此当前没有经版本化发布的 Windows 安装程序、独立可执行文件、Python wheel、容器镜像或一键更新器。

GitHub 的源码 ZIP 可以用于开发和本地试用，但不能等同经过兼容性验收的正式安装包。正式 Release 尚未发布前，请将当前源码运行方式视为开发/试用路径。

## 3. 本地安装与启动

建议在独立 Python 虚拟环境中运行，避免污染系统 Python。

### Windows PowerShell

从仓库根目录执行：

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install fastapi "uvicorn[standard]" pydantic numpy numba requests cryptography python-multipart
.\.venv\Scripts\python.exe -m uvicorn server.app:app --host 127.0.0.1 --port 8000
```

### macOS / Linux

从仓库根目录执行：

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install fastapi "uvicorn[standard]" pydantic numpy numba requests cryptography python-multipart
python -m uvicorn server.app:app --host 127.0.0.1 --port 8000
```

启动后，在本机浏览器打开：

```text
http://127.0.0.1:8000/
```

本地健康检查：

```text
http://127.0.0.1:8000/health
```

当前仓库尚未提供完整锁定的依赖版本文件；上述命令按源码导入整理，文档核对不等同 CI 或多平台安装验收。不同 Python/操作系统环境可能需要单独验证。

## 4. 本地 API 调用

本地运行时，将 API 基址设为：

```python
BASE_URL = "http://127.0.0.1:8000"
```

当前主要入口：

- `POST /demo`：8 个 0.0–1.0 数值组成的数组，不需要 API Key。
- `POST /register`：注册设备并获取 API Key。
- `POST /predict`：使用 `X-API-Key` 发送位置编号字典。
- `POST /test`：上传标注 CSV，检查分类数据集表现。
- `GET /health`：检查本地服务状态。

字段、8 方向顺序、标签、请求示例、配额和错误处理见 [快速开始与 API 使用说明](QUICKSTART.md)。

注意：当前 API 返回场景标签和分类置信度，不会控制电机、执行导航或操纵真实机器人。请勿把分类输出直接作为安全关键动作命令。

## 5. 从 Git 更新源码

仅适用于通过 `git clone` 获取的源码目录。

更新前：

1. 停止正在运行的本地服务。
2. 检查本地改动：`git status --short`。
3. 记录当前版本：`git rev-parse HEAD`。
4. 将你自行修改的配置、`server/data` 和其他本地数据备份到仓库目录之外。
5. 确认当前分支是你准备更新的分支。

在本地改动已提交/妥善备份且工作区干净后，才执行：

```bash
git pull --ff-only origin master
```

如果 Git 提示存在冲突或无法 fast-forward，不要强制覆盖；先保留当前目录和数据，再检查分支差异。

更新依赖后，按第 3 节重新启动服务，并至少检查：

- `/health` 能正常响应；
- `/demo` 能用示例输入返回标签；
- 你自己的 CSV 或集成程序在新版本下仍通过验证。

不要把本地试用目录的更新直接当作生产部署。

## 6. 使用 ZIP 的用户如何更新

如果最初是下载 ZIP，而不是 Git 克隆：

1. 记录旧目录和当前使用版本/下载日期。
2. 将本地配置、数据与自定义修改备份到安全位置。
3. 从目标版本重新下载 ZIP。
4. 解压到一个新的目录，不覆盖旧目录。
5. 对照 CHANGELOG 检查行为变化、配置和依赖要求。
6. 在新目录中安装依赖并完成健康检查、示例 API 和自己的数据测试。
7. 验证无误后，再由你决定切换使用；旧目录保留作为回滚副本。

当前没有官方自动迁移工具。不要假定不同版本的数据格式、配置和依赖完全兼容。

## 7. 回滚

- Git 用户：记录更新前的 commit SHA；确认工作区干净且本地数据已备份后，可切回该 SHA 进行检查，例如 `git switch --detach <previous-commit-sha>`。
- ZIP 用户：保留旧目录，发生问题时停止新版本服务，回到原目录启动。

回滚代码版本不会自动回滚你在运行期间产生的数据或配置变化，因此数据和配置需要单独备份。

## 8. 正式版本发布后应提供什么

未来每个正式公开版本至少应附带：

- 明确的版本号、发布日期和对应 Git commit/tag；
- 适用操作系统、Python 版本和安装要求；
- 源码包及经验证的分发包（具体格式按支持平台确定）；
- SHA-256 校验值；
- API 变更、兼容性、配置/数据迁移说明；
- 升级步骤、回滚步骤和已知问题；
- 对应版本的 Quickstart、Capability Status 和 Changelog。

在这些内容准备齐全并完成发布验收之前，不应将源码 ZIP 描述为正式安装包，也不应声称支持一键更新。
