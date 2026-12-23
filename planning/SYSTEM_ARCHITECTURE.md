# XL-VID System Architecture

## 1. Architectural shape

Use a layered, modular architecture:

1. **Presentation layer** — separate XL CLIP and XL EDIT interfaces, plus extension management UI.
2. **Application layer** — use cases, commands, validation, orchestration.
3. **Domain/core layer** — projects, media, timeline, recipes, rendering semantics, capability contracts.
4. **Extension layer** — skills, model adapters/model packs, effects, transitions, fonts, animations, templates, importers/exporters and optional AI utilities.
5. **Infrastructure layer** — FFmpeg, storage, SQLite, hardware probing, model runtimes, asset storage and runtime adapters.

The core domain must not import UI frameworks, AI model libraries, Colab-specific modules, or platform-specific paths. Extensions depend on documented contracts; core must not depend on a specific extension implementation.

## 2. Major subsystems

- Project and asset manager
- Media probe/import/catalog
- Manual timeline and track model
- Edit Recipe serializer/validator
- Render graph and export engine
- Batch scanner, queue, scheduler, checkpoint and report manager
- Skill registry/loader/validator
- Model and inference-provider registry
- Asset-pack registry (fonts, transitions, effects, animations, templates, overlays, LUTs and audio assets)
- Style and workflow registry/runner
- Extension installer, updater, dependency and compatibility manager
- Hardware/resource manager
- Command/API layer
- Runtime/storage adapters
- Separate XL CLIP and XL EDIT UI applications

## 3. XL EDIT and XL CLIP relationship

They are two clients of shared application services:
- XL EDIT creates and modifies projects and can publish a reusable Edit Recipe.
- XL CLIP consumes a recipe/profile and creates a Batch Run.
- Both use the same media catalog, extension registries, export profiles, validation rules, and render engine.
- XL CLIP does not embed the full timeline editor.
- XL EDIT does not need to run a batch to save a project.

## 4. Edit Recipe as the bridge

An Edit Recipe is a versioned, declarative description of reusable operations. It is not merely a screenshot or a copy of a project.

It should include:
- Recipe ID, name, version, authoring app version.
- Required input media types and constraints.
- Timeline/operation graph.
- Fixed parameters.
- Per-input variables and mapping rules.
- Required skills and compatible versions.
- Required asset-pack references (stable asset IDs and versions).
- Optional model-backed operations and availability requirements.
- Export profile.
- Validation rules and known limitations.

A recipe must be validated before batch execution. If it requires user-specific assets or manual decisions that cannot be mapped, execution must stop for review rather than guess. Batch runs pin exact recipe, skill, model-adapter and asset-pack versions.

## 5. Rendering architecture

Represent edits as an internal render graph/project model. Translate that graph into FFmpeg operations or other registered render backends.

Do not make FFmpeg command strings the canonical project format. This preserves the ability to change render backends and validate edits before rendering.

Prefer FFmpeg/FFprobe for media probing, encoding, muxing, and filter operations. Use PyAV/OpenCV where frame-level processing requires them. Fonts, transitions and effects should be represented as typed render-graph nodes that resolve stable asset/skill IDs, not hard-coded paths or UI-specific names.

## 6. Batch architecture

Each input file becomes an independently tracked job. A batch run stores:
- Source and output roots.
- Scan mode and filters.
- Recipe/profile ID and immutable version.
- Per-file input fingerprint.
- Resolved input-to-recipe mapping.
- Resolved extension IDs and exact versions, including assets and model adapters.
- Job state, progress, logs, output paths, and validation results.
- Retry/checkpoint metadata.

Use a persistent job store (SQLite is a reasonable initial choice). Do not rely on in-memory queues for recoverability.

## 7. Extension architecture and boundaries

Use distinct extension categories with shared lifecycle/metadata conventions:
- **Skill/operation:** a callable capability such as trim, audio normalization, caption creation, transition application or stem separation.
- **Model adapter/provider:** a typed integration to a model runtime/task, such as speech recognition, voice generation or caption generation. The model adapter is separate from the model weights.
- **Model pack:** weights/config/tokenizer/vocabulary and model-specific metadata for a supported adapter/runtime.
- **Asset pack:** non-executable resources such as fonts, transitions, animation presets, overlays, LUTs, templates and sound assets.
- **Workflow/style:** a declarative, versioned composition of skills, parameters and asset references.
- **Backend/IO extension:** render, import or export integration behind a documented interface.

Extensions are discovered through manifests and registries. Discovery is not activation. Validate schema, identity, version, compatibility, dependencies, license and integrity before enabling. Asset packs must be treated as data, not executable code. Executable extensions require explicit approval and stronger isolation/permission controls.

## 8. Model lifecycle and resource management

- Core ships without mandatory AI frameworks or model weights.
- Users can install or remove model packs independently from the app and from other model packs.
- A model adapter declares supported tasks, model formats/runtimes, input/output schemas, dependency requirements and resource estimates.
- A model pack declares adapter compatibility, version, checksum, license, storage size and hardware requirements.
- Models are loaded on demand, with explicit user action/configuration; no silent large downloads.
- Support local/offline model files where the adapter permits; external hosted inference must be an explicitly configured provider.
- Detect CPU, RAM, GPU, VRAM and runtime availability before execution; provide capability warnings and configurable resource limits.
- Model inference capability and hardware video-encoding capability are detected separately.
- Missing/incompatible model packs disable only the dependent operation and provide a clear remediation path.

## 9. Runtime portability

Runtime adapters provide path/filesystem operations, storage mounts, device discovery, encoder capability checks, temporary directory management, model/asset storage locations and runtime-specific setup/teardown.

Do not hardcode Colab paths, Drive paths, Windows drive letters, or Linux-specific locations in domain modules.

## 10. Initial technology candidates

- Python package with typed interfaces.
- FFmpeg/FFprobe for media operations.
- Pydantic for data contracts and manifest validation.
- SQLite for local project/job/extension metadata.
- FastAPI for the command API.
- Web UI framework to be selected after UX and deployment review.
- Pytest for tests.
- PySide6 may be considered for a later desktop shell.

These are planning recommendations, not implementation commitments. Validate versions, licensing, and platform compatibility before Phase 1.
