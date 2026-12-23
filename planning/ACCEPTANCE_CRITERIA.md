# XL-VID Acceptance Criteria

These criteria define observable behavior. Detailed test cases will be added during implementation planning.

## Product modes
- [ ] Application launch presents a compact XL CLIP / XL EDIT switcher.
- [ ] XL CLIP and XL EDIT have distinct, purpose-built interfaces.
- [ ] Switching modes preserves context and warns before abandoning unsaved changes.
- [ ] XL EDIT remains usable with all AI utilities unavailable.

## XL EDIT
- [ ] User can import media, edit manually on a multi-track timeline, save, reopen, and render.
- [ ] Original source files are not modified by ordinary editing.
- [ ] Undo/redo covers supported editing operations.
- [ ] User can save a project/sequence as a versioned Edit Recipe.
- [ ] Recipe validation identifies missing or source-specific media references.
- [ ] Send to XL CLIP transfers the selected recipe and mapping context.

## XL CLIP
- [ ] Current-folder and recursive scanning are both supported.
- [ ] User can preview scan results before running.
- [ ] Audio/video types are classified and routed to compatible processing paths.
- [ ] User can select a saved profile/recipe without opening XL EDIT.
- [ ] A recipe from XL EDIT can be selected and applied to compatible files.
- [ ] Per-file job state, progress, logs, retry, skip, and cancellation are available.
- [ ] One file failure does not stop other jobs by default.
- [ ] Resume and skip-existing behavior use persisted job/input/recipe identity.
- [ ] Outputs are validated and a batch report is produced.

## Extension ecosystem
- [ ] Extension registry discovers built-in and imported extensions without auto-activating third-party executable code.
- [ ] Folder-based and UI-based import/install are supported.
- [ ] Skills, model adapters, model packs and non-executable asset packs have distinct validated manifests/contracts.
- [ ] User can install, enable, disable, update, rollback and uninstall compatible extensions.
- [ ] A new compatible skill can be installed without changing core source modules.
- [ ] A model pack can be installed/removed independently of the core app and adapter code.
- [ ] Asset packs can add fonts, transitions, effects, animations, overlays or templates without core code changes where supported by existing render nodes.
- [ ] Model/asset installation displays source, version, size, license, checksum/integrity and compatibility information.
- [ ] Missing optional models/assets disable only dependent operations and provide actionable messages.
- [ ] Model loading is on demand; no silent model downloads.
- [ ] CPU/GPU/RAM/VRAM requirements are checked before model execution.
- [ ] Model-generated content is reviewable and does not silently modify the timeline.
- [ ] Recipe/workflow/batch records pin exact extension and asset versions.
- [ ] Removing an extension does not delete user projects or recipes; missing dependencies are reported.
- [ ] Third-party executable code requires explicit approval and appropriate isolation.

## Architecture and portability
- [ ] Core domain modules have no mandatory AI framework or model-weight dependency.
- [ ] Core modules do not hardcode Colab or OS-specific paths.
- [ ] Project, recipe, manifest and workflow formats are versioned.
- [ ] API and UI delegate to shared application services.
- [ ] Hardware encoding capability is detected separately from AI inference capability.
- [ ] Job state survives supported process/runtime restarts.
- [ ] Asset packs are handled as data and are not permitted to execute scripts.

## Quality
- [ ] UI has clear loading, empty, validation, running, paused, failed, and completed states.
- [ ] Destructive overwrite operations require an explicit policy or confirmation.
- [ ] Logs and reports expose actionable error categories.
- [ ] Supported formats, runtime limitations, licenses and optional dependencies are documented.
