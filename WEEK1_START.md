# ByteDance CV Week 1 Start (Windows)

## 0. Current baseline
- You already completed RetinaFace paper reading.
- Next step is to finish environment setup and run one basic OpenCV validation.

## 1. Recommended: Docker workflow (PowerShell)
Build image:
```powershell
docker compose -f .\docker-compose.week1.yml build
```

If your network is unstable, enable local proxy first (example port `10792`):
```powershell
$env:HTTP_PROXY="http://host.docker.internal:10792"
$env:HTTPS_PROXY="http://host.docker.internal:10792"
docker compose -f .\docker-compose.week1.yml build
```

Note: inside Docker build, `127.0.0.1` points to the container itself. Use `host.docker.internal` for host proxy.

Run environment check and generate artifact:
```powershell
docker compose -f .\docker-compose.week1.yml run --rm week1 python .\scripts\check_env.py
```

Use Linux-style path in container commands if needed:
```powershell
docker compose -f .\docker-compose.week1.yml run --rm week1 python ./scripts/check_env.py
```

Expected results:
- package versions printed in terminal
- `outputs/week1_gray_demo.png` generated in local workspace

Optional (install extra OpenMMLab tooling after container starts):
```powershell
docker compose -f .\docker-compose.week1.yml run --rm week1 pip install openmim
```

Optional: enter container shell for experiments:
```powershell
docker compose -f .\docker-compose.week1.yml run --rm week1 bash
```

## 2. Backup: Conda workflow (CPU baseline)
```powershell
conda env create -f environment.week1.yml
conda activate bytedance-cv-week1
```

## 3. Install OpenMMLab components (Conda route)
```powershell
.\scripts\install_openmmlab.ps1
```

Note:
- InsightFace is optional and skipped by default on Windows to avoid C++ build tool issues.
- If you want to try it later, run: `./scripts/install_openmmlab.ps1 -InstallInsightFace`

## 4. Verify environment and generate a demo artifact (Conda route)
```powershell
python .\scripts\check_env.py
```

Expected results:
- package versions printed in terminal
- `outputs/week1_gray_demo.png` generated

## 5. Optional: if you need GPU PyTorch
If your NVIDIA driver is ready, replace CPU PyTorch with CUDA build (example for CUDA 12.1):
```powershell
conda create -n bytedance-cv-week1 python=3.10 pip -y
conda activate bytedance-cv-week1
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
pip install numpy pandas scipy matplotlib jupyterlab opencv-python onnx onnxruntime openmim insightface albumentations ipykernel
.\scripts\install_openmmlab.ps1
```

## 6. Week 1 completion checklist
- [ ] Environment created successfully
- [ ] OpenCV demo image generated
- [ ] MMDetection imports pass in `scripts/check_env.py`
- [ ] Commit setup files to your GitHub repo
