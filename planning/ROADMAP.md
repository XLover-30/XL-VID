# XL-VID Product and Engineering Roadmap

**Status:** Feature catalogue and sequential work-package plan prepared. Production implementation is gated on Stage 0 approval. This roadmap defines order and exit criteria, not calendar estimates.

## Stage 0 — Technical design freeze
Use [SEQUENTIAL_ENGINEERING_WORK_PACKAGES.md](SEQUENTIAL_ENGINEERING_WORK_PACKAGES.md) WP-0001 through WP-0011.
- Freeze repository/dependency and packaging strategy.
- Define project/sequence/track/media schema, rational timebase, VFR/audio clock policy and migrations.
- Define typed render graph, preview/render split and parity strategy.
- Benchmark UI framework and timeline rendering/interaction approaches.
- Specify runtime adapters, capability/preflight/error/resource/recovery contracts.
- Review codec/container/filter support and FFmpeg redistribution/licensing.
- Define extension/API security, permissions and data model.
**Exit:** documented architecture decisions, prototypes/benchmarks for high-risk choices, test plan and explicit approval.

## Stage 1 — Portable foundation and diagnostics
WP-0101 to WP-0108: configuration, logs, typed errors, SQLite, runtime/storage adapters, hardware/codec probes, capability evaluator, preflight, resource budgets, worker isolation, recovery and diagnostics UI.
**Exit:** unsupported CPU/codec, denied permission, low disk/RAM and interrupted worker are detected or safely recovered in tests.

## Stage 2 — Responsive shell and XL CLIP vertical slice
WP-0201 to WP-0207: one responsive web shell, desktop/tablet/mobile layouts, XL EDIT/XL CLIP switcher, folder scan, probe, dry-run, first deterministic operation, persistent per-file queue, output validation and reports.
**Exit:** one complete batch workflow on desktop; mobile can inspect and control supported jobs; originals remain safe.

## Stage 3 — XL EDIT core vertical slice
WP-0301 to WP-0308: project save/open, media bins, sequence/track schema, separate video/audio/text/subtitle tracks, frame-accurate timeline tools, preview, undo/redo, autosave/recovery and basic render.
**Exit:** a user can manually create, save, reopen and render a multi-track edit without AI.

## Stage 4 — Professional NLE foundations
WP-0401 to WP-0408: professional trims, keyframes, titles/captions, audio mixer, color/LUT/scopes, transitions/masks/chroma key, proxy/cache, render queue and delivery validation.
**Exit:** core editing tools pass functional, quality and platform tests.

## Stage 5 — Advanced desktop and mobile pro workflows
WP-0501 to WP-0507: nested/compound sequences, multicam, stabilization/tracking/optical flow, advanced audio/color research, mobile touch timeline, speed ramps, keyframes, masks and project handoff.
**Exit:** each feature has an operation-level capability check and a tested fallback or clear unsupported state.

## Stage 6 — Recipe bridge and XL CLIP maturity
WP-0601 to WP-0605: export recipes from EDIT, dependency pinning, role mapping, per-file variables, advanced checkpoints/retry and optional watch folders.
**Exit:** a saved EDIT recipe processes compatible folders repeatably with validated outputs.

## Stage 7 — Extensions and optional AI
WP-0701 to WP-0705: skills, asset packs, model adapters/packs, optional speech/caption/VAD/scene/reframe tasks, isolation and lifecycle.
**Exit:** AI/extensions can be removed without breaking core; every model task is user-invoked and preflighted.

## Stage 8 — Story plans and external integrations
WP-0801 to WP-0804: Story Edit Plan, storyboard review, generated-asset provenance, typed controller API and optional cloud collaboration feasibility.
**Exit:** user-approved plans become editable projects; controllers cannot bypass permissions or validation.

## Stage 9 — Release hardening
WP-0901 to WP-0905: Windows/Linux packaging, Colab setup, constrained Termux support, responsive/accessibility tests, codec/license/security/performance audits, crash/OOM/disk-full/session-loss tests and release docs.
**Exit:** published support matrix matches tested capabilities and recovery evidence.

## Dependency and governance rules
- Feature IDs live in [FEATURE_CATALOGUE_AND_BENCHMARK.md](FEATURE_CATALOGUE_AND_BENCHMARK.md); work package IDs live in [SEQUENTIAL_ENGINEERING_WORK_PACKAGES.md](SEQUENTIAL_ENGINEERING_WORK_PACKAGES.md).
- One package at a time: implement → test → review → document → checkpoint → accept.
- No phase is complete based on mock UI or a successful demo alone.
- Deferred P2/P3 features remain visible and are not silently removed.
- No production code before Stage 0 decisions and explicit approval.
