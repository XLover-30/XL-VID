# XL-VID Product Vision

## 1. Product definition

XL-VID is a cross-runtime video production system built around two complementary workspaces:

| Workspace | Primary purpose | Operating model |
|---|---|---|
| **XL EDIT** | Create and refine an edit manually | Human-directed, timeline-based editing |
| **XL CLIP** | Process many media files consistently | Profile/recipe-driven batch processing |

The product is not an autonomous AI video editor. It is a manual editing and batch-processing platform that can optionally use narrowly scoped AI utilities when the user explicitly invokes them.

## 2. Core user journeys

### Edit-to-batch
1. Open XL EDIT.
2. Import a representative source and manually create the desired edit.
3. Save the result as a reusable Edit Recipe: a template of operations, parameters, track layout, timing rules, and export settings.
4. Choose **Send to XL CLIP**.
5. In XL CLIP, select a source folder, scan mode, output folder, and file filters.
6. Preview how the recipe maps to the selected media.
7. Run the batch and monitor each file independently.
8. Review the output report and retry or export failed items.

### Direct batch
1. Open XL CLIP directly.
2. Choose a previously saved processing profile or recipe.
3. Select source and output folders.
4. Run the batch without entering XL EDIT.

## 3. Product principles

### Manual-first
The user decides clip selection, ordering, trimming, timing, transitions, text, effects, grading, and other creative choices. No hidden AI decision-making is permitted in the core workflow.

### Batch-native
Folder scanning, job queues, checkpoints, retries, duplicate handling, and reports are foundational capabilities.

### Recipe reuse
An edit created in XL EDIT can become a deterministic, reusable recipe for XL CLIP. The recipe explicitly declares which values are fixed and which are mapped from each input file.

### Optional intelligence
AI-powered utilities (audio separation, transcription/lyrics, caption suggestions) are optional tools. They return reviewable outputs; they do not silently alter the timeline or make creative decisions.

### Extensible by contract
New processing skills, effects, importers/exporters, and editing styles can be added through documented interfaces and manifests.

### Runtime portability
The domain model and processing logic remain platform-neutral. Colab, Windows, and Linux differences are handled by runtime and storage adapters.

### Predictable and recoverable
Operations must be validated, logged, repeatable, cancellable where safe, and recoverable after interruption.

## 4. Out of scope for the core

- Built-in prompt-to-video or prompt-to-edit functionality.
- An autonomous AI agent that chooses shots or edits.
- Mandatory cloud AI services.
- Silent replacement of user decisions with model-generated decisions.
- Destructive modification of original media.
- Assuming every runtime has a GPU or hardware encoder.

## 5. Product success measures

- A user can complete a manual edit without any AI utility installed.
- A saved edit recipe can be applied to multiple compatible files.
- One failed batch item does not stop unrelated items.
- Interrupted jobs can resume safely from persisted state.
- A new compatible skill can be installed without changing core modules.
- XL CLIP and XL EDIT are visually distinct, yet share consistent navigation and project concepts.
- The same project/recipe can be opened on supported runtimes with clear capability warnings when a dependency is unavailable.