# XL-VID Extension Ecosystem Plan

## 1. Goal

XL-VID must be an extensible editing platform, not a closed application whose feature set can grow only through core releases. New capabilities should be installable as compatible extensions or content packs without rewriting core modules.

Examples include:
- Speech recognition/transcription using a Whisper-compatible model.
- Voice generation/text-to-speech.
- Caption/subtitle generation and suggestions.
- Audio stem separation.
- Custom fonts and font families.
- Transitions, visual effects, small animation presets and motion-graphics assets.
- Titles, lower thirds, overlays, LUTs, templates and sound-effect packs.
- Future importers, exporters and render backends.

These examples are capability targets, not a commitment to bundle or support every model/effect in the first release.

## 2. Extension categories

| Category | Contains | Example |
|---|---|---|
| Skill / operation | Executable, typed operation | Normalize audio, apply transition, create captions |
| Model adapter | Code implementing a task-specific model interface | Speech-to-text adapter, TTS adapter |
| Model pack | Model weights and required model-side files | ASR model, voice model |
| Asset pack | Non-executable creative resources | Fonts, transitions, animation presets, overlays |
| Style / workflow | Declarative composition of operations and assets | Subtitle style, short-form edit workflow |
| Backend / IO extension | Registered rendering or media IO integration | Additional exporter or renderer |

A model adapter and model pack are separate: one adapter can support several compatible model packs. Asset packs are data, not plugins that execute arbitrary code. If an effect needs processing logic, that logic is supplied by a separately registered skill.

## 3. Common manifest and compatibility rules

Every installable extension must have a validated manifest containing, as applicable:
- Stable extension ID, display name, category, publisher and semantic version.
- Description, entry point (executable extensions only) and declared capabilities.
- XL-VID API/contract compatibility range.
- Dependencies and optional dependencies.
- Supported operating systems/runtimes and media types.
- File inventory, sizes and cryptographic checksums.
- License, attribution and source/origin.
- Required permissions and resource requirements.
- Installation, configuration and removal metadata.

The manifest schema is versioned. Unknown required fields or incompatible contract versions must fail validation safely. Never infer compatibility from a folder name.

## 4. Install and manage extensions

Provide both installation paths:
1. **Folder import/discovery:** scan a user-configured extension directory.
2. **UI import/install:** select a local folder or supported package/archive, inspect metadata and install.

A future online catalog may be added later; it is not required for the first release.

The lifecycle should support inspect → validate → install → enable → configure → update → rollback → disable/uninstall. Discovery must never automatically execute or activate code. Before install, show category, publisher/source, version, size, license, compatibility, dependencies and required permissions. Ask for explicit approval before activating executable third-party code or downloading large model/asset files.

Uninstalling an extension must not delete projects, recipes or user-created workflows. Instead, mark dependencies as missing and explain which operations are unavailable.

## 5. Model installation and execution

Model weights must not be mandatory dependencies of XL-VID core.

- Install model adapter code and model weights separately.
- Support multiple model packs per adapter when technically compatible.
- Store model files in an application-managed configurable location, not inside project folders by default.
- Show model size, source, license, checksum and runtime requirements before download/import.
- Verify checksums and available storage before activation.
- Load models on demand and release resources when no longer needed.
- Provide CPU/GPU execution choices where supported and configurable memory/concurrency limits.
- Support local/offline model packs where the adapter permits.
- External hosted inference must be explicitly configured and disclose its credential/network requirements.
- Do not silently download or update models.

A missing model pack must disable only the operation that needs it. For example, absence of a transcription model must not prevent ordinary editing, rendering, or batch operations that do not use transcription.

## 6. Asset packs

Asset packs can add content without modifying the core:
- Fonts and font families.
- Transition and effect presets.
- Small animation and motion-graphics presets.
- Title, subtitle and lower-third templates.
- Overlays, stickers, LUTs, textures and sound effects.

Assets are referenced by stable IDs and pack versions, not fragile absolute file paths. XL-VID should manage font registration through runtime adapters and must not silently copy fonts into system directories. The UI should preview assets and display license/attribution information. If an asset is removed, existing projects retain the reference and show a missing-asset warning with relink/replacement options.

The renderer must expose a documented set of typed capabilities. An asset pack can add content supported by those capabilities; genuinely new executable effect logic requires a skill extension or a core renderer capability addition.

## 7. Workflow, recipe and batch integration

A workflow can combine built-in operations, installed skills, model-backed operations and asset-pack references. Before use, validate that every dependency exists and is compatible.

- Recipes declare required and optional extensions.
- Optional steps may be skipped only if the workflow explicitly defines a safe fallback.
- Required missing dependencies block execution with an actionable explanation.
- Batch runs pin exact versions of recipes, skills, adapters, model packs and asset packs.
- Updating an installed extension must not silently change an existing project or running batch.
- Model-generated captions, transcripts or voice assets are reviewable outputs; user confirmation is required before they alter the edit.

## 8. Security and trust

- Treat executable third-party skills/adapters as untrusted code.
- Require explicit user approval and declared permissions.
- Prefer process isolation with restricted filesystem/network access; a manifest alone is not a sandbox.
- Validate archives against path traversal and unsafe file types.
- Never execute scripts embedded in asset packs.
- Verify checksums and retain source/license metadata.
- Provide disable, rollback and uninstall controls.
- Keep audit records for extension activation and model/asset installation.

The exact isolation technology and trust/signing policy remain open technical decisions.

## 9. First-release scope recommendation

Build the extension architecture before building a large extension catalog.

Initial platform scope:
1. Versioned manifest schema and extension registry.
2. Local folder and UI import.
3. Built-in skill registration through the same capability contract.
4. Non-executable asset-pack support for a small set of renderer-supported resources.
5. Model adapter interface and one optional model integration only after resource/runtime checks exist.
6. Extension manager UI with inspect, install, enable/disable and uninstall.

A curated online marketplace, automatic model discovery, remote execution service and unrestricted third-party plugin ecosystem are later possibilities, not first-release requirements.

## 10. Acceptance tests

- Add a test skill package without editing core source; registry discovers and validates it.
- Add a compatible asset pack; the relevant font/effect/transition appears in the editor.
- Import a model adapter and a compatible model pack separately; the declared task becomes available.
- Remove the model pack; unrelated editing and rendering continue to work.
- Attempt to install an incompatible or checksum-invalid package; installation is rejected with a clear reason.
- Discover an executable plugin; no code runs before explicit approval.
- Remove an asset pack used by a saved project; project remains readable and reports the missing asset.
- Run a recipe and confirm the batch records exact extension versions.
