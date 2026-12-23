# XL-VID System Architecture

## 1. Architectural shape

Use a layered, modular architecture:

1. **Presentation layer** — separate XL CLIP and XL EDIT interfaces.
2. **Application layer** — use cases, commands, validation, orchestration.
3. **Domain/core layer** — projects, media, timeline, recipes, rendering semantics.
4. **Extension layer** — skills, effects, importers/exporters, optional AI utilities.
5. **Infrastructure layer** — FFmpeg, storage, SQLite, hardware probing, runtime adapters.

The core domain must not import UI frameworks, AI model libraries, Colab-specific modules, or platform-specific paths.

## 2. Major subsystems

- Project and asset manager
- Media probe/import/catalog
- Manual timeline and track model
- Edit Recipe serializer/validator
- Render graph and export engine
- Batch scanner, queue, scheduler, checkpoint and report manager
- Skill registry/loader/validator
- Style and workflow registry/runner
- Command/API layer
- Hardware/resource manager
- Runtime/storage adapters
- Optional AI utility plugins
- Separate UI applications for XL CLIP and XL EDIT

## 3. XL EDIT and XL CLIP relationship

They are two clients of shared application services:
- XL EDIT creates and modifies projects and can publish a reusable Edit Recipe.
- XL CLIP consumes a recipe/profile and creates a Batch Run.
- Both use the same media catalog, skill registry, export profiles, validation rules, and render engine.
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
- Optional utilities and availability requirements.
- Export profile.
- Validation rules and known limitations.

A recipe must be validated before batch execution. If it requires user-specific assets or manual decisions that cannot be mapped, execution must stop for review rather than guess.

## 5. Rendering architecture

Represent edits as an internal render graph/project model. Translate that graph into FFmpeg operations or other registered render backends.

Do not make FFmpeg command strings the canonical project format. This preserves the ability to change render backends and validate edits before rendering.

Prefer FFmpeg/FFprobe for media probing, encoding, muxing, and filter operations. Use PyAV/OpenCV where frame-level processing requires them.

## 6. Batch architecture

Each input file becomes an independently tracked job. A batch run stores:
- Source and output roots.
- Scan mode and filters.
- Recipe/profile ID and immutable version.
- Per-file input fingerprint.
- Resolved input-to-recipe mapping.
- Job state, progress, logs, output paths, and validation results.
- Retry/checkpoint metadata.

Use a persistent job store (SQLite is a reasonable initial choice). Do not rely on in-memory queues for recoverability.

## 7. Plugin boundaries

Skills are registered capabilities with declared inputs, outputs, configuration schema, dependencies, version compatibility, and manual/batch support.

Optional AI utilities are plugins behind the same capability boundary. Core modules must not import or require AI packages. If an AI plugin is missing, core editing and rendering remain available.

Third-party plugin code must not be executed merely because a folder appears. Require manifest validation and explicit enable/approval; consider process isolation and restricted permissions.

## 8. Runtime portability

Runtime adapters provide path/filesystem operations, storage mounts, device discovery, encoder capability checks, temporary directory management, and runtime-specific setup/teardown.

Do not hardcode Colab paths, Drive paths, Windows drive letters, or Linux-specific locations in domain modules.

## 9. Initial technology candidates

- Python package with typed interfaces.
- FFmpeg/FFprobe for media operations.
- Pydantic for data contracts.
- SQLite for local project/job metadata.
- FastAPI for the command API.
- Web UI framework to be selected after UX and deployment review.
- Pytest for tests.
- PySide6 may be considered for a later desktop shell.

These are planning recommendations, not implementation commitments. Validate versions, licensing, and platform compatibility before Phase 1.