# XL-VID Sequential Engineering Work Packages

**Execution policy:** work one package at a time. Do not start the next package until the current package's acceptance tests pass, documentation is updated and a working checkpoint/tag is recorded. This is a build order, not a calendar estimate. Feature catalogue IDs are the traceability keys.

## Work package format
Each package must have: scope, prerequisite contracts, implementation tasks, tests, platform matrix, resource/security review, demo scenario, acceptance evidence and rollback note. Keep tasks small enough to review independently. No large feature bundle should be marked complete because a mock UI exists.

## Stage 0 — Technical design freeze (no production features)
- WP-0001: Repo structure, dependency policy, supported Python/JS versions and packaging decisions.
- WP-0002: Domain schema: Project, Sequence, Track, TimelineObject, MediaRef, Effect, Keyframe, Recipe and migration strategy.
- WP-0003: Rational timebase, frame/timecode conversion, VFR ingest and audio clock policy.
- WP-0004: Typed Render Graph and capability contract; no raw FFmpeg command stored as project data.
- WP-0005: Preview/render separation, backend interfaces and parity test plan.
- WP-0006: Runtime adapters for Colab first, then Windows/Linux/Termux; storage/process/security boundaries.
- WP-0007: Responsive web design system, desktop/tablet/mobile navigation and timeline interaction prototype.
- WP-0008: Capability snapshot, operation capability, preflight result, error catalogue and resource budget schema.
- WP-0009: Job state machine, checkpoint semantics, atomic output and restart recovery contract.
- WP-0010: Codec/container/filter support matrix, FFmpeg build strategy, patent/license and redistribution review.
- WP-0011: API/OpenAPI schemas, extension manifest, threat model and permission model.
**Exit:** architecture decisions recorded; prototype/benchmark evidence exists for high-risk choices; user approves Phase 1.

## Stage 1 — Portable foundation and diagnostics
- WP-0101: Platform-neutral package/configuration, rational time primitives, structured errors and capability contracts. (CI passed on Ubuntu + Windows.)
- WP-0102: Colab-first runtime bootstrap and storage adapter contract; keep core platform-neutral and add Windows/Linux adapters later.
- WP-0103: SQLite schema/migrations and durable job/project state.
- WP-0104: Full platform/runtime and storage adapters for Windows/Linux/Colab/Termux with safe allowed roots.
- WP-0105: CPU/RAM/disk/GPU/codec/filter/permission probes with confidence/unknown state.
- WP-0106: Operation capability evaluator and preflight dry-run API.
- WP-0107: Resource budget policy, scheduler admission control and pressure simulation.
- WP-0108: Worker process boundary, cancellation and crash/restart recovery.
- WP-0109: Capability center UI and localized actionable error messages.
**Exit:** Colab CPU smoke test passes; simulated unsupported CPU, missing encoder, low disk/RAM and permission errors block or degrade correctly; recovery tests pass.

## Stage 2 — Responsive application shell and XL CLIP minimum complete workflow
- WP-0201: Single responsive web shell, XL EDIT/XL CLIP switcher, desktop/tablet/mobile breakpoints.
- WP-0202: Media folder selection, allowed-root validation, scan filters and FFprobe metadata.
- WP-0203: Dry-run operation plan and compatibility table.
- WP-0204: First deterministic operation (transcode or remux) with typed settings.
- WP-0205: Persistent per-file queue, progress, logs, cancel, retry and failure isolation.
- WP-0206: Output validation, atomic finalization, CSV/JSON report.
- WP-0207: Mobile resource-pressure UX and job monitoring.
**Exit:** one folder can be safely scanned, previewed, processed and reported on desktop; mobile layout can monitor/control supported jobs; source files remain unchanged.

## Stage 3 — XL EDIT core editing vertical slice
- WP-0301: Project create/open/save and portable media references.
- WP-0302: Media bins, probe details, thumbnails and proxy baseline.
- WP-0303: Sequence/track model and independent video/audio/text/subtitle tracks.
- WP-0304: Timeline view, selection, snapping, frame-accurate trim/split/move.
- WP-0305: Source/program preview and audio/video sync.
- WP-0306: Undo/redo, autosave, backup and restart recovery.
- WP-0307: Basic render graph, export preset and output verification.
- WP-0308: Responsive mobile review/basic editing view.
**Exit:** user manually creates a multi-track edit without AI, saves/reopens and renders with frame/timecode correctness.

