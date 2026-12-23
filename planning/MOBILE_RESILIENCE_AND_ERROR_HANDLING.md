# Mobile Resilience and Error-Handling Specification

## 1. Goal and non-goals
Provide safe, predictable XL-VID use on constrained phones without claiming desktop parity. The system must detect incompatibility before work starts where possible, explain the cause, protect user data, and recover from interruptions. It cannot guarantee prevention or interception of Android/Linux kernel OOM kills, forced process termination, thermal shutdown or sudden power loss.

## 2. Capability evaluation model
Evaluate a requested feature against the actual execution runtime and input—not merely the phone model or screen size. Inputs include CPU architecture/instruction support, available memory (if measurable), storage and write permission, codec/decoder/encoder/filter support, FFmpeg build, operation parameters, background/lifecycle constraints, model runtime and declared resource profile.

Each capability reports:
- state: SUPPORTED | LIMITED | UNSUPPORTED | UNKNOWN
- reason/error code, source adapter, timestamp, confidence/measurement quality
- measured/estimated/unknown resource values and required dependencies
- remediation or alternative, if one is verified

Do not turn missing telemetry into a false “supported” result. Recheck volatile values before execution.

## 3. Preflight contract
All resource-intensive actions (preview effects, proxy generation, transcode, render, AI inference, batch concurrency, large imports) pass a preflight stage.

Preflight checks input validity, backend features, CPU compatibility, storage permissions, available disk, estimated peak memory, model residency, concurrency and policy budgets. It returns:
- READY: all required checks pass.
- READY_WITH_WARNINGS: work can proceed with a disclosed limitation or conservative mode.
- BLOCKED: required capability/dependency/permission/resource is absent.
- NEEDS_USER_DECISION: a safe alternative or quality/resource trade-off needs user choice.

Do not enqueue blocked work as runnable. The UI must show the actual reason, not a generic failure.

## 4. Structured error taxonomy
Stable machine-readable categories include:
- CAPABILITY_UNSUPPORTED / CAPABILITY_UNKNOWN
- CPU_ARCH_UNSUPPORTED / CPU_INSTRUCTION_MISSING
- CODEC_DECODER_MISSING / CODEC_ENCODER_MISSING / FILTER_MISSING
- STORAGE_PERMISSION_DENIED / STORAGE_READ_ONLY / DISK_SPACE_LOW
- MEMORY_BUDGET_EXCEEDED / RESOURCE_PRESSURE
- GPU_BACKEND_MISSING / HARDWARE_ENCODER_UNAVAILABLE
- MODEL_RUNTIME_MISSING / MODEL_MEMORY_BUDGET_EXCEEDED
- THERMAL_THROTTLE_DETECTED (only when reliably observable)
- BACKGROUND_EXECUTION_RESTRICTED / PROCESS_INTERRUPTED
- INPUT_CORRUPT / INPUT_UNSUPPORTED / PARAMETER_INVALID
- WORKER_CRASHED / CHECKPOINT_INVALID / OUTPUT_VALIDATION_FAILED

Every error includes operation/job ID, category/code, user-facing summary, technical detail, recoverability, retry safety, remediation, runtime/backend versions and diagnostic correlation ID. Never expose secrets or unrestricted local paths in logs/messages.

## 5. User-facing messages
Examples:
- Unsupported: “এই ডিভাইস/রানটাইমে এই ফিচারটি ব্যবহার করা যাবে না। কারণ: প্রয়োজনীয় H.265 encoder পাওয়া যায়নি। বিকল্প: software encoder থাকলে সেটি বেছে নিন, অথবা অন্য supported runtime ব্যবহার করুন।”
- CPU incompatibility: “এই প্রসেসর/architecture-এ প্রয়োজনীয় processing backend চালানো যাচ্ছে না।”
- Low memory: “মেমোরি কমে গেছে। নতুন কাজ সাময়িকভাবে বন্ধ করা হয়েছে; বর্তমান কাজ নিরাপদ checkpoint-এ pause করার চেষ্টা চলছে।”
- Low storage: “আউটপুট তৈরির জন্য পর্যাপ্ত জায়গা নেই। অন্য destination নির্বাচন করুন বা জায়গা খালি করুন।”
- Background limitation: “Android এই অ্যাপের background কাজ সীমিত করতে পারে। কাজটি foreground-এ রাখুন; interruption হলে checkpoint থেকে resume করার চেষ্টা করা হবে।”

Show what is unavailable, why, whether the current project/file is safe, and what the user can do next. Provide “details” for technical diagnostics without overwhelming the default message.

## 6. Resource budgets and pressure response
Use conservative, configurable budgets with reserved headroom for OS/UI and unknown overhead. Estimate memory by operation profile, resolution, pixel format, frame buffers, decoder/encoder, filters, model weights, batch concurrency and preview cache. Estimates are heuristics, not guarantees.

Pressure response is staged:
1. Stop admitting new jobs and reduce batch concurrency to one or zero.
2. Reduce preview resolution/cache and release idle proxies/thumbnails/model allocations.
3. Persist project state, job metadata, logs and safe checkpoints.
4. Pause at a safe boundary when supported; otherwise cancel gracefully and retain the last valid checkpoint.
5. Offer lower-memory alternatives: lower preview quality, smaller output dimensions, software/hardware backend switch if available, sequential processing, disable optional effects/models or move work to a stronger runtime.
6. Isolate heavy workers in child processes where feasible; terminate a stuck worker after timeout, not the entire application as routine policy.
7. On next launch, validate the checkpoint and partial output before offering resume/retry.

A hard OS OOM kill may occur without a final callback. Therefore persist frequently enough for the operation's risk profile and make outputs transactional. Never assume that catching a Python/JavaScript memory exception covers native FFmpeg allocation failure or OS process kill.

## 7. Job and project recovery
Persist job state transitions and checkpoints in durable storage. Distinguish QUEUED, PREFLIGHT, RUNNING, PAUSE_REQUESTED, PAUSED, CHECKPOINTED, RETRY_WAITING, FAILED, INTERRUPTED, VERIFYING, COMPLETED and CANCELLED. Resume only from a validated checkpoint; if an operation cannot resume mid-stream, restart that file from the beginning while retaining completed independent files. Use temporary output names and atomic finalization where supported. Never present an incomplete file as completed.

Project autosave and job checkpoints are separate concerns. Use database transactions, periodic snapshots and recovery journals. If storage itself is ephemeral (e.g. Colab runtime), warn and provide a persistent destination choice before long jobs.

## 8. Android-specific policy
- Treat SAF/document-provider access and Termux private storage as distinct storage adapters.
- Ask for only required storage permissions and verify access to the selected folder.
- Probe codecs and MediaCodec per device/runtime; do not assume hardware acceleration.
- Background execution and thermal telemetry may be unavailable; disclose uncertainty.
- Prefer short jobs, sequential batch defaults, low-resolution preview and explicit foreground operation.
- Expose pause/resume and checkpoint controls where the backend supports safe boundaries.
- The responsive mobile web UI can control a reachable backend, but phone browser capability does not imply the server/runtime has matching compute resources.

## 9. Required tests
Simulate unsupported CPU/backend, missing encoder/filter, denied folder permission, read-only destination, low disk, low memory before start, memory pressure during preview/render, model load failure, worker crash, forced process termination, invalid checkpoint, corrupted partial output, Android background interruption and app restart. Verify clear messaging, no source overwrite, no false completion and successful recovery where technically possible.
