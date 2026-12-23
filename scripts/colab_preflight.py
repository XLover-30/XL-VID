"""Read-only environment check for an interactive Google Colab runtime."""
from __future__ import annotations

import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path


def command_version(command: str) -> str:
    executable = shutil.which(command)
    if executable is None:
        return "MISSING"
    args = [executable, "-version"] if command in {"ffmpeg", "ffprobe"} else [executable, "--query-gpu"]
    try:
        result = subprocess.run(args, capture_output=True, text=True, timeout=8, check=False)
    except (OSError, subprocess.TimeoutExpired):
        return "PRESENT; version probe failed"
    lines = (result.stdout or result.stderr).splitlines()
    return lines[0] if lines else f"exit={result.returncode}"


def main() -> int:
    content = Path("/content")
    print("XL-VID Colab environment preflight")
    print(f"Python: {platform.python_version()} ({sys.executable})")
    print(f"Platform: {platform.platform()}")
    print(f"/content exists: {content.is_dir()}")
    if content.is_dir():
        print(f"/content writable: {os.access(content, os.W_OK)}")
    print(f"FFmpeg: {command_version('ffmpeg')}")
    print(f"FFprobe: {command_version('ffprobe')}")
    print(f"GPU probe: {command_version('nvidia-smi')}")
    print(f"Google Drive mounted: {Path('/content/drive/MyDrive').is_dir()}")
    print("Read-only check: no installs, Drive mounts, or media writes performed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
