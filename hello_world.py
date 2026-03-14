from __future__ import annotations

from datetime import datetime
import platform

import torch


def main() -> None:
    print("Hello ByteDance CV Week1 from Docker!")
    print(f"Time: {datetime.now().isoformat(timespec='seconds')}")
    print(f"Platform: {platform.platform()}")
    print(f"PyTorch: {torch.__version__}")


if __name__ == "__main__":
    main()
