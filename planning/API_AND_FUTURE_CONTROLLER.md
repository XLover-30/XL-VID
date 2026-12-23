# XL-VID API and External Controller Contract

## 1. Purpose
Provide a stable, vendor-neutral API for the UI, CLI, notebooks and authorized external controllers. It exposes typed application operations; it is not an embedded autonomous agent and does not accept free-form prompts as executable commands.

## 2. API capabilities
- Discover app/API/schema versions, runtime limits, codecs, render backends and hardware.
- Retrieve runtime capability snapshots and per-operation capability evaluations.
- Run preflight validation for project, recipe, media, export, AI and batch operations.
- Create/open/save projects; import/probe/list media; manage bins and relink assets.
- Read and mutate timeline through typed commands: tracks, clips, trim/split/move, text, subtitles, effects, keyframes, markers and export settings.
- Validate projects/recipes/story plans; create previews and render jobs.
- Manage XL CLIP scans, profiles, queues, per-file jobs, retry, pause/resume/cancel and reports.
- Manage optional skills, AI adapters, model packs, asset packs and styles subject to separate permissions and approval.
- Retrieve logs, progress events, output metadata and diagnostics.

## 3. Controller behavior
A controller may translate user-approved intent into typed project commands or a versioned Story Edit Plan. The controller must show proposed changes and request approval according to policy. No controller can bypass validation, allowed roots, job/resource limits, audit logs or destructive-action confirmation. Controllers do not receive arbitrary shell or unrestricted filesystem APIs.

## 4. API design
- Version all endpoints and request/response schemas.
- Use typed Pydantic-compatible contracts and publish OpenAPI/JSON schemas and examples.
- Long-running tasks return job IDs with status/progress/log endpoints or event streaming.
- Use idempotency keys for job creation and extension installation.
- Commands include project revision/expected state to prevent stale writes.
- Return structured error codes, field paths, recoverability, retry safety and remediation.
- Support cancellation, access revocation, scoped tokens and audit history.

## 5. Runtime capability and preflight contracts
Capability snapshot is versioned and includes runtime/platform, CPU architecture, memory/disk observations, GPU compute, hardware codec support, FFmpeg build features, permissions, persistence, background execution and telemetry quality. Each value records source, timestamp and whether measured, estimated or unknown.

Evaluate operation capability against the active runtime, backend, media input, parameters and dependencies. Use states SUPPORTED, LIMITED, UNSUPPORTED or UNKNOWN. Preflight result is READY, READY_WITH_WARNINGS, BLOCKED or NEEDS_USER_DECISION. A blocked operation must not be submitted as a runnable job.

## 6. Structured error response
Return stable machine-readable code, category, summary, technical_detail, operation_id/job_id, field_path, recoverable, retry_safe, remediation, runtime_version, backend_version and diagnostic_id. Example categories: CAPABILITY_UNSUPPORTED, CPU_ARCH_UNSUPPORTED, CODEC_ENCODER_MISSING, FILTER_MISSING, STORAGE_PERMISSION_DENIED, DISK_SPACE_LOW, MEMORY_BUDGET_EXCEEDED, RESOURCE_PRESSURE, MODEL_RUNTIME_MISSING, BACKGROUND_EXECUTION_RESTRICTED, PROCESS_INTERRUPTED, WORKER_CRASHED, CHECKPOINT_INVALID and OUTPUT_VALIDATION_FAILED.

Do not leak secrets, tokens or unrestricted local paths. User-facing messages must identify what is unavailable, why, whether data is safe and the next action.

## 7. Resource and job lifecycle
Job states include DISCOVERED, PREFLIGHT, READY, QUEUED, RUNNING, PAUSE_REQUESTED, PAUSED, CHECKPOINTED, RETRY_WAITING, VERIFYING, COMPLETED, FAILED, INTERRUPTED, SKIPPED and CANCELLED. Scheduler enforces conservative resource budgets and admission control. Under pressure it stops new work, reduces concurrency, checkpoints and pauses/cancels at safe boundaries. Restart recovery validates checkpoints and partial outputs; operations without safe mid-stream resume restart the affected file.

Never promise interception of OS-level OOM kills, sudden power loss or thermal shutdown. Expose best-effort telemetry and recovery status.

## 8. Example resource groups
Capabilities/runtime; preflight/diagnostics; controller sessions; projects/sequences/tracks/clips; media/assets/bins; timeline commands; effects/transitions/fonts; subtitles; recipes/styles; skills/models/packs; scans/batch runs/jobs; previews/renders/exports; logs/reports.

## 9. Security
TLS for remote access, authentication, least-privilege scopes, per-project permissions, allowed filesystem roots, request limits, rate limits and audit logs. Explicit approval is required for destructive overwrite, external upload, paid service use, model/asset download and executable extension activation. No endpoint exposes unrestricted shell execution.

## 10. Story plans and reference client
Accept only versioned structured Story Edit Plans, validate capabilities and media, and create a preview before applying. Missing required media or unsupported operations block render; optional fallbacks must be declared. Provide Python client and CLI examples plus mock controller tests.
