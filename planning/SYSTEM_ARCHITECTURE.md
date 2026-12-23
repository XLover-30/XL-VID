# XL-VID System Architecture

## 1. Architectural shape

Use a layered, modular architecture:

1. **Presentation layer** — separate XL CLIP and XL EDIT interfaces, plus extension management and storyboard/plan review UI.
2. **Application layer** — use cases, commands, validation, orchestration and approval gates.
3. **Domain/core layer** — projects, media, timeline, recipes, story edit plans, rendering semantics and capability contracts.
4. **Extension layer** — skills, model adapters/model packs, effects, transitions, fonts, animations, templates, importers/exporters and optional AI utilities.
5. **Infrastructure layer** — FFmpeg, storage, SQLite, hardware probing, model runtimes, asset storage, API transport and runtime adapters.

The core domain must not import UI frameworks, AI model libraries, vendor SDKs, Colab-specific modules, or platform-specific paths. External AI controllers are clients of the API, not embedded core dependencies.

## 2. Major subsystems

- Project and asset manager
- Media probe/import/catalog
- Manual timeline and track model
- Story Edit Plan parser/schema validator (structured data only; no LLM required)
- Storyboard/scene/timing/shot mapping services
- Edit Recipe serializer/validator
- Render graph and export engine
- Batch scanner, queue, scheduler, checkpoint and report manager
- Skill registry/loader/validator
- Model and inference-provider registry
- Asset-pack registry (fonts, transitions, effects, animations, templates, overlays, LUTs and audio assets)
- Style and workflow registry/runner
- Extension installer, updater, dependency and compatibility manager
- Hardware/resource manager
- Versioned command/API layer and external-controller authentication/authorization
- Runtime/storage adapters
- Separate XL CLIP and XL EDIT UI applications

## 3. XL EDIT, XL CLIP and Story-to-Video relationship

They are clients/workflows over shared application services:
- XL EDIT creates and modifies projects and can publish a reusable Edit Recipe.
- XL CLIP consumes a recipe/profile and creates a Batch Run.
- Story-to-Video accepts a structured Story Edit Plan from a human or external controller, validates it and creates a normal XL-VID project/timeline/recipe.
- All workflows use the same media catalog, extension registries, export profiles, validation rules and render engine.
- Story-to-Video does not need a separate AI rendering engine.

## 4. Story Edit Plan contract

The canonical input from an external AI/controller must be versioned structured data, not an arbitrary prompt or shell command. It should support:
- Plan ID, schema version, title, language, target platform/aspect ratio and intended duration.
- Story/script source and optional synopsis.
- Ordered scenes with IDs, purpose, narration/dialogue, estimated duration and transition intent.
- Shot/visual instructions and media roles (provided clip, stock/library asset, generated asset, image, animation or placeholder).
- Asset references and selection constraints; no invented local file paths.
- Caption/subtitle text, language, style and timing references.
- Voiceover/narration instructions and optional external audio-generation references.
- Music/audio-bed and sound-effect cues.
- Timeline constraints, pacing, crop/framing, effects, transitions and typography references.
- Required/optional capabilities, skills, models and asset packs.
- Export profile and validation constraints.
- Provenance/controller metadata and user approval state.

The plan is validated against actual XL-VID capabilities and available assets. Unknown required operations, missing media, incompatible aspect ratios or unsatisfied dependencies block execution or require user resolution. Optional steps may be skipped only when an explicit fallback is declared. XL-VID must not fabricate media assets merely because a plan references them.

## 5. Edit Recipe as the bridge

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
- Optional originating Story Edit Plan ID/version.
- Export profile.
- Validation rules and known limitations.

A recipe must be validated before batch execution. Batch runs pin exact recipe, skill, model-adapter and asset-pack versions.

## 6. Rendering architecture

Represent edits as an internal render graph/project model. Translate that graph into FFmpeg operations or other registered render backends.

Do not make FFmpeg command strings the canonical project format. This preserves the ability to change render backends and validate edits before rendering.

Prefer FFmpeg/FFprobe for media probing, encoding, muxing, and filter operations. Use PyAV/OpenCV where frame-level processing requires them. Fonts, transitions and effects should be represented as typed render-graph nodes that resolve stable asset/skill IDs, not hard-coded paths or UI-specific names.

## 7. Batch architecture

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

## 8. Extension architecture and boundaries

Use distinct extension categories with shared lifecycle/metadata conventions:
- **Skill/operation:** a callable capability such as trim, audio normalization, caption creation, transition application or stem separation.
- **Model adapter/provider:** a typed integration to a model runtime/task, such as speech recognition, voice generation or caption generation. The model adapter is separate from the model weights.
- **Model pack:** weights/config/tokenizer/vocabulary and model-specific metadata for a supported adapter/runtime.
- **Asset pack:** non-executable resources such as fonts, transitions, animation presets, overlays, LUTs, templates and sound assets.
- **Workflow/style:** a declarative, versioned composition of skills, parameters and asset references.
- **Backend/IO extension:** render, import or export integration behind a documented interface.

External AI controllers are not model packs or skills inside the core. They connect through the external-controller API and may run elsewhere.

## 9. Model lifecycle and resource management

- Core ships without mandatory AI frameworks or model weights.
- Users can install or remove model packs independently from the app and from other model packs.
- Models are loaded on demand, with explicit user action/configuration; no silent large downloads.
- External hosted inference must be an explicitly configured provider.
- Detect CPU, RAM, GPU, VRAM and runtime availability before execution.
- Model inference capability and hardware video-encoding capability are detected separately.
- Missing/incompatible model packs disable only the dependent operation.

## 10. External controller boundary

A compatible controller such as Excel Prime, ChatGPT or another AI/application:
1. Authenticates to XL-VID.
2. Reads API/schema version and runtime capability catalog.
3. Reads available media, skills, assets and export profiles within authorized roots.
4. Submits a Story Edit Plan or individual deterministic commands.
5. Receives validation errors, missing-dependency reports and preview references.
6. Requests user approval at configured gates.
7. Starts render/batch jobs and monitors status.
8. Retrieves output metadata and reports.

The API must expose narrow, typed operations. Never expose arbitrary Python/shell execution or unrestricted filesystem access. The controller may plan; XL-VID validates and executes only supported operations.

## 11. Runtime portability

Runtime adapters provide path/filesystem operations, storage mounts, device discovery, encoder capability checks, temporary directory management, model/asset storage locations and runtime-specific setup/teardown.

Do not hardcode Colab paths, Drive paths, Windows drive letters, or Linux-specific locations in domain modules.

## 12. Initial technology candidates

- Python package with typed interfaces.
- FFmpeg/FFprobe for media operations.
- Pydantic for data contracts and manifest/Story Edit Plan validation.
- SQLite for local project/job/extension metadata.
- FastAPI for the command API.
- Web UI framework to be selected after UX and deployment review.
- Pytest for tests.

These are planning recommendations, not implementation commitments. Validate versions, licensing, and platform compatibility before Phase 1.
