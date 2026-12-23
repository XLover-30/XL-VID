# Product Modes and UX Plan

## 1. Entry experience

After the web UI starts, show a compact top-level workspace switcher:

- **XL CLIP**
- **XL EDIT**

The switcher should be small, always discoverable, and visually secondary to the active workspace. It must not consume a large hero area or obscure the working canvas.

The two workspaces have separate layouts, navigation, primary actions, and status views. Shared elements (project context, notifications, hardware status, help) may use a consistent visual language.

## 2. XL CLIP interface

XL CLIP is a batch-processing control room, not a timeline editor.

Suggested layout:
- Header: XL CLIP, selected recipe/profile, workspace switcher.
- Configuration area: source folder, scan mode, file types, include/exclude rules, output folder.
- Main area: discovered media list and batch queue.
- Side panel: recipe summary, output settings, resource estimate/capability status.
- Action area: Validate, Preview Mapping, Start Batch.
- Progress view: aggregate progress plus per-file state, logs, retry, skip, cancel, and reveal-output actions.

Primary screens:
1. Batch Home / Recent Jobs
2. New Batch Setup
3. Scan Results
4. Recipe Selection and Mapping Preview
5. Running Batch
6. Job Details
7. Batch Report

## 3. XL EDIT interface

XL EDIT is the manual editing studio.

Suggested layout:
- Top bar: project name, save state, undo/redo, workspace switcher, Send to XL CLIP.
- Media/library panel.
- Central preview monitor.
- Multi-track timeline.
- Inspector/properties panel for the selected clip, audio, text, transition, or effect.
- Optional tools panel for audio utilities, captions, and other user-invoked helpers.

Primary screens:
1. Project Home
2. Media Import / Library
3. Manual Timeline Editor
4. Audio and Text Editing
5. Effects / Transitions / Color
6. Export
7. Save as Edit Recipe

## 4. Send to XL CLIP flow

From XL EDIT, the user chooses **Send to XL CLIP**.

The application must:
1. Save or snapshot the current edit.
2. Ask for a recipe name and version.
3. Validate whether the edit can be generalized to a set of input files.
4. Identify fixed parameters and per-file variables.
5. Flag unresolved manual references (for example, a clip that exists only in the source project).
6. Let the user define mapping rules or choose a reusable media-matching rule.
7. Open XL CLIP with the recipe preselected.

Do not assume every manually edited project can be safely generalized. If a recipe contains project-specific media references, show what needs mapping before batch execution.

## 5. Direct XL CLIP flow

A user can bypass XL EDIT and select a previously saved recipe/profile in XL CLIP. The application then asks for source, output, scan mode, filters, and recipe-specific inputs.

## 6. Visual design direction

The UI should feel polished, soft, calm, and easy to learn:
- Clear hierarchy and generous spacing.
- Soft surfaces and restrained shadows/borders.
- Consistent typography and iconography.
- High-contrast text and accessible controls.
- Avoid excessive gradients, glowing effects, dense dashboards, and decorative clutter.
- Use progressive disclosure: advanced controls remain available but do not dominate the default view.
- Show clear empty, loading, validation, running, paused, failed, and completed states.
- Responsive layouts, prioritizing a desktop editing experience.

## 7. Navigation principle

The workspace switcher changes the active workspace, not the underlying project data model. Switching must never silently discard unsaved work.