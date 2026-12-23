# XL CLIP — Batch Processing Plan

## 1. Purpose

XL CLIP processes selected audio/video media using a previously saved processing profile or Edit Recipe. It is optimized for repeatability, bulk operation, monitoring, and recovery.

## 2. Folder scanning

Support both modes:
- **Current folder only** — scan files directly inside the selected folder.
- **Recursive** — scan the selected folder and all subfolders.

Allow filters for supported media type (video, audio, image where supported), extensions, include/exclude patterns, and hidden/system files. Prevent accidental scanning of the output folder when it is nested inside the source folder.

## 3. Batch setup

Required inputs:
- Source folder.
- Output folder.
- Scan mode.
- Supported media filters.
- Recipe/profile and immutable version.
- Export profile.
- Collision/overwrite policy.

Optional inputs:
- Include/exclude patterns.
- Maximum file count or size guard.
- Preserve folder structure.
- Filename template.
- Skip already completed outputs.
- Retry failed jobs.
- Resource/concurrency limit.

## 4. Scan and preflight

For each discovered file:
1. Resolve canonical path.
2. Probe media streams and metadata.
3. Classify as supported/unsupported.
4. Compute an input fingerprint (initially size + modification time; optionally content hash).
5. Check output collision and prior job history.
6. Validate recipe compatibility.
7. Record skip/reject reasons.

The scan must be previewable before the user starts the batch.

## 5. Job queue and lifecycle

Suggested states:
DISCOVERED → VALIDATING → READY → QUEUED → RUNNING → VERIFYING → COMPLETED

Additional states:
SKIPPED, FAILED, RETRY_WAITING, CANCEL_REQUESTED, CANCELLED, PAUSED.

Each file is an independent job. One failure must not stop unrelated jobs unless the user selected fail-fast behavior.

## 6. Reliability

- Persist jobs and state transitions.
- Resume after process/runtime restart where checkpoints permit.
- Retry transient failures with bounded attempts and backoff.
- Do not retry deterministic validation errors endlessly.
- Support pause/cancel with safe boundaries.
- Verify output existence, non-zero size, readable streams, expected duration/resolution/codec where applicable.
- Use atomic output finalization (temporary output then rename) where supported.
- Store per-file logs and a batch summary report.

## 7. Duplicate and overwrite policies

Provide explicit policies:
- Skip if a valid matching output already exists.
- Replace only after user confirmation or explicit policy.
- Create a uniquely suffixed output.
- Reprocess when input fingerprint or recipe version changes.

Never silently overwrite source files. Source and output roots must be checked for unsafe overlap.

## 8. Resource scheduling

Limit concurrent jobs according to detected CPU, RAM, GPU, VRAM, storage, and encoder capabilities. Defaults should be conservative and adjustable. CPU/GPU inference and hardware video encoding are separate capabilities.

Batch concurrency must account for memory-intensive skills and render backends. A single-file sequential mode must always be available for constrained Colab sessions.

## 9. Reporting

Show total discovered, supported, queued, completed, failed, skipped, cancelled; per-file progress and elapsed time; error category; output path and validation status; retry/open-output actions; exportable CSV/JSON report.

## 10. Direct and XL EDIT-originated runs

XL CLIP supports:
- Direct selection of an existing recipe/profile.
- Opening with a recipe passed from XL EDIT via **Send to XL CLIP**.

The selected recipe version is pinned for the batch so later edits to the recipe do not alter a running batch.