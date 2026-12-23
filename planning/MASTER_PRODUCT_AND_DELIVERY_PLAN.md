# XL-VID Master Product & Delivery Plan

**Document status:** Planning baseline; not an implementation claim.  
**Canonical branch:** `main` only.  
**Product:** XL EDIT + XL CLIP in one responsive cross-platform video suite.  
**Governance:** One work package at a time; explicit approval before production implementation.

## 1. Executive product contract

XL-VID is a modular, manual-first video production suite with two intentionally distinct workspaces sharing one project model, media catalog, application services, typed render graph, capability system, job scheduler, storage layer and API.

- **XL EDIT:** frame-accurate, non-destructive multi-track NLE. Video, audio, text/title, subtitle, graphic/image, overlay and adjustment tracks remain independently editable.
- **XL CLIP:** folder-first deterministic media processor. Recursive scan, FFprobe, recipes, dry-run, per-file queue, bounded retry, safe resume/restart, output verification and reports.
- **One application:** a responsive web UI adapts to desktop, tablet and mobile. UI layout is not a proxy for backend capability. Windows/Linux/Colab are primary; Android/Termux is capability-limited.
- **Core is AI-independent:** optional small AI tasks are user-invoked, removable, preflighted and reviewable. No autonomous agent or silent timeline mutation.
- **Truthful delivery:** catalogue and roadmap entries are targets. A feature is shipped only with code, automated tests, documentation, platform evidence and accepted gate records.

## 2. Product principles and non-negotiable invariants

1. Preserve source media. Destructive overwrite requires a distinct, informed confirmation; default output is a new path or version.
2. Persist canonical time as rational timebase/frame indices or integer ticks. Do not use floating-point seconds as the source of truth.
3. Keep project data renderer-independent. Store a typed render graph separately from project intent; never persist raw FFmpeg command strings as project data.
4. Separate interactive preview from deterministic final render and maintain an explicit parity test matrix.
5. Feature availability is evaluated per operation + input + parameters + backend + runtime; states are SUPPORTED, LIMITED, UNSUPPORTED or UNKNOWN.
6. Every expensive job has static preflight and volatile resource recheck immediately before execution.
7. Isolate workers, enforce admission control, persist state/checkpoints and validate outputs before completion. OS OOM kill, sudden power loss and thermal shutdown cannot be guaranteed preventable.
8. Use SQLite initially for durable local project/job metadata with migrations and transactional writes; project/media files remain portable.
9. Runtime paths, filesystem permissions, background execution and hardware capabilities belong in adapters, not domain logic.
10. Third-party executable extensions are untrusted. Discovery is not execution; require manifest validation, explicit approval, least privilege and process-level isolation.
11. Respect codec/patent/redistribution and third-party asset/model/font licenses. Do not copy proprietary product assets, code, artwork, stock libraries or model weights.
12. Every feature has a stable ID, priority, dependencies, delivery class, target platforms, resource profile, UX states, errors, tests and acceptance evidence.

## 3. Reference architecture and data flow

### 3.1 Layering

- **Presentation:** responsive shell; XL EDIT; XL CLIP; capability center; diagnostics.
- **Application services:** typed commands/use cases; ingest; project; timeline; recipe; render; batch; queue; preflight; scheduler; recovery.
- **Domain:** versioned Project/Sequence/Track/TimelineObject/MediaRef/Effect/Keyframe/Recipe/StoryPlan, rational time, render graph contracts, capability snapshot and structured errors.
- **Infrastructure:** FFmpeg/FFprobe; optional PyAV/OpenCV; SQLite; filesystem/storage adapters; process supervisor; hardware/codec probes; API server.
- **Optional extensions:** Skill/Operation, AI Model Adapter, Model Pack, Asset Pack, Workflow/Style, IO Adapter and Render Backend.

Domain code must not import UI frameworks, notebook modules, model libraries, OS-specific paths or vendor SDKs.

### 3.2 Canonical project and render contract

