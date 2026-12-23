# XL-VID on Google Colab — initial runtime foundation

This is a constrained development bootstrap, not a working media editor or renderer.

## Start a Colab notebook

Choose CPU or GPU according to the task. GPU availability is session-dependent. Colab sessions and `/content` storage are ephemeral; resets, disconnects, idle timeouts and quotas can terminate work.

## Clone and install

Run in notebook cells:

```bash
!git clone --branch work/colab-runtime-wp02 https://github.com/XLover-30/XL-VID.git
%cd XL-VID
!python -m pip install -e ".[dev]"
!python scripts/colab_preflight.py
!python -m pytest
```

The preflight is read-only. It reports Python, FFmpeg/FFprobe, `nvidia-smi`, writable `/content`, and whether Drive appears mounted. It does not install packages, mount Drive, or validate codec/hardware-encoder compatibility.

## Storage policy

- Project working data and cache stay under `/content/xl-vid/` and are ephemeral.
- Outputs default to `/content/xl-vid/outputs/`.
- Google Drive is never mounted automatically. Mount it explicitly in a notebook cell and pass the already-mounted directory as `drive_root` to `colab_runtime_paths(...)` only when persistent outputs are wanted.
- Keep high-churn cache and temporary render files on local `/content`, not Drive.
- Copy validated final outputs to Drive explicitly. Source media remains read-only by default.

Example after the user explicitly mounts Drive:

```python
from google.colab import drive
drive.mount("/content/drive")
from pathlib import Path
from xl_vid.runtime import colab_runtime_paths, prepare_runtime_paths
paths = colab_runtime_paths(Path("/content"), drive_root=Path("/content/drive/MyDrive"))
prepare_runtime_paths(paths)
print(paths)
```

## Limitations at this checkpoint

- Only runtime detection and storage path policy are implemented.
- FFmpeg/FFprobe are detected, not integrated into media operations.
- GPU probing is informational, not an encoder compatibility test.
- CPU/RAM/disk budgets, codec/filter probes, SQLite jobs, checkpoints/resume, rendering and UI are not implemented.
- Colab can terminate sessions or kill processes under resource pressure. XL-VID cannot guarantee prevention of OS OOM termination or session loss.
- Never commit secrets or private tokens to notebooks or Git.

## Acceptance checklist

- [ ] Clone/install succeeds in a fresh Colab CPU runtime.
- [ ] Preflight reports the actual runtime and FFmpeg/FFprobe presence.
- [ ] Tests pass in Colab.
- [ ] Drive is used only when explicitly mounted and passed to the path adapter.
- [ ] Runtime reset is understood to erase ephemeral `/content` data.
