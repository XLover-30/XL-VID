# XL EDIT — Manual Editing Plan

## 1. Purpose

XL EDIT is the manual video-editing workspace. The user controls all creative decisions. It must remain fully usable when every optional AI utility is disabled or uninstalled.

## 2. Core editing capabilities

Plan the editor around:
- Project creation/open/save and autosave.
- Media import and library/bin.
- Preview monitor.
- Multi-track video/audio timeline.
- Clip select, move, trim, split, ripple operations where supported.
- Track management and locking/muting.
- Audio gain, volume keyframes, fades, and mixing.
- Text/title/subtitle tracks.
- Transitions and effects.
- Color adjustment/grading controls.
- Playback and timeline navigation.
- Undo/redo and operation history.
- Export settings and render queue.

Feature depth and priority will be finalized during planning review; do not promise professional NLE parity in the first release.

## 3. Non-destructive editing

Original media remains unchanged. Edits are stored as project/timeline data and rendered to new output files.

The project model retains references to source assets, clip in/out points, track order, transforms, effects, keyframes, transitions, and export profile.

Missing or moved source media must produce a relink workflow, not silent substitution.

## 4. Save as Edit Recipe

The user can save the current project or a selected sequence as a reusable recipe.

Recipe preparation identifies:
- Fixed timeline structure and settings.
- Source-specific media references.
- Variables that must be mapped per input file.
- Required media roles (primary video, music bed, voiceover, logo, captions).
- Timing and duration assumptions.
- Required skills and export settings.

The UI must explain whether the edit is batch-compatible. A project with arbitrary hand-placed source-specific clips may require user-defined mapping rules before it can be used in XL CLIP.

## 5. Send to XL CLIP

The action should:
1. Save the current project.
2. Create or select a recipe version.
3. Run recipe validation.
4. Display unresolved references and mapping requirements.
5. Ask whether to open XL CLIP with this recipe.
6. Transfer context without losing the XL EDIT project state.

## 6. Optional AI utilities

AI tools are invoked explicitly from relevant panels. Examples include audio stem separation, lyrics/transcription, and caption suggestions.

Their outputs must be previewable and editable. They must not automatically insert, replace, or retime timeline content without explicit user confirmation.

## 7. UI priorities

- Timeline and preview remain central.
- Properties are contextual to the selected object.
- Avoid crowding the editor with batch controls.
- Batch actions are represented by the clear **Send to XL CLIP** path.
- Provide accessible shortcuts, tooltips, and undoable operations.