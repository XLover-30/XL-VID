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

## Story-to-Video and external controller
- [ ] A user can supply a story/script manually or through an external controller.
- [ ] A controller can discover API version, runtime capabilities, available skills, assets and export profiles.
- [ ] Story Edit Plans use a versioned structured schema, not arbitrary shell commands.
- [ ] XL-VID validates scene, timing, media, asset, capability and export requirements before rendering.
- [ ] User can inspect storyboard/scene list, shot mapping and timeline preview before approval.
- [ ] Missing required media/capabilities block rendering with actionable messages; optional steps use only declared fallbacks.
- [ ] A compatible controller can create a project, request preview, obtain approval, start render and monitor jobs through the API.
- [ ] The same API works with different authorized controllers without vendor-specific core changes.
- [ ] No AI model or AI provider is required for XL-VID to validate a supplied structured plan and render supported operations.
- [ ] Controller permissions, allowed filesystem roots and approval gates are enforced and audited.
- [ ] An approved story plan can be saved as a reusable recipe/workflow.

## XL CLIP
- [ ] Current-folder and recursive scanning are both supported.
- [ ] User can preview scan results before running.
- [ ] Audio/video types are classified and routed to compatible processing paths.
- [ ] User can select a saved profile/recipe without opening XL EDIT.
- [ ] A recipe from XL EDIT or an approved Story Edit Plan can be applied to compatible files.
- [ ] Per-file job state, progress, logs, retry, skip, and cancellation are available.
- [ ] One file failure does not stop other jobs by default.
- [ ] Resume and skip-existing behavior use persisted job/input/recipe identity.
- [ ] Outputs are validated and a batch report is produced.

## Extension ecosystem
- [ ] Extension registry discovers and validates extensions without auto-activating third-party executable code.
- [ ] Folder-based and UI-based import/install are supported.
- [ ] Skills, model adapters, model packs and non-executable asset packs have distinct manifests/contracts.
- [ ] User can install, enable, disable, update, rollback and uninstall compatible extensions.
- [ ] New compatible skills/assets can be added without changing core source modules.
- [ ] Model packs can be installed/removed independently from core and adapter code.
- [ ] Missing optional models/assets disable only dependent operations.
- [ ] Model loading is on demand; no silent model downloads.
- [ ] Model-generated content is reviewable and does not silently modify the timeline.
- [ ] Recipe/workflow/batch records pin exact extension and asset versions.
- [ ] Third-party executable code requires explicit approval and appropriate isolation.

## Architecture and portability
- [ ] Core domain modules have no mandatory AI framework or model-weight dependency.
- [ ] Core modules do not hardcode Colab or OS-specific paths.
- [ ] Project, recipe, manifest, Story Edit Plan and workflow formats are versioned.
- [ ] API and UI delegate to shared application services.
- [ ] Hardware encoding capability is detected separately from AI inference capability.
- [ ] Job state survives supported process/runtime restarts.
- [ ] Asset packs are handled as data and are not permitted to execute scripts.

## Quality
- [ ] UI has clear loading, empty, validation, running, paused, failed, and completed states.
- [ ] Destructive overwrite operations require explicit policy or confirmation.
- [ ] Logs and reports expose actionable error categories.
- [ ] Supported formats, runtime limitations, licenses and optional dependencies are documented.
