# XL-VID Product and Engineering Roadmap

**Status: Planning baseline. No implementation has started or been authorized.** Delivery is dependency-ordered. Each phase requires design review, tests, documentation and acceptance sign-off.

## Phase 0 — Technical contracts and risk closure
- Finalize project/timeline/timebase schema, media references, typed render graph, recipe and Story Edit Plan.
- Specify capability snapshot, per-operation capability matrix, structured error taxonomy, preflight result contract and resource budgets.
- Decide UI framework, responsive layout strategy, timeline interaction/rendering approach, preview engine and audio engine.
- Define storage/process/runtime adapters, supported codec/licensing matrix, extension manifests, API schemas, security and recovery contracts.
- Create architecture decision records for unresolved choices; publish test strategy and feature/platform matrix.
**Exit gate:** architecture decisions are resolved or explicitly deferred; schema/API contracts and failure/recovery behavior are review-approved. No coding before this gate.

## Phase 1 — Portable foundation and diagnostics
- Repository/package structure, configuration, logging, typed errors, SQLite persistence and schema migrations.
- Windows/Linux/Colab/Termux runtime adapters and capability probes.
- Runtime diagnostics screen and capability API; structured preflight evaluator with simulated capability fixtures.
- Resource budget policy, job-state persistence, atomic file helpers and restart recovery skeleton.
**Exit gate:** supported/limited/unsupported/unknown capabilities are accurately reported; preflight blocks incompatible operations with actionable reasons; restart restores safe job state.

## Phase 2 — Responsive web shell and XL CLIP vertical slice
- Single responsive web app with desktop/tablet/mobile layout and XL EDIT/XL CLIP switcher.
- XL CLIP scan/probe/dry-run, one deterministic operation, persistent per-file queue, progress, cancel, output verification and report.
- Admission control, bounded concurrency, memory/disk pressure handling, checkpoint/resume and per-file failure isolation.
**Exit gate:** same workflow works on desktop and mobile layouts where runtime permits; unsupported device operations are blocked before start; pressure does not corrupt source/project data.

## Phase 3 — XL EDIT core timeline vertical slice
- Media ingest/bins, source/program preview and proxy strategy.
- Canonical sequence with rational timebase; independent video/audio/text/subtitle tracks.
- Frame-accurate select/move/trim/split, undo/redo, save/open, autosave/recovery and basic render.
- Responsive mobile review/basic edit views; full timeline editing desktop-first.
**Exit gate:** manually create, save, reopen and render a multi-track project without AI, with stable frame/timecode behavior.

## Phase 4 — Professional editing and media pipeline depth
- Advanced trim modes, nested sequences, grouping, multicam/sync, proxies/cache, markers and keyboard customization.
- Keyframe curves, compositing/masks/keying, stabilization/tracking only where backends support them.
- Color controls/scopes/LUT workflow and expanded audio mixer/effects.
- Render queue, delivery presets, metadata, output validation and project migration.
**Exit gate:** every feature has a verified backend/platform classification and automated/manual acceptance tests.

## Phase 5 — Recipe bridge and mature batch processing
- Publish XL EDIT sequences as versioned recipes with fixed/variable parameters and role mapping.
- Validate dependencies, map input media and send recipes to XL CLIP.
- Mature retries/checkpoints, skip/replace policies, resource-aware concurrency and reports.
**Exit gate:** compatible recipe applies repeatably to a media folder with pinned dependencies and per-file recovery.

## Phase 6 — Extensions and optional AI
- Skill/operation, backend, asset-pack and model-pack contracts; extension manager and isolation.
- Optional user-invoked speech-to-text, VAD/silence/scene detection, subtitle alignment and smart reframing where hardware permits.
- On-demand model loading, resource budgets and graceful release under pressure.
**Exit gate:** removing models/extensions does not break core workflows; unsupported AI tasks fail preflight with a clear explanation.

## Phase 7 — Story-to-Video and external controller API
- Versioned Story Edit Plan, storyboard/timeline preview and approval.
- Typed project/timeline/batch/render API, scopes, audit, reference SDK and mock controller tests.
**Exit gate:** user-approved structured plans create editable projects and render through normal engine services.

## Phase 8 — Cross-platform hardening and release
- Windows/Linux packaging, Colab setup, Termux constrained support and responsive browser verification.
- Device/runtime test matrix, codec/licensing review, performance/security regression, recovery and accessibility tests.
- Documentation, support tiers, release notes and migration policy.
**Exit gate:** published support matrix is evidence-backed; no unsupported feature is advertised as available.

## Workstream dependency rules
- Project/timebase/render contracts precede editor implementation.
- Capability/preflight/resource safety precedes heavy batch/render/model execution.
- Responsive shell precedes detailed workspace UI.
- XL EDIT core precedes recipe-to-batch bridge.
- Core deterministic workflows precede optional AI and controller integrations.

## Release governance
No production implementation begins until Phase 0 is reviewed and explicitly approved. Roadmap phase exits require evidence, not visual demos alone.