Project files are versioned, non-destructive and renderer-independent. They include schema/app version, sequences, rational frame/timebase, audio sample rate, color metadata, stable media IDs, source references, tracks, clips, effects, keyframes, transitions, markers, ranges, nested sequences, dependency pins and recovery metadata.

The render graph is derived from project intent. Each typed node declares input/output media properties, parameters, determinism, backend requirements, capability requirements, resource estimate and failure semantics. The preview path may use proxies, reduced resolution and caches. The export path resolves an approved render graph and records backend/tool versions and settings. Parity is measured for supported operations rather than assumed.

### 3.3 Runtime and capability contracts

Runtime snapshots report OS/runtime, architecture/CPU flags, RAM, disk, GPU/VRAM, hardware codecs, FFmpeg build features, permissions, persistence/background limits and telemetry quality. Each value includes source, timestamp, adapter version and measured/estimated/unknown quality.

Operation evaluation uses the complete operation, media inputs, parameters, dependencies and target runtime. Preflight states are READY, READY_WITH_WARNINGS, BLOCKED or NEEDS_USER_DECISION. Dynamic memory, disk, permission and thermal observations are refreshed at admission/start; static probes may be cached with expiry.

### 3.4 Job state and recovery

Canonical job lifecycle: DISCOVERED → PREFLIGHT → READY → QUEUED → RUNNING → VERIFYING → COMPLETED, with explicit PAUSE_REQUESTED, PAUSED, CHECKPOINTED, RETRY_WAITING, FAILED, INTERRUPTED, SKIPPED and CANCELLED branches.

Persist input fingerprint, operation/recipe/dependency versions, settings, progress, logs, retry count, checkpoint reference, partial output, capability snapshot reference and verification result. A job is not completed until output validation passes. Resume only when the operation has a valid checkpoint; otherwise restart that file without losing other completed files. Use temp output and atomic finalization where supported.

## 4. Workspace scope

### XL EDIT

P0 vertical slice: create/open/save project; ingest/probe media; bins; sequence and distinct tracks; select/move/split/trim; rational frame stepping and timecode; source/program preview; undo/redo; autosave/recovery; simple deterministic export and verification.

Professional core later: ripple/roll/slip/slide; keyframes; titles and subtitles including Unicode/RTL/Indic shaping; audio mixer and meters; color/LUT/scopes; transitions/masks/chroma key; proxy/cache/relink; render queue and delivery profiles.

Advanced: compound/nested sequences, multicam, stabilization/tracking/optical flow, HDR/high-bit-depth and advanced mobile touch tools only after architecture, licensing and runtime evidence.

### XL CLIP

P0 vertical slice: allowed-root folder selection; recursive scan with filters and output-folder exclusion; FFprobe metadata; per-file compatibility; dry-run; one deterministic transcode/remux operation; persistent isolated file queue; progress/cancel/retry; output verification; CSV/JSON report.

Maturity: typed trim/audio/resize/crop/pad/subtitle/watermark/proxy/metadata operations, recipe bridge, input-role mapping, dependency pins, safe checkpoints, collision policy and opt-in watch folders.

## 5. Platform support policy

| Runtime | Product role | Planned support boundary |
|---|---|---|
| Windows | Primary desktop | Full desktop workflow subject to installed codec/backend capability |
| Linux | Primary desktop/server | Full desktop/CLI workflow subject to package, permission and codec checks |
| Colab | Primary ephemeral compute | Notebook setup and remote/browser UI; session expiry and ephemeral storage are explicit risks |
| Android/Termux | Constrained companion/runtime | Supported subset only; SAF/storage permissions, MediaCodec variability, thermal limits and background process restrictions must be reported |
| Android browser to remote runtime | Companion UI | UI device and render runtime capabilities are distinct; secure pairing and transport required |

Never promise universal hardware encoding, 4K/60 performance, background execution or OOM prevention. Publish only tested support.

## 6. Prioritization and release strategy

