# XL-VID

XL-VID is a cross-platform video production suite with two workspaces: **XL EDIT** (non-destructive multi-track editing) and **XL CLIP** (folder-based batch processing).

## Engineering status

The core/domain layer is platform-neutral. Runtime-specific filesystem, process, hardware and lifecycle behavior belongs in adapters, so the same project model and services can later target Google Colab, Linux and Windows. See the [work-package plan](planning/SEQUENTIAL_ENGINEERING_WORK_PACKAGES.md), [system architecture](planning/SYSTEM_ARCHITECTURE.md), and [technical decisions](planning/DECISIONS.md).

**Current implementation checkpoint:** WP-0101 foundation plus the initial Colab runtime adapter. This is not yet a working NLE, renderer, or batch transcoder.

## Google Colab first

See [Colab Quickstart](docs/COLAB_QUICKSTART.md). The current bootstrap detects Colab conservatively, keeps working data/cache in ephemeral `/content`, and uses Google Drive for outputs only when the user explicitly mounts and supplies a Drive path.

## Development

Requirements: Python 3.11 or newer.

```bash
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# Linux/macOS: source .venv/bin/activate
python -m pip install -e ".[dev]"
python -m pytest
```

The foundation is standard-library-first. FFmpeg/FFprobe media operations, persistent SQLite jobs, media scanning, rendering and the web application remain separate work packages.

## Safety and support

- Source media is read-only by default; operations must write to distinct output paths.
- Capability probes distinguish unavailable and unknown measurements.
- Runtime support is operation-specific; Colab sessions/storage are ephemeral, and Android/Termux has additional constraints.
- Resource supervision is best-effort. The application cannot guarantee prevention of OS-level OOM termination, session loss or sudden power failure.
- AI is optional and user-invoked; no AI model is required for core workflows.

See [Platform Support](planning/PLATFORM_SUPPORT.md) and [Acceptance Criteria](planning/ACCEPTANCE_CRITERIA.md).
