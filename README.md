# ByteDance CV Project (Week 1)

This repository contains the Stage 1 setup for the ByteDance Computer Vision project: face recognition and visual effects.

## Current Progress

- Docker-based development environment is configured and validated.
- Core packages verified: PyTorch (CPU), OpenCV, MMEngine, MMDetection, ONNX Runtime.
- Stage 1 artifact generated: `outputs/week1_gray_demo.png`.
- Baseline notebook and script are available:
  - `demo.ipynb`
  - `hello_world.py`
  - `scripts/check_env.py`

## Quick Start (Windows PowerShell)

```powershell
docker compose -f .\docker-compose.week1.yml build
docker compose -f .\docker-compose.week1.yml run --rm week1 python ./scripts/check_env.py
```

## Project Structure

- `docker/`: Docker image and dependency definitions
- `scripts/`: setup and environment validation scripts
- `reports/`: weekly report drafts and handover docs
- `outputs/`: generated result artifacts

## Notes

- `insightface` is optional in Week 1 and not required to pass environment validation.
- If network is unstable, retry Docker build without TUN mode.