- **P0 Foundation:** safety, portability, project/job persistence, capability/preflight and first usable workflow.
- **P1 Professional core:** basic NLE, batch processing, text/audio/timeline essentials and reliable exports.
- **P2 Advanced:** proxies, deep trim modes, keyframes, nested sequences, multicam, advanced audio/color.
- **P3 Research/specialist:** optical flow, advanced HDR, cloud collaboration, AI-heavy workflows.
- **EXT / AI-OPT / PLATFORM / RESEARCH** remain orthogonal delivery classifications, not priority substitutes.

Do not broaden the MVP to chase feature-count parity. Ship a narrow, reliable XL CLIP vertical slice and a narrow, true multi-track XL EDIT vertical slice before advanced effects.

## 7. Stage roadmap and exit evidence

### Stage 0 — Technical design freeze (WP-0001…WP-0011)
Freeze repository/dependencies, project schema/migrations, time/VFR/audio policy, render graph, preview/render parity, UI/timeline benchmark, runtime adapters, preflight/error/resource/recovery contracts, FFmpeg/legal review and API/extension security.  
**Exit:** ADRs approved; high-risk prototypes/benchmarks recorded; risk register reviewed; test strategy approved; explicit user approval to begin production code.

### Stage 1 — Portable foundation (WP-0101…WP-0108)
Config/logging/errors, SQLite/migrations, storage/runtime adapters, probes, capability evaluator, preflight, resource budgets, isolated worker, recovery and diagnostics.  
**Exit:** test evidence for unsupported CPU/codec/filter, permission denial, low RAM/disk, stale capability data, worker crash and restart recovery.

### Stage 2 — Responsive shell + XL CLIP slice (WP-0201…WP-0207)
Single responsive shell, adaptive EDIT/CLIP switcher, scan/probe/dry-run, deterministic operation, persistent queue, validation/report.  
**Exit:** repeatable desktop batch workflow; mobile can inspect/control only supported operations; source is unchanged.

### Stage 3 — XL EDIT slice (WP-0301…WP-0308)
Project lifecycle, bins, sequence/tracks, timeline basics, preview, undo/redo, autosave and basic export.  
**Exit:** manual multi-track project survives save/reopen and produces verified output with frame/timecode correctness.

### Stage 4 — Professional core (WP-0401…WP-0408)
Pro trims, keyframes, titles/captions, mixer, color/scopes, effects/compositing, proxy/cache and delivery validation.  
**Exit:** functional, quality, parity and platform test matrix passes.

### Stage 5 — Advanced desktop/mobile (WP-0501…WP-0507)
Nested/multicam, stabilization/tracking/optical flow research, advanced audio/color and touch-first mobile pro workflows.  
**Exit:** feature-level capability decision, resource benchmark and tested fallback for every supported runtime.

### Stage 6 — Recipe bridge + CLIP maturity (WP-0601…WP-0605)
Versioned recipe export/import, mapping, variables, dependency pins, robust checkpoints and optional watch folders.  
**Exit:** same recipe yields predictable, verified results across a representative test corpus.

### Stage 7 — Extensions and optional AI (WP-0701…WP-0705)
Typed registry, asset packs, model adapters/packs, optional ASR/captions/VAD/scene/reframe tools and isolation.  
**Exit:** remove all optional AI/extensions and prove core manual edit/render/batch still functions.

### Stage 8 — Story plan and controller integrations (WP-0801…WP-0804)
Structured Story Edit Plan, storyboard review, generated asset provenance, scoped typed API and cloud collaboration feasibility only.  
**Exit:** approved plan becomes editable project; controller cannot bypass user consent, validation, limits or audit.

### Stage 9 — Release hardening (WP-0901…WP-0905)
Windows/Linux package, Colab setup, constrained Termux, accessibility/responsive, codec/license/security/performance/recovery audit and support docs.  
**Exit:** release checklist and published platform matrix backed by reproducible evidence.

## 8. Work package execution protocol

The existing `SEQUENTIAL_ENGINEERING_WORK_PACKAGES.md` is the work-package index. The following rules are binding:

