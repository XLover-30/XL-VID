# XL-VID System Architecture

## 1. Architectural layers
1. **Presentation:** one responsive web application (desktop/tablet/mobile layouts), XL EDIT, XL CLIP, CLI and notebook entry points.
2. **Application services:** commands/use cases, project editing, media ingest, render orchestration, batch orchestration, preflight validation, capability evaluation, resource supervision, recovery and job management.
3. **Domain/core:** versioned project, timeline, tracks, clips, effects, keyframes, media references, recipes, story plans, render graph, capability contracts, resource budgets and structured errors.
4. **Extension system:** deterministic skills, optional AI adapters/models, effects, transitions, asset packs, styles, import/export and render backends.
5. **Infrastructure/adapters:** FFmpeg/FFprobe, optional PyAV/OpenCV, storage, SQLite, hardware/runtime probing, process supervisor, model runtimes, API server and OS/Colab/Android adapters.

Core domain code must not import UI frameworks, vendor SDKs, model libraries, notebook modules or platform-specific paths. Application services receive typed interfaces; runtime adapters implement those interfaces. The same project document and use-case contracts must behave consistently across runtimes.

## 2. Canonical project and timeline
Use a versioned, non-destructive project format independent of UI and renderer. Store project/sequence metadata, rational timebase/frame rate, resolution, pixel aspect, color space, audio sample rate, stable media IDs and source URI abstractions; tracks and independently editable timeline objects; effects/keyframes/transitions/markers/ranges/nested sequences/groups; schema/app versions, autosave/recovery metadata and dependency references.

Represent time using rational timebase/frame indices or integer ticks; avoid floating-point seconds as canonical timing. UI timecode is a display/entry format. Preserve frame accuracy across mixed frame rates and variable-frame-rate media through explicit probe/normalization policy.

## 3. Render graph
Translate the canonical project into a typed render graph. FFmpeg/FFprobe is the primary probe/encode/mux/filter backend. PyAV/OpenCV may be used for justified frame-level operations. Keep FFmpeg command strings out of the project format. Render nodes declare input/output formats, capabilities, color/audio semantics, resource estimates and deterministic parameters. Backend adapters report unavailable features.

## 4. Capability and preflight subsystem
Implement a versioned RuntimeCapabilitySnapshot and OperationCapability evaluation:
- Probe OS/runtime, CPU architecture/instruction support, RAM/disk, GPU/VRAM, encoder/decoder, FFmpeg build/filter/codec availability, permissions, persistence and background lifecycle.
- Distinguish hardware video encoding/decoding from GPU compute and AI inference.
- Capability values include state, measured/estimated/unknown value, source, confidence, timestamp and adapter version.
- Evaluate each operation against runtime, backend, media input, parameters, extension/model dependencies and policy.
- Preflight returns READY, READY_WITH_WARNINGS, BLOCKED or NEEDS_USER_DECISION with stable error codes, field paths and remediation.
- Recheck volatile constraints immediately before job start; cache static probes with expiry, not dynamic memory/disk/permission state.

## 5. Resource supervision and recovery
A ResourceSupervisor applies conservative per-operation budgets for RAM, temporary disk, CPU/GPU concurrency and model residency. A JobScheduler performs admission control and avoids starting jobs that exceed configured budgets. During execution, telemetry triggers staged response:
1. Reduce concurrency / stop admitting new work.
2. Checkpoint project/job state and flush logs/metadata.
3. Pause at safe boundaries or cancel gracefully when the operation supports it.
4. Release optional model/cache resources and lower preview quality.
5. If a worker becomes unresponsive, terminate only the isolated worker process after a timeout; retain last committed checkpoint.
6. Recover queued/running jobs on next launch using persisted state and output validation.

Never promise that an application can intercept OS-level OOM kills, thermal shutdowns or sudden power loss. Design for best-effort early warning and restart recovery. Never force-kill the entire app as the normal memory strategy. Protect project database writes with transactions and use temporary output + atomic finalization where supported.

## 6. XL EDIT services
Media ingest/catalog, timeline command service, undo/redo command history, autosave/recovery, proxy/cache manager, preview renderer, waveform/thumbnail generation, effect/keyframe evaluation, audio mixing, color pipeline, subtitle/text layout and export/render queue.

## 7. XL CLIP services
Folder scanner, safe path policy, media probe, recipe resolver, input-role mapper, dry-run validator, persistent queue, scheduler, retry/checkpoint manager, output verifier and report exporter. Each file is an independent job by default.

## 8. AI utilities
AI is optional and user-invoked. Small-model adapter declares task, runtime, quantization, estimated RAM/VRAM, CPU/GPU needs, license and limitations. Weights are separately installed with explicit action, checksum/license/size/runtime checks. Load on demand, release when idle/under pressure; AI proposals never silently mutate timeline state.

## 9. External controller boundary
Expose a versioned typed API. Controllers cannot send arbitrary shell commands, bypass validation, access unrestricted paths, silently upload media or autonomously perform unapproved destructive/paid actions. Scope tokens by project, operation and allowed roots; audit mutations.

## 10. Extension contracts
Distinct categories: Skill/Operation, AI Model Adapter, Model Pack, Asset Pack, Workflow/Style, Import/Export Adapter and Render Backend. Validate manifests, versions, permissions, checksums, licenses and runtime compatibility. Discovery does not execute code. Executable extensions require explicit activation and isolation; asset packs are data-only.

## 11. Persistence and jobs
SQLite is a suitable initial local project/job database; project documents and media remain portable files. Persist project snapshots, autosaves, job states, logs, retry counts, input fingerprints, dependency versions, capability snapshot reference and output validation. Long-running tasks expose job IDs and progress events.

## 12. Runtime adapters
Use configurable storage roots and capability detection. No hardcoded /content, Windows drive letters or Android paths in core. Runtime adapters provide filesystem access, process execution, hardware/codec discovery, cache paths, telemetry quality and lifecycle handling for Colab, Windows, Linux and Termux. Colab uses ephemeral `/content` for active data/cache; Drive persistence is explicit and opt-in, never auto-mounted. Colab sessions and `/content` can reset without warning. Android SAF/background limits are explicit.

## 13. Security and reliability
Validate archive/media paths, API inputs and extension manifests. Use allowed roots, least-privilege tokens, TLS for remote access, audit logs, resource limits, safe temporary outputs and atomic finalization. Never overwrite originals. Isolate untrusted executable extensions. Fail one batch item independently unless fail-fast is explicitly chosen.
