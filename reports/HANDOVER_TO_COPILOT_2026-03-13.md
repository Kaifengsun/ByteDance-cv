# 交接文档（给 Copilot）

更新时间：2026-03-13
当前阶段：字节跳动计算机视觉训练营——阶段一（基础准备与环境搭建）任务1.1
工作目录：`D:\Projects\ByteDance-cv`

## 1. Antigravity 已完成的工作

1. **阅读并分析了项目需求和历史环境文档**：梳理出了基于 Docker 的开发路线是最稳定、最合适第一阶段的选择（避免了在 Windows 本地直接编译 `insightface` 等底层 C++ 库时缺少环境的深坑）。
2. **初始化了第一阶段的 Task Checklist**：保存在了 `task.md` 文件中，详细规划了接下来要交付的所有内容（环境验证、HelloWorld 脚本、Git Repo 构建等）。
3. **修复了 Dockerfile 的缺失依赖**：在首次测试 `docker-compose.week1.yml` 构建时发现缺失了 OpenCV 图像处理库必备的底层共享对象（报错 `ImportError: libGL.so.1`），于是向 `docker/Dockerfile` 的 `apt-get install` 列表追加了 `libgl1`。
4. **定位了当前的阻塞点（网络问题）**：在尝试构建 `bytedance-cv-week1:latest` 镜像时，频频报错退出。Antigravity 进行了深入排查，结论在第2节。
5. **起草了第一周的周报模板**：提前在 `reports/week1_report_draft.md` 中为用户生成了向字节导师汇报的周报初稿，只需填入跑通后的最终截图即可。

---

## 2. 当前遇到的阻塞点（需 Copilot 协助解决）

### 阻塞现象：
在执行 `docker compose --progress plain -f .\docker-compose.week1.yml build` 安装 Docker 镜像内的基础 `apt` 依赖时：
- **不使用代理直连构建：** 从 Debian 官方源下载 gcc/g++ 等 C++ 编译工具链时，非常缓慢，且频繁出现网络中断，报错：`502 Bad Gateway` 或者 `loading HTTP response body: unexpected EOF`，导致镜像层构建失败。
- **使用代理环境变量构建：**（`$env:HTTP_PROXY="http://host.docker.internal:10792"`），这反而导致 Docker 内部 DNS 解析完全失效（直接报错 `E: Unable to locate package`），根本无法连接下载服务器。

### 根本原因（TUN 模式冲突）：
用户当前正在使用 **Clash Verge 服务**，并且开启了 **TUN（虚拟网卡）模式**（同时需要开启才能与大模型对话交互）。
- **技术冲突说明**：在 Windows 系统上，Docker (通常基于 WSL2) 内部极其容易和宿主机的 TUN 模式发生路由冲突。此时，TUN 会意外拦截或劫持 WSL2 发往外部的流量，导致容器内部既无法直连外网，也无法通过 `host.docker.internal` 正确连接到宿主机的代理端口。

---

## 3. 下一步：需要 Copilot 执行的任务（按顺序）

你需要无缝对接并指导用户解决这个本地环境独有的网络阻塞，并跑通剩下的任务。

### 任务 3.1：解决 Docker 网络，成功构建镜像
由于 Antigravity 作为云端 Agent，如果不借助用户的 TUN 模式代理就无法保持对话连接，因此我们无法要求用户“关闭 TUN 模式”，这个僵局必须由你（本地 Copilot）来打破。
**请指导用户通过以下任何一种方式解决：**
1. **方案 A（最简单）：** 建议用户暂时关闭本地的 TUN 模式，仅开启“系统代理(System Proxy)”和“允许局域网连接”，然后在本地终端中手动执行下面的构建命令。构建成功后，再让用户把 TUN 开启回来继续和你对话。
   ```powershell
   $env:HTTP_PROXY="http://host.docker.internal:10792"
   $env:HTTPS_PROXY="http://host.docker.internal:10792"
   docker compose --progress plain -f .\docker-compose.week1.yml build
   ```
2. **方案 B（配置 WSL2/Docker 网络）：** 指导用户在 Docker Desktop 设置中指定 DNS（如 `8.8.8.8`），或者在 Clash 中将 WSL2 网段加入 TUN 模式的排除列表（Bypass/Direct）。

### 任务 3.2：运行环境验证脚本（完成 Task 1.1）
镜像构建成功后，运行检查脚本：
```powershell
docker compose -f .\docker-compose.week1.yml run --rm week1 python ./scripts/check_env.py
```
**期望结果**：终端输出所有核心包（PyTorch/OpenCV 等版本）均OK，并在项目目录下成功生成一张 `outputs/week1_gray_demo.png` 图片。

### 任务 3.3：交付第一阶段周边产物（完成 Task 1.2 - 1.4）
1. **Hello World & Notebook**：指导用户在项目根目录下创建一个 `hello_world.py` 或 Jupyter Notebook（`demo.ipynb`）。
2. **Git 版本控制**：如果当前尚未有 Git 仓库，执行 `git init`，并把现有的测试代码和配置文件进行第一次 Commit。

### 任务 3.4：完善并汇报周报
产物全部跑通后，读取我预先生成的 `reports/week1_report_draft.md` 草稿。将本次构建过程中实际解决问题的过程（比如排查了 TUN 模式冲突、填补了 Dockerfile 依赖等）作为心得写进去，并确认代码都已准备好，让用户可以随时发给导师。
