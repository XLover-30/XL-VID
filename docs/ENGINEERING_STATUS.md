# Engineering Status

## Active package: WP-0101 — configuration, structured errors and diagnostics primitives

**Branch:** `work/engine-foundation-wp01`

### Delivered in this checkpoint
- Python package skeleton and developer test setup.
- Exact rational frame-rate type and frame/tick conversion contract.
- Capability measurement/snapshot contract with explicit UNKNOWN state.
- Structured engine error and preflight result contracts.
- Configurable data/cache/media roots with resolved-path containment checks.
- Baseline tests and developer setup.

### Validation status
- [ ] Python 3.11 CI workflow completed successfully.
- [ ] Review exact sequence-timebase policy before starting WP-0002/WP-0003 work.
- [ ] Verify allowed-root behavior on Windows and Linux.

### Not included / not yet implemented
- Actual OS, CPU, RAM, disk, GPU or FFmpeg probing.
- SQLite persistence and migrations.
- FFmpeg/FFprobe execution, media ingest, timeline renderer or export.
- Web UI, XL EDIT, XL CLIP, job queue, worker isolation or recovery.
- Production packaging and platform-specific validation.

### Gate
WP-0101 passes only when automated tests pass in CI and code review confirms that unknown capability data never defaults to supported. The GitHub connection can author and inspect code but cannot execute this suite directly. The next package must not begin until test evidence is recorded.
