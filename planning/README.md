# XL-VID — Product & Engineering Plan

**Status:** Comprehensive feature-planning baseline; implementation is staged and gated.

XL-VID is a modular cross-platform video suite with two distinct workspaces:
- **XL EDIT:** professional, frame-accurate multi-track non-linear editor.
- **XL CLIP:** folder-based media processing and batch automation.

Both share a canonical project model, media catalog, typed render graph, job system, capability/preflight services and export pipeline. Core workflows are manual-first and AI-independent; optional small AI tools are user-invoked and reviewable.

## Planning documents
1. [Product vision](PRODUCT_VISION.md)
2. [Workspaces and responsive UI](MODES_AND_UX.md)
3. [System architecture](SYSTEM_ARCHITECTURE.md)
4. [XL CLIP batch plan](XL_CLIP_BATCH_PLAN.md)
5. [XL EDIT manual plan](XL_EDIT_MANUAL_PLAN.md)
6. [Skills and styles](SKILLS_AND_STYLES_PLAN.md)
7. [Extension ecosystem](EXTENSION_ECOSYSTEM_PLAN.md)
8. [Story-to-Video](STORY_TO_VIDEO_PLAN.md)
9. [External controller API](API_AND_FUTURE_CONTROLLER.md)
10. [Professional feature matrix](PROFESSIONAL_FEATURE_MATRIX.md)
11. [Full feature catalogue and benchmark](FEATURE_CATALOGUE_AND_BENCHMARK.md)
12. [Sequential engineering work packages](SEQUENTIAL_ENGINEERING_WORK_PACKAGES.md)
13. [Platform support](PLATFORM_SUPPORT.md)
14. [Mobile resilience and error handling](MOBILE_RESILIENCE_AND_ERROR_HANDLING.md)
15. [Technical readiness review](TECHNICAL_READINESS_REVIEW.md)
16. [Roadmap](ROADMAP.md)
17. [Acceptance criteria](ACCEPTANCE_CRITERIA.md)
18. [Architecture decisions](DECISIONS.md)

## Product invariants
- XL EDIT and XL CLIP remain distinct workspaces.
- XL EDIT keeps video/audio/text/subtitle/graphic tracks independently editable.
- XL CLIP is batch-first with per-file isolation and durable job state.
- One responsive web application adapts to desktop/tablet/mobile; project model and APIs remain shared.
- Feature availability is evaluated per operation, input, backend and runtime.
- Non-destructive, versioned, portable projects; originals are never silently overwritten.
- Core editing/rendering does not require AI. Optional models and extensions are independently managed.
- Windows/Linux/Colab are primary targets; Android/Termux is capability-limited and must report unavailable features honestly.
- Expensive work requires preflight, resource-aware scheduling, checkpoints and restart recovery.
- Premium workflows may be targeted, but proprietary assets, fonts, stock libraries, model weights and licenses must not be copied.

## Feature and delivery governance
The feature catalogue is a long-term product target, not a claim that features already exist. Every feature has a stable ID, priority, dependencies, platform/runtime classification, resource profile, UX states, tests and roadmap work package. Work proceeds sequentially: one package is implemented, tested, documented and accepted before the next begins. Deferred P2/P3 features remain visible in the backlog.

## Implementation gate
Stage 0 technical design and risk decisions must be reviewed and explicitly approved before production implementation. No feature is considered shipped without implementation evidence, tests, documentation and verified platform support.
