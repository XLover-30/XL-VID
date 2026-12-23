# XL-VID Development Roadmap

**Current status: Planning. No implementation phase is authorized yet.**

The roadmap is dependency-driven. Each phase has an exit gate; later work should not begin until the relevant contracts and tests are accepted.

## Phase 0 — Planning and product decisions
- Confirm XL CLIP and XL EDIT scope and separate UX.
- Confirm edit-to-recipe-to-batch workflow.
- Define Story Edit Plan schema and Story-to-Video review/approval flow.
- Finalize external-controller API, authentication, permissions and capability discovery.
- Finalize project, recipe, skill, model adapter/model pack, asset pack, workflow and job data contracts.
- Define extension discovery, installation, update, rollback, trust and compatibility lifecycle.
- Select initial UI framework and deployment model.
- Review licensing, model/asset distribution and packaging constraints.
**Exit:** planning documents reviewed and approved; unresolved decisions recorded.

## Phase 1 — Foundation
- Python package and configuration system.
- Logging, error model, typed schemas.
- Runtime and storage adapters.
- Media probing/import and project persistence.
- Hardware/encoder capability detection.
- Extension manifest schema, registry and capability discovery.
- Versioned API foundation and capability endpoint.
**Exit:** create/open/save a portable project; probe supported media; API client can discover registered capabilities.

## Phase 2 — XL CLIP batch foundation
- Current-folder and recursive scanner.
- File classification and scan preview.
- Persistent job queue and state machine.
- Output naming/collision policies.
- Checkpoint, retry, resume, cancellation.
- Per-file logs and batch reports.
**Exit:** reliably batch-process a test set and recover from interruption.

## Phase 3 — Rendering and export foundation
- Internal render graph.
- FFmpeg backend and export profiles.
- Output validation and atomic finalization.
- Resource-aware scheduling.
- Typed render nodes for transitions, effects, fonts and overlays.
**Exit:** deterministic render from a saved processing graph.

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
**Exit:** a manual edit can be validated and applied to compatible media with pinned dependencies.

## Phase 6 — Extension platform and Styles
- Skill interface, registry, manifest validator.
- Folder and UI import flows.
- Extension lifecycle and compatibility manager.
- Built-in deterministic skills.
- Style preset and custom workflow editor.
- Version pinning and dependency validation.
- Safe handling of non-executable asset packs.
**Exit:** install a compatible test skill and asset pack, then run a saved workflow.

## Phase 7 — External Controller and Story-to-Video
- Publish Story Edit Plan JSON schema and API/OpenAPI contract.
- Capability discovery and controller authentication/permissions.
- Story plan validation, storyboard/scene list and timeline preview.
- Convert approved plans into ordinary XL-VID project/timeline/render graph.
- Render, job monitoring, output retrieval and save-as-recipe flow.
- Reference client/SDK for external controllers; validate with a mock controller first.
**Exit:** a separate controller can submit a script-derived structured plan, preview it, obtain approval and render a video without any AI model bundled in XL-VID.

## Phase 8 — Optional model integrations
- Model adapter/provider interface and model pack format.
- On-demand model installation, integrity checks and resource checks.
- Optional speech recognition/transcription, voice generation and caption generation.
- Explicit review/accept workflow for model outputs.
**Exit:** optional model packs can be installed/removed without affecting core editing or non-AI workflows.

## Phase 9 — Web UI polish and runtime validation
- Distinct XL CLIP and XL EDIT interfaces.
- Compact workspace switcher and Storyboard/Plan Review UI.
- Extension/model/asset manager UI.
- Colab, Windows, and Linux compatibility tests.
- Packaging, dependency lock, installation docs.
- Performance, storage and memory tests.
- Security review of plugin, controller and filesystem boundaries.
**Exit:** release candidate meets the agreed support matrix.

## Scope control

Do not add autonomous AI editing, prompt-driven creative decisions inside the core, or mandatory AI dependencies. New work must be classified as core editing, batch, story-plan/API, external controller, skill, model integration, asset pack, style/workflow, UI, or runtime work.
