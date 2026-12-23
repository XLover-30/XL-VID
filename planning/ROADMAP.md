# XL-VID Development Roadmap

**Current status: Planning. No implementation phase is authorized yet.**

The roadmap is dependency-driven. Each phase has an exit gate; later work should not begin until the relevant contracts and tests are accepted.

## Phase 0 — Planning and product decisions
- Confirm XL CLIP and XL EDIT scope and separate UX.
- Confirm edit-to-recipe-to-batch workflow.
- Finalize project, recipe, skill, model adapter/model pack, asset pack, workflow and job data contracts.
- Define extension discovery, installation, update, rollback, trust and compatibility lifecycle.
- Select initial UI framework and deployment model.
- Define supported media formats and minimum runtime targets.
- Review licensing, model/asset distribution and packaging constraints.
**Exit:** planning documents reviewed and approved; unresolved decisions recorded.

## Phase 1 — Foundation
- Python package and configuration system.
- Logging, error model, typed schemas.
- Runtime and storage adapters.
- Media probing/import and project persistence.
- Hardware/encoder capability detection.
- Extension manifest schema, registry and capability discovery (initially for built-in extensions).
**Exit:** create/open/save a portable project; probe supported media on target runtimes; list registered capabilities.

## Phase 2 — XL CLIP batch foundation
- Current-folder and recursive scanner.
- File classification and scan preview.
- Persistent job queue and state machine.
- Output naming/collision policies.
- Checkpoint, retry, resume, cancellation.
- Per-file logs and batch reports.
**Exit:** reliably batch-process a test set with mixed supported media and recover from interruption.

## Phase 3 — Rendering and export foundation
- Internal render graph.
- FFmpeg backend and export profiles.
- Output validation and atomic finalization.
- Resource-aware scheduling.
- Typed render nodes for transitions, effects, fonts and overlays.
**Exit:** deterministic render from a saved processing graph with validation and reproducible settings.

## Phase 4 — XL EDIT manual MVP
- Media library, preview, tracks, clips, trim/split/move.
- Audio controls and basic text overlays.
- Basic transitions/effects and undo/redo.
- Non-destructive project save/load.
**Exit:** user can manually create, save, reopen, and render a simple edit without AI.

## Phase 5 — Recipe bridge
- Save project/sequence as Edit Recipe.
- Fixed vs variable parameter model.
- Input role mapping and recipe validation.
- Skill and asset dependency resolution.
- Send to XL CLIP handoff.
**Exit:** an edit made in XL EDIT can be validated and applied to compatible media in XL CLIP with pinned dependencies.

## Phase 6 — Extension platform and Styles
- Skill interface, registry, manifest validator.
- Folder and UI import flows.
- Extension lifecycle and compatibility manager.
- Built-in deterministic skills.
- Style preset and custom workflow editor.
- Version pinning and dependency validation.
- Safe handling of non-executable asset packs.
**Exit:** install a compatible test skill and asset pack, then run a saved workflow in XL CLIP.

## Phase 7 — Optional model integrations
- Model adapter/provider interface and model pack format.
- On-demand model installation, integrity checks and resource checks.
- First optional integrations: speech recognition/transcription, voice generation, caption generation/suggestions.
- Explicit review/accept workflow for model outputs.
**Exit:** install or remove an optional model pack without affecting core editing or non-AI batch workflows.

## Phase 8 — Web UI polish and API
- Distinct XL CLIP and XL EDIT interfaces.
- Compact workspace switcher.
- Extension/model/asset manager UI.
- FastAPI command surface and capability discovery.
- Job progress/status and API authentication.
- Responsive, accessible UI refinement.
**Exit:** UI and API use the same application services and satisfy UX acceptance criteria.

## Phase 9 — Runtime validation and release preparation
- Colab, Windows, and Linux compatibility tests.
- Packaging, dependency lock, installation docs.
- Performance, storage and memory tests for optional models.
- Security review of plugin, model and filesystem boundaries.
- User documentation and release checklist.
**Exit:** release candidate meets the agreed support matrix.

## Scope control

Do not add autonomous AI editing, prompt-driven creative decisions, or mandatory AI dependencies during these phases. New requests must be classified as core editing, batch, skill, model integration, asset pack, style/workflow, UI, API, or runtime work.
