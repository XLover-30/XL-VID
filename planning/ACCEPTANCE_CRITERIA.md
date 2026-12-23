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

## Skills and styles
- [ ] Built-in and custom skills are discoverable through a registry.
- [ ] Folder import and UI import are both supported.
- [ ] New skills are validated before activation.
- [ ] Styles support built-in presets and user-created workflows.
- [ ] Workflow versions can be pinned to batch runs.
- [ ] Missing optional skills produce a clear validation message, not a core crash.
- [ ] Third-party code is not executed without explicit approval.

## Architecture and portability
- [ ] Core domain modules have no mandatory AI framework dependency.
- [ ] Core modules do not hardcode Colab or OS-specific paths.
- [ ] Project and recipe formats are versioned.
- [ ] API and UI delegate to shared application services.
- [ ] Hardware encoding capability is detected separately from AI inference capability.
- [ ] Job state survives supported process/runtime restarts.

## Quality
- [ ] UI has clear loading, empty, validation, running, paused, failed, and completed states.
- [ ] Destructive overwrite operations require an explicit policy or confirmation.
- [ ] Logs and reports expose actionable error categories.
- [ ] Supported formats, runtime limitations, and optional dependencies are documented.