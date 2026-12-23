# Skills, Plugins, and Editing Styles Plan

## 1. Distinction

A **Skill** is one registered capability or operation (trim, normalize audio, apply a transition, separate audio stems, transcribe speech, or generate a caption suggestion).

An **Editing Style / Workflow** is a saved, ordered configuration of skills, parameters and asset references. It can be selected directly in XL CLIP or authored through XL EDIT and the Style Manager.

A **Model Adapter** connects a task-specific model implementation to a supported runtime. A **Model Pack** supplies compatible weights and related model files. An **Asset Pack** supplies non-executable creative resources such as fonts, transitions, animations, overlays, LUTs, templates or sound assets. These are separate extension types; do not treat every downloadable resource as executable plugin code.

## 2. Skill contract

Each skill declares:
- Stable ID and semantic version.
- Name, description, category, provider.
- Input/output schemas.
- Configuration schema and defaults.
- Supported media types.
- Manual and batch compatibility.
- Required dependencies, extension IDs and capability requirements.
- Deterministic/reproducible behavior where applicable.
- Cancellation/progress/logging support.
- License and security metadata.

The skill interface exposes validation, execution, metadata, and capability discovery. Long-running tasks report progress and support cancellation where safe.

## 3. Model adapter and model pack contracts

A model adapter declares:
- Stable ID/version and provider.
- Supported task(s), such as ASR/transcription, text-to-speech/voice generation, caption suggestion or audio separation.
- Typed input/output schemas and configuration schema.
- Supported model formats and inference runtimes.
- CPU/GPU/VRAM/RAM requirements and concurrency guidance.
- Dependency, platform and license constraints.
- Progress, cancellation, error and deterministic-mode behavior where available.

A model pack declares:
- Stable model ID/version and compatible adapter versions.
- Model files, tokenizer/vocabulary/config assets as applicable.
- Download/source metadata, file sizes and checksums.
- License and attribution requirements.
- Supported languages/tasks and hardware requirements where known.
- Optional quantized variants and offline availability.

Keep model weights separate from the adapter code and from the core application. One adapter may support multiple model packs; model weights must not be bundled into the core installation by default.

## 4. Asset pack contract

Asset packs are data-first and should not require executable plugin code. They may contain:
- Fonts and font families.
- Transition/effect presets and animation presets.
- Motion graphics, title/lower-third templates, overlays and stickers.
- LUTs, textures, sound effects and reusable media assets.

Each pack declares stable IDs, version, asset type, supported application/renderer versions, file inventory, preview metadata, license/attribution, checksums and optional dependencies. Font installation/registration must be managed by the app/runtime adapter rather than modifying system font folders without consent. Effects/transitions that require executable processing logic must reference a separately installed compatible skill.

## 5. Installation paths and lifecycle

Support both:
- **Folder-based discovery/import** from configured extension directories.
- **UI-based import/install** from a local folder or packaged archive.
- Optional future catalog/marketplace installation, only after trust, licensing and update policies are defined.

Lifecycle actions: inspect, validate, install, enable/disable, update, rollback and uninstall. Preserve user projects and recipes when an extension is removed; report any now-missing dependencies. Discovery is not activation. Validate manifest, version, entry point, dependency declarations, checksums and compatibility. Require explicit user approval before enabling third-party executable code. Asset/model downloads require clear size, source, license and storage information before installation.

## 6. Built-in vs optional AI skills

Built-in deterministic editing operations belong to the core/built-in skill set. AI-powered utilities remain optional plugins and may require separate model downloads, GPU/CPU resources, or external credentials.

Examples of optional utilities:
- Whisper-compatible speech recognition/transcription.
- Text-to-speech and voice generation.
- Caption/subtitle generation or suggestions.
- Lyrics/transcription assistance.
- Audio stem separation.

The core package must not import AI frameworks as mandatory dependencies. A missing AI plugin or model pack must not block manual editing, ordinary rendering, or non-AI batch workflows. Model outputs must be reviewable and accepted by the user before they change project/timeline content.

## 7. Editing Style / Workflow format

A style is a versioned declarative graph or ordered step list. It references skills by stable ID and version range, model adapters/model packs where needed, and asset IDs by stable ID/version, with validated configuration.

Support built-in presets, user-created workflows, import/export, duplicate/version, enable/disable individual steps, reorder steps where dependencies allow, validate compatibility, and pin exact workflow/extension versions for a batch.

## 8. Workflow execution

The workflow runner executes declared steps; it does not invent steps or make creative decisions. It validates dependency ordering, input/output compatibility, required assets, model availability and resource requirements before starting.

Manual-required steps are marked as such. XL CLIP must stop and request required input rather than guess.

## 9. Extension safety

Treat third-party executable plugins as untrusted code:
- Explicit trust/approval.
- Dependency isolation.
- Permission boundaries.
- Timeouts and cancellation.
- Clear logs and error reporting.
- Disable/uninstall/rollback.
- Compatibility tests and signing/checksum support as future hardening.

A plugin manifest is metadata, not a security sandbox. Strong isolation requires process/container-level controls. Non-executable asset packs should be parsed and validated as data and must not be allowed to execute scripts.
