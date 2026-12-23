# XL-VID Product Vision

## 1. Product definition

XL-VID is a cross-runtime, AI-neutral media production platform built around two complementary workspaces and an automation API.

| Workspace / capability | Primary purpose | Operating model |
|---|---|---|
| **XL EDIT** | Create and refine an edit manually | Human-directed, timeline-based editing |
| **XL CLIP** | Process many media files consistently | Profile/recipe-driven batch processing |
| **Story-to-Video** | Turn a supplied story/script into an editable video plan and rendered video | External-controller-directed, deterministic execution |
| **External Controller API** | Let Excel Prime, ChatGPT or another compatible AI/app orchestrate work | Versioned commands, structured plans and permission checks |

The product is not an autonomous AI editor and does not require a built-in AI model. External AI can be used as a planner/controller, but XL-VID remains responsible for deterministic media operations, validation, timeline assembly, rendering and job tracking.

## 2. Core user journeys

### Edit-to-batch
1. Open XL EDIT.
2. Import a representative source and manually create the desired edit.
3. Save the result as a reusable Edit Recipe.
4. Choose **Send to XL CLIP**.
5. Select source/output folders, scan mode and filters.
6. Preview recipe mapping, run the batch and review the report.

### Direct batch
1. Open XL CLIP.
2. Choose a saved processing profile or recipe.
3. Select source and output folders.
4. Run the batch without entering XL EDIT.

### Story-to-Video with an external AI
1. User supplies a story/script, either written manually or prepared with Excel Prime, ChatGPT or another AI.
2. External controller converts the script into a versioned **Story Edit Plan**: scenes, narration/dialogue, shot intent, timing, media requirements, captions, audio, transitions, visual assets and export settings.
3. Controller queries XL-VID capabilities and available media/assets before choosing operations.
4. XL-VID validates the plan and reports missing media, unsupported operations, duration conflicts, model/asset dependencies and any decisions needing user input.
5. User previews the storyboard/scene list, shot-to-media mapping, timeline and estimated output.
6. After approval, XL-VID creates a project/timeline or recipe and renders using its deterministic engine and installed skills/assets.
7. User reviews output; corrections can be requested through the controller or made manually in XL EDIT.
8. The approved plan can be saved as a reusable workflow/recipe and optionally run against a batch of stories or source folders.

The external AI may also help generate or select narration, captions, images or video assets if the user has configured those services. Such generation is optional and must be clearly separated from XL-VID's local editing/rendering functions.

## 3. Product principles

### AI-neutral core
Core editing, project management, timeline assembly, batch processing and rendering do not require AI. There is no mandatory model, prompt interpreter, autonomous agent or vendor-specific AI dependency.

### External-controller compatible
Any compatible external controller can use the same documented API. The controller may interpret scripts, plan scenes, choose among available capabilities and submit structured commands. XL-VID does not assume the controller is Excel Prime, ChatGPT or a particular provider.

### Human approval and inspectability
A controller submits a structured plan, not unrestricted shell commands. XL-VID validates it, previews the resulting edit and requires user approval at configured checkpoints before rendering, overwriting files, using paid/external services or making irreversible changes.

### Manual-first
The user can edit the generated project manually. AI-generated decisions remain inspectable and editable.

### Batch-native
Folder scanning, job queues, checkpoints, retries, duplicate handling, and reports are foundational capabilities.

### Recipe reuse
Manual edits and approved story plans can become deterministic, versioned recipes. Inputs and variable mappings are explicitly declared.

### Extensible by contract
New processing skills, effects, importers/exporters, model adapters, assets and editing styles can be added through documented interfaces and manifests.

### Runtime portability
The domain model and processing logic remain platform-neutral. Colab, Windows, and Linux differences are handled by runtime and storage adapters.

### Predictable and recoverable
Operations must be validated, logged, repeatable, cancellable where safe, and recoverable after interruption.

## 4. Out of scope for the core

- Bundled or mandatory AI model/agent.
- Vendor-specific dependency on Excel Prime, ChatGPT or another AI provider.
- Unrestricted natural-language-to-shell execution.
- Silent replacement of user decisions with model-generated decisions.
- Mandatory cloud AI services.
- Destructive modification of original media.
- Assuming every runtime has a GPU or hardware encoder.

## 5. Product success measures

- A user can complete a manual edit without AI.
- A compatible external controller can submit a structured story plan and obtain a validated, previewable edit.
- The same API can be used by different authorized controllers without changing the core.
- A saved edit/story recipe can be applied to multiple compatible inputs.
- One failed batch item does not stop unrelated items.
- Interrupted jobs can resume safely from persisted state.
- A new compatible skill or asset can be installed without changing core modules.
- XL CLIP and XL EDIT are visually distinct, yet share consistent navigation and project concepts.
