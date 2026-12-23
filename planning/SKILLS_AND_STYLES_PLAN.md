# Skills, Plugins, and Editing Styles Plan

## 1. Distinction

A **Skill** is one registered capability or operation (trim, normalize audio, apply a transition, separate audio stems, or generate a caption suggestion).

An **Editing Style / Workflow** is a saved, ordered configuration of skills and parameters. It can be selected directly in XL CLIP or authored through XL EDIT and the Style Manager.

## 2. Skill contract

Each skill declares:
- Stable ID and semantic version.
- Name, description, category, and provider.
- Input/output schemas.
- Configuration schema and defaults.
- Supported media types.
- Manual and batch compatibility.
- Required dependencies and capability requirements.
- Deterministic/reproducible behavior where applicable.
- Cancellation/progress/logging support.
- License and security metadata.

The skill interface exposes validation, execution, metadata, and capability discovery. Long-running tasks report progress and support cancellation where safe.

## 3. Installation paths

Support both:
- **Folder-based discovery/import** from a configured plugin directory.
- **UI-based import/install** from a local folder or packaged archive.

Discovery is not activation. Validate manifest, version, entry point, dependency declarations, and compatibility. Require explicit user approval before enabling third-party executable code.

## 4. Built-in vs optional AI skills

Built-in deterministic editing operations belong to the core/built-in skill set. AI-powered utilities remain optional plugins and may require separate model downloads, GPU/CPU resources, or external credentials.

The core package must not import AI frameworks as mandatory dependencies. A missing AI plugin must not block manual editing, ordinary rendering, or non-AI batch workflows.

## 5. Editing Style / Workflow format

A style is a versioned declarative graph or ordered step list. It references skills by stable ID and version range, with validated configuration.

Support built-in presets, user-created workflows, import/export, duplicate/version, enable/disable individual steps, reorder steps where dependencies allow, validate compatibility, and pin exact workflow version for a batch.

## 6. Workflow execution

The workflow runner executes declared steps; it does not invent steps or make creative decisions. It validates dependency ordering, input/output compatibility, required assets, and resource requirements before starting.

Manual-required steps are marked as such. XL CLIP must stop and request required input rather than guess.

## 7. Extension safety

Treat third-party plugins as executable code:
- Explicit trust/approval.
- Dependency isolation.
- Permission boundaries.
- Timeouts and cancellation.
- Clear logs and error reporting.
- Disable/uninstall/rollback.
- Compatibility tests and signing/checksum support as future hardening.

A plugin manifest is metadata, not a security sandbox. Strong isolation requires process/container-level controls.