1. Work only on the first unaccepted package in dependency order. Do not implement future packages opportunistically.
2. Split a package into reviewable tasks, but do not run package-level implementation in parallel.
3. Before implementation, publish scope, non-goals, dependencies, design, API/schema changes, platform matrix, resources, security/licensing risks, test plan and rollback note.
4. Implement only after the relevant stage approval. A plan, mock UI, prototype or benchmark is not a shipped feature.
5. Run automated tests plus package-specific manual/reproducibility tests. Record command, environment, version, result and artifact/log references.
6. Review changes for data loss, source overwrite, timebase drift, preview/export mismatch, race conditions, path traversal, permission escalation, secret leakage, resource spikes and license compliance.
7. Update feature catalogue, API/schema docs, user docs, support matrix and decisions as needed.
8. Record evidence and obtain explicit acceptance before marking the package complete or starting the next.
9. On failure, keep the package open, record blocker and remediation; do not silently lower acceptance criteria.
10. Record a recoverable checkpoint on `main`; never create a feature branch for this project workflow.

## 9. Definition of Ready (DoR)

A WP is ready only when:
- Stable WP and feature IDs are mapped.
- Scope, non-goals and dependency IDs are explicit.
- Accepted upstream contracts are available.
- Schema/API compatibility and migration impact are assessed.
- Platforms, backend/codec constraints and operation capability behavior are defined.
- Resource budget and low-resource behavior are specified.
- Security, privacy, licensing and data-loss risks are reviewed.
- UX loading/empty/supported/limited/unsupported/error/recovery states are specified.
- Tests, fixtures, measurable acceptance thresholds and evidence storage are defined.
- Rollback/recovery approach is documented.

## 10. Definition of Done (DoD)

A WP is done only when all applicable items are evidenced:
- Implementation matches approved scope; no unrelated scope creep.
- Unit, integration, regression and failure-path tests pass.
- Cross-platform/runtime claims match actual tested matrix.
- No source overwrite or project corruption in negative/failure tests.
- Performance and resource measurements fit declared budgets or limitations are documented.
- Structured errors and actionable UI states work.
- Logs omit credentials and sensitive local data.
- Docs, examples, migrations and release notes are updated.
- Security/dependency/license scan reviewed; no unresolved critical/high issue without explicit risk acceptance.
- Feature IDs and status are updated with evidence links.
- Reviewer/user accepts the WP and records a checkpoint on `main`.

## 11. Required test strategy

- **Domain/property tests:** rational time arithmetic, frame/timecode conversion, VFR mapping, timeline invariants, project serialization/migration and render graph validation.
- **Golden media tests:** short synthetic CFR/VFR clips, multi-audio, subtitles, rotation, variable dimensions, damaged headers and unsupported codecs. Store expected stream metadata and frame/audio checks.
- **Render parity:** compare preview/export frame timing, visual transforms, subtitle placement, audio sync/loudness and effect parameter semantics for the supported subset.
- **Batch reliability:** recursive scan, symlinks/path traversal, nested output exclusion, collisions, unreadable/zero-byte inputs, one-file failure isolation, retries, cancellation and atomic output.
- **Recovery/chaos:** kill worker, terminate app, simulate disk-full, low RAM, permission revocation, stale probe, Colab session loss and corrupt checkpoint. Validate database consistency and partial-file handling.
- **Responsive/accessibility:** representative viewport sizes, orientation, pointer/touch/keyboard, focus order, screen-reader labels, RTL and Indic script shaping.
- **Security:** path traversal, arbitrary command injection, malicious media/metadata, extension manifest tampering, archive bombs, unsafe symlinks, API auth/scope/rate limiting and secret redaction.
- **Performance:** cold/warm startup, large bin/timeline responsiveness, proxy/thumbnail throughput, memory per stream and queue concurrency on a declared reference machine.
- **Release reproducibility:** clean install, pinned dependencies, SBOM, license notices, checksums and documented rollback.

## 12. Quality gates and release blockers

A stage cannot pass with:
- Any reproducible project corruption, source overwrite or wrong-frame output.
- Any unvalidated output shown as completed.
- Any high/critical security issue unresolved without explicit documented risk acceptance.
- Any dependency/codec/model/asset license unclear for the distribution mode.
- Any unsupported operation silently proceeding.
- Any crash/recovery test losing already committed project/job state.
- Any mobile or platform capability claimed without device/runtime evidence.

Coverage percentages and performance thresholds must be declared per WP before coding, not invented after tests. Establish reference hardware and baseline numbers during WP-0001/WP-0007/WP-0010.

## 13. Risk register (initial)

| Risk | Impact | Mitigation / decision owner gate |
|---|---|---|
| Browser UI cannot meet timeline interaction/performance requirements | High | WP-0007 prototype timeline rendering/input at realistic track/clip scale |
| Preview/render semantic drift | High | WP-0005 typed parity corpus and golden-frame/audio tests |
| VFR and mixed-rate drift | High | WP-0003 rational timestamp policy and test fixtures |
| FFmpeg build/codec patent or redistribution exposure | High | WP-0010 jurisdiction/distribution-specific legal review and build manifest |
| Native decoder/encoder memory spike or OS OOM kill | High | WP-0008/0009 budget, worker isolation, checkpoints, pressure simulation; no prevention guarantee |
| Android storage/background restrictions | High | WP-0006 device/runtime matrix; foreground and remote-runtime fallback |
| Plugin executes untrusted code | High | WP-0011 threat model, least privilege, process isolation and explicit activation |
| Project migration breaks older files | High | WP-0002 schema versioning, migration fixtures and backup/rollback |
| Fonts/subtitles render incorrectly in Indic/RTL languages | Medium/High | shaping/font fallback prototype and locale fixture suite |
| Duplicate or conflicting planning decisions | Medium | one master plan, ADR ownership and main-only sequential commits |
| Cloud collaboration expands cost/privacy scope | Medium | feasibility-only WP-0804; exclude from core until approved |

## 14. Open decisions to close in Stage 0

Each decision must have options, evaluation criteria, evidence, selected option, rejected alternatives, consequences and revisit trigger:
- UI framework and frontend/backend deployment topology.
- Timeline renderer, virtualization strategy and interaction benchmark.
- Project container format, media URI semantics and migration mechanism.
- VFR conform policy and audio clock/sample-rate strategy.
- Preview backend, cache/proxy format and preview/export parity boundary.
- FFmpeg distribution model, build features, licenses and patent review.
- Windows/Linux hardware codec strategy; Android MediaCodec and Termux support.
- Audio engine/mixer and multichannel policy.
- Color pipeline, LUT interpretation, HDR/high-bit-depth boundaries.
- SQLite ownership, project file vs database boundary and concurrent access model.
- API transport/authentication for local, Colab and remote browser modes.
- Extension package format, signing/trust, sandbox/process boundary.
- Colab persistence, secret handling and runtime teardown.
- Reference hardware/media corpus and measurable performance baselines.

## 15. Scope exclusions until separately approved

No autonomous agent; no mandatory AI; no automatic cloud upload; no bundled proprietary stock/music/fonts/templates/models; no unrestricted shell; no silent source overwrite; no cloud collaboration in core MVP; no claim of desktop NLE parity on Android; no calendar promise before WP sizing and risk prototypes.

## 16. Navigation

- Product index: [README.md](README.md)
- Stage roadmap: [ROADMAP.md](ROADMAP.md)
- Work package registry: [SEQUENTIAL_ENGINEERING_WORK_PACKAGES.md](SEQUENTIAL_ENGINEERING_WORK_PACKAGES.md)
- Feature IDs and benchmark: [FEATURE_CATALOGUE_AND_BENCHMARK.md](FEATURE_CATALOGUE_AND_BENCHMARK.md)
- Architecture: [SYSTEM_ARCHITECTURE.md](SYSTEM_ARCHITECTURE.md)
- Decisions: [DECISIONS.md](DECISIONS.md)
- Acceptance: [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md)
- Technical readiness: [TECHNICAL_READINESS_REVIEW.md](TECHNICAL_READINESS_REVIEW.md)
