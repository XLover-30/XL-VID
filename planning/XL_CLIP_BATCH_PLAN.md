# XL CLIP — Media Processing and Batch Workspace

## 1. Purpose
XL CLIP is a dedicated processing control room for applying deterministic operations, profiles and reusable recipes to one or many media files. It is not the timeline editor.

## 2. Media operations
Provide typed, validated operations where supported: transcode/re-encode, remux, trim by timestamp, extract audio, convert audio, normalize loudness, resize, crop, pad, change aspect ratio, rotate, change frame rate, create proxy, image-sequence handling, watermark/overlay, subtitle mux/burn, metadata inspection and checksum verification. Additional skills can register new operations. Never imply support for an operation that the active backend cannot perform.

## 3. Scan and setup
- Source folder, output folder, current-folder or recursive scan.
- File-type/extension filters, include/exclude patterns, hidden-file policy and max file/size guards.
- Avoid scanning nested output folders; enforce allowed roots and safe path resolution.
- Probe metadata, detect unsupported/corrupt files, compute fingerprints and preview discovered files.
- Select operation profile or immutable recipe version; configure parameters, naming, preserve-folder-structure and collision policy.
- Dry-run shows per-file planned operation, mapping, expected outputs and blockers before execution.

## 4. Queue and recovery
Each file is an independent job with states such as DISCOVERED, VALIDATING, READY, QUEUED, RUNNING, VERIFYING, COMPLETED, FAILED, SKIPPED, RETRY_WAITING, PAUSED and CANCELLED. Persist all state transitions, progress, logs, input fingerprint, recipe/dependency versions, output metadata and checkpoint data. Support bounded retry, resume, pause/cancel at safe boundaries, skip-existing and explicit fail-fast mode. One failure does not stop unrelated jobs by default.

## 5. Resource-aware execution
Detect CPU, RAM, GPU, VRAM, disk, codec and hardware-encoder capabilities separately from AI inference capability. Provide conservative concurrency defaults, per-operation resource profiles, sequential fallback and user-configurable limits. Colab session loss/ephemeral disk, Windows file locks, Linux permissions and Android process limits must be accounted for.

## 6. Output integrity
Never modify original inputs. Support skip, unique suffix, explicit replace and versioned output policies. Use temporary outputs and atomic finalization where supported. Verify output existence, size, stream readability, duration/resolution/codec and requested operation. Record warnings and validation status.

## 7. Reporting
Show discovered/supported/queued/completed/failed/skipped/cancelled counts, per-file progress, duration, elapsed time, throughput, logs, error category, output path and validation. Export CSV/JSON reports. Provide retry, reveal/open output and diagnostic actions.

## 8. Recipe integration
XL CLIP can run built-in profiles directly or recipes authored in XL EDIT/story workflow. Pin exact recipe, skill, model-adapter, model-pack and asset-pack versions for every run. Mapping rules must define primary video, optional secondary clips, audio, logo, captions and other roles; ambiguous mapping blocks or requests user input.
