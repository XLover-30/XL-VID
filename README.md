# XL-VID

XL-VID is a cross-platform video production suite with two workspaces: **XL EDIT** (non-destructive multi-track editing) and **XL CLIP** (folder-based batch processing).

## Engineering status

This repository is being built in sequential, testable work packages. See [the work-package plan](planning/SEQUENTIAL_ENGINEERING_WORK_PACKAGES.md), [system architecture](planning/SYSTEM_ARCHITECTURE.md), and [technical decisions](planning/DECISIONS.md).

**Current implementation checkpoint:** WP-0101 — portable engine foundation. This checkpoint introduces a small Python domain/runtime foundation and tests. It is not a working NLE, renderer, or batch transcoder yet.

## Development

Requirements: Python 3.11 or newer.

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# Linux/macOS: source .venv/bin/activate
python -m pip install -e ".[dev]"
python -m pytest
```

The foundation is deliberately standard-library-first. FFmpeg/FFprobe integration, persistent SQLite jobs, media scanning, rendering, and the web application will be introduced in their own work packages behind explicit contracts.

## Safety and support

- Source media is read-only by default; future operations must write to distinct output paths.
- Capability probes distinguish unavailable and unknown measurements.
- Runtime support is operation-specific; Android/Termux and Colab have documented constraints.
- Resource supervision is best-effort. The application cannot guarantee prevention of OS-level OOM termination or sudden power loss.
- AI is optional and user-invoked; no AI model is required for core workflows.

See [Platform Support](planning/PLATFORM_SUPPORT.md) and [Acceptance Criteria](planning/ACCEPTANCE_CRITERIA.md).
