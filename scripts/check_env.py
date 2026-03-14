from __future__ import annotations

import importlib
import platform
import sys
from pathlib import Path


REQUIRED_MODULES = {"torch", "cv2", "numpy", "matplotlib"}
CHECK_TARGETS = [
    ("torch", "torch"),
    ("torchvision", "torchvision"),
    ("opencv-python", "cv2"),
    ("numpy", "numpy"),
    ("matplotlib", "matplotlib"),
    ("onnxruntime", "onnxruntime"),
    ("mmengine", "mmengine"),
    ("mmdet", "mmdet"),
    ("insightface", "insightface"),
]


def get_version(module_name: str) -> tuple[bool, str]:
    try:
        module = importlib.import_module(module_name)
        version = getattr(module, "__version__", "unknown")
        return True, str(version)
    except Exception as exc:  # pragma: no cover - best-effort environment check
        return False, f"{type(exc).__name__}: {exc}"


def print_header() -> None:
    print("=" * 60)
    print("ByteDance CV Week1 Environment Check")
    print("=" * 60)
    print(f"Python   : {sys.version.split()[0]}")
    print(f"Platform : {platform.platform()}")


def run_opencv_smoke_test() -> None:
    import cv2
    import numpy as np

    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)

    image = np.zeros((256, 256, 3), dtype=np.uint8)
    cv2.circle(image, (128, 128), 72, (0, 200, 0), -1)
    cv2.putText(image, "W1", (96, 140), cv2.FONT_HERSHEY_SIMPLEX, 1.3, (255, 255, 255), 3, cv2.LINE_AA)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    out_path = output_dir / "week1_gray_demo.png"
    cv2.imwrite(str(out_path), gray)
    print(f"[OK] OpenCV smoke image written to: {out_path}")


def print_torch_details() -> None:
    try:
        import torch

        print(f"Torch CUDA available: {torch.cuda.is_available()}")
        if torch.cuda.is_available():
            print(f"Torch CUDA version  : {torch.version.cuda}")
            print(f"GPU device          : {torch.cuda.get_device_name(0)}")
    except Exception as exc:
        print(f"[WARN] Torch detail check skipped: {exc}")


def main() -> int:
    print_header()

    missing_required: list[str] = []

    for display_name, module_name in CHECK_TARGETS:
        ok, detail = get_version(module_name)
        if ok:
            print(f"[OK]   {display_name:<14} {detail}")
        else:
            print(f"[MISS] {display_name:<14} {detail}")
            if module_name in REQUIRED_MODULES:
                missing_required.append(display_name)

    print_torch_details()

    if not missing_required:
        run_opencv_smoke_test()
        print("All required packages are available.")
        return 0

    print("Required packages missing:", ", ".join(missing_required))
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
