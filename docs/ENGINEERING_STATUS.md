# Engineering Status

## Active package: WP-0101 — configuration, structured errors and diagnostics primitives

**Branch:** `work/engine-foundation-wp01`

### Delivered in this checkpoint
- Python package skeleton and isolated test suite.
- Exact rational frame-rate conversion primitives.
- Capability measurement/snapshot contracts with explicit UNKNOWN state.
- Structured engine error and preflight result contracts.
- Configurable data/cache/media roots and path containment check.
- Developer setup and baseline tests.

### Not included / not yet implemented
- Actual OS, CPU, RAM, disk, GPU or FFmpeg probing.
- SQLite persistence and migrations.
- FFmpeg/FFprobe execution, media ingest, timeline rendering or export.
- Web UI, XL EDIT, XL CLIP, job queue, worker isolation or recovery.
- Production packaging and platform-specific validation.

### Gate
WP-0101 passes only when the tests run on the supported Python baseline and the code review confirms that unknown capability data never defaults to supported. The next package must not begin until this gate is recorded.
