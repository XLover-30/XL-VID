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

### Delivered in this branch (pending CI)
- Platform-neutral runtime profile and explicit Colab detection markers.
- Colab path policy: data/cache remain under ephemeral `/content`; outputs are ephemeral unless an already-mounted Drive root is explicitly supplied.
- Directory preparation helper; no automatic Drive mount.
- Read-only Colab preflight script for Python, FFmpeg/FFprobe, GPU command and Drive mount visibility.
- Colab quickstart and runtime path tests.

### Validation status
- [ ] New Windows/Linux CI matrix passes for WP-0102.
- [ ] Fresh Colab CPU runtime clone/install/test smoke test.
- [ ] Optional GPU runtime preflight reviewed; no encoder compatibility claim.
- [ ] Explicit Drive mount and path policy manually verified in Colab.

### Not implemented
- FFmpeg/FFprobe media execution, codec/filter compatibility probes.
- CPU/RAM/disk/GPU resource budgets or OOM prevention.
- SQLite persistence, durable jobs/checkpoints/resume.
- Media ingest, render graph, NLE UI, XL EDIT or XL CLIP workflows.

### Gate
Do not start the next package until CI and the Colab smoke-test evidence are recorded. Colab session loss and OS OOM termination cannot be prevented reliably; only best-effort detection/recovery can be designed.