## Stage 4 — Professional NLE foundations
- WP-0401: Ripple/roll/slip/slide, insert/overwrite, track targeting and linked clips.
- WP-0402: Keyframe curves, transforms, opacity, volume and effect stack.
- WP-0403: Text/title/subtitle styling, animation, font fallback and export.
- WP-0404: Audio mixer, meters, buses, EQ/compressor/limiter/ducking.
- WP-0405: Color controls, LUT handling, scopes and color pipeline tests.
- WP-0406: Transitions, masks, chroma/luma key and blend modes.
- WP-0407: Proxy/cache, optimized media, relink and project archive.
- WP-0408: Render queue, export profiles, metadata and delivery validation.
**Exit:** professional core operations pass functional, performance and cross-platform tests.

## Stage 5 — Advanced desktop and mobile pro workflows
- WP-0501: Nested/compound sequences and grouping.
- WP-0502: Multicam synchronization and angle switching.
- WP-0503: Stabilization, tracking, optical flow and advanced masks.
- WP-0504: Advanced audio cleanup and optional stem separation.
- WP-0505: Advanced color management, HDR/high-bit-depth and node-based grading research.
- WP-0506: Mobile touch timeline pro controls, speed ramps, keyframes and masks.
- WP-0507: External display/keyboard and project handoff where supported.
**Exit:** every advanced feature has platform-specific preflight and verified fallback/unsupported messaging.

## Stage 6 — XL EDIT recipe bridge and XL CLIP maturity
- WP-0601: Recipe export from selected sequence with fixed parameters and input roles.
- WP-0602: Recipe schema validation, dependency pinning and media-role mapping.
- WP-0603: Per-file variable substitution and dry-run preview.
- WP-0604: Batch retry/checkpoint/resume and concurrency policy hardening.
- WP-0605: Watch folders/scheduled jobs only after explicit opt-in and safety controls.
**Exit:** one saved EDIT recipe applies consistently to a folder and creates validated outputs/reports.

## Stage 7 — Extensions, assets and optional AI
- WP-0701: Skill/operation registry and manifest validation.
- WP-0702: Asset packs, fonts, title templates, LUTs, transitions and license metadata.
- WP-0703: Model adapter/model pack install, checksum, on-demand load/unload.
- WP-0704: Optional transcription, captions, VAD, scene detection and smart reframing.
- WP-0705: Extension isolation, permission prompts, update/rollback/uninstall.
**Exit:** optional components can be removed without breaking core workflows; each AI feature is user-invoked and preflighted.

## Stage 8 — Story plans, integrations and collaboration candidates
- WP-0801: Story Edit Plan schema and storyboard review.
- WP-0802: Import external generated assets with provenance/license metadata.
- WP-0803: Typed external controller API, scopes, audit and reference client.
- WP-0804: Optional cloud project sync/collaboration feasibility study; do not include in core until privacy, cost and conflict policy approved.
**Exit:** user-approved plans become editable projects; controllers cannot bypass capability or approval gates.

## Stage 9 — Release hardening
- WP-0901: Windows/Linux package, Colab notebook and Termux constrained setup.
- WP-0902: Responsive UI accessibility and viewport/input regression suite.
- WP-0903: Codec/license/security/performance audit.
- WP-0904: Memory pressure, OOM interruption, process crash, disk full and session-loss tests.
- WP-0905: Documentation, migration, support matrix, sample projects and release checklist.
**Exit:** published support matrix and release evidence match real tested behavior.

## Feature delivery governance
- Maintain one issue per WP or small subtask, link catalogue feature IDs.
- Use labels: planning, blocked, ready, in-progress, review, tested, shipped, deferred.
- A feature is not shipped until implementation, tests, docs and platform classification all exist.
- Keep deferred P2/P3 work visible; do not delete it to make the MVP look smaller.
- No autonomous AI requirement; no production implementation before Stage 0 design freeze approval.
