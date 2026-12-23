# Engineering Status

## Completed checkpoint: WP-0101 — portable foundation contracts

**Branch:** `work/engine-foundation-wp01`  
**CI:** Python 3.11 tests passed on Ubuntu and Windows in [run 51305622325](https://github.com/XLover-30/XL-VID/actions/runs/51305622325).

### Delivered
- Python package skeleton and developer test setup.
- Exact rational frame-rate type and frame/tick conversion contract.
- Capability measurement/snapshot contract with explicit UNKNOWN state.
- Structured engine error and preflight result contracts.
- Configurable data/cache/media roots with resolved-path containment checks.
- Baseline tests and developer setup.

## Active checkpoint: WP-0102 — Colab-first runtime adapter

**Branch:** `work/colab-runtime-wp02`

### Delivered
- Platform-neutral runtime profile and explicit Colab detection markers.
- Colab path policy: data/cache remain under ephemeral `/content`; outputs are ephemeral unless an already-mounted Drive root is explicitly supplied.
- Directory preparation helper; no automatic Drive mount.
- Read-only Colab preflight script for Python, FFmpeg/FFprobe, GPU command and Drive mount visibility.
- Colab quickstart and runtime path tests.

### Validation status
- [x] Windows CI passed — job 158493988152, workflow run [51306378581](https://github.com/XLover-30/XL-VID/actions/runs/51306378581).
- [x] Ubuntu CI passed — job 158493988601, workflow run [51306378581](https://github.com/XLover-30/XL-VID/actions/runs/51306378581).
- [ ] Fresh Colab CPU runtime clone/install/preflight/test smoke test.
- [ ] Explicit Drive mount and path policy manually verified in Colab.
- [ ] Optional GPU preflight reviewed if a GPU runtime is available; no encoder compatibility claim.

### Not implemented
- FFmpeg/FFprobe media execution, codec/filter compatibility probes.
- CPU/RAM/disk/GPU resource budgets or OOM prevention.
- SQLite persistence, durable jobs/checkpoints/resume.
- Media ingest, render graph, NLE UI, XL EDIT or XL CLIP workflows.

### Gate
WP-0103 is blocked until the fresh Colab CPU smoke test and explicit storage-policy check are recorded. Colab session loss and OS OOM termination cannot be prevented reliably; only best-effort detection/recovery can be designed.
