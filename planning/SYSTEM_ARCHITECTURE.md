# XL-VID System Architecture

## 1. Architectural layers
1. **Presentation:** web UI, XL EDIT, XL CLIP, responsive mobile views, CLI and notebook entry points.
2. **Application services:** commands/use cases, project editing, media ingest, render orchestration, batch orchestration, validation, approval and job management.
3. **Domain/core:** versioned project, timeline, tracks, clips, effects, keyframes, media references, recipes, story plans, render graph and capability contracts.
4. **Extension system:** deterministic skills, optional AI adapters/models, effects, transitions, asset packs, styles, import/export and render backends.
5. **Infrastructure/adapters:** FFmpeg/FFprobe, optional PyAV/OpenCV, storage, SQLite, hardware probing, model runtimes, API server, OS/Colab/Android adapters.

Core domain code must not import UI frameworks, vendor SDKs, model libraries, notebook modules or platform-specific paths.

## 2. Canonical project and timeline
Use a versioned, non-destructive project format independent of UI and renderer:
- Project metadata, sequence settings, frame rate/timebase, resolution, pixel aspect, color space and audio sample rate.
- Media assets with stable IDs, source URI/path abstraction, probe metadata, checksums/fingerprints and relink state.
- Tracks with type, order, visibility/mute/lock/solo, compositing/audio routing and track-level effects.
- Timeline objects with stable IDs, source in/out, timeline start/duration, transform, speed, opacity, volume, keyframes and effect stacks.
- Separate text/title, subtitle, graphic, overlay and audio objects.
- Transitions, markers, ranges, nested sequences, groups and automation curves.
- Project version, app version, schema version, autosave/recovery metadata and dependency references.

Represent time using rational timebase/frame indices or integer ticks; avoid floating-point seconds as the canonical timing representation. UI timecode is a display/entry format. Preserve frame accuracy across mixed frame rates and variable-frame-rate media through explicit normalization/probe policy.

## 3. Render graph
Translate the canonical project into a typed render graph. FFmpeg/FFprobe is the primary probe/encode/mux/filter backend. PyAV/OpenCV may be used for frame-level operations where justified. Keep FFmpeg command strings out of the project format. Render nodes declare input/output formats, capabilities, color/audio semantics, resource needs and deterministic parameters. Backend adapters report unavailable features.

## 4. XL EDIT services
Media ingest/catalog, timeline command service, undo/redo command history, autosave/recovery, proxy/cache manager, preview renderer, waveform/thumbnail generation, effect/keyframe evaluation, audio mixing, color pipeline, subtitle/text layout and export/render queue.

## 5. XL CLIP services
Folder scanner, safe path policy, media probe, recipe resolver, input-role mapper, dry-run validator, persistent queue, scheduler, retry/checkpoint manager, output verifier and report exporter. Each file/story is an independent job by default.

## 6. AI utilities
AI is optional and user-invoked, not an autonomous agent. Define a small-model adapter contract for tasks such as speech-to-text, VAD/silence detection, scene/shot detection, subtitle alignment, lightweight audio denoise, speaker segmentation and smart reframing. Model weights are separate packs, downloaded/imported only after explicit user action, with checksum/license/size/runtime checks. Models load on demand and release resources. AI suggestions never silently alter timeline state; user reviews and accepts generated transcripts, cuts, crops or assets.

## 7. External controller boundary
Expose a versioned typed API for external tools/controllers to perform explicitly permitted actions. A controller may submit project commands or a Story Edit Plan, but cannot send arbitrary shell commands, bypass validation, access unrestricted paths, silently upload media or autonomously make unapproved destructive/paid actions. Scope tokens by project, operation and allowed roots; audit all mutations.

## 8. Extension contracts
Distinct categories: Skill/Operation, AI Model Adapter, Model Pack, Asset Pack, Workflow/Style, Import/Export Adapter and Render Backend. Validate manifests, versions, permissions, checksums, licenses and runtime compatibility. Discovery does not execute code. Executable extensions require explicit activation and isolation; asset packs are data-only.

## 9. Persistence and jobs
SQLite is a suitable initial local project/job database; project documents and media remain portable files. Persist project snapshots, autosaves, job states, logs, retry counts, input fingerprints, dependency versions and output validation. Long-running tasks expose job IDs and progress events.

## 10. Runtime adapters
Use configurable storage roots and capability detection. No hardcoded /content, Windows drive letters or Android paths in core. Runtime adapters provide filesystem access, process execution, hardware/codec discovery, cache paths and lifecycle handling for Windows, Linux, Colab and Termux. Colab ephemeral storage must be distinguished from mounted persistent storage. Android SAF/storage permissions and process/background limits must be handled explicitly.

## 11. Security and reliability
Validate archive paths, media paths, API inputs and extension manifests. Use allowed roots, least-privilege tokens, TLS for remote access, audit logs, resource limits, safe temporary outputs and atomic finalization. Never overwrite originals. Isolate untrusted executable extensions. Fail one batch item independently unless fail-fast is explicitly chosen.
