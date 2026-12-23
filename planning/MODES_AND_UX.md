# XL-VID Workspaces and UI Plan

## 1. Application shell
Launch into a polished responsive web UI with a compact workspace switcher: **XL EDIT | XL CLIP**. Keep project status, save state, hardware/runtime status, notifications and help consistent. Switching workspaces must preserve state and warn before abandoning unsaved changes.

## 2. XL EDIT — timeline studio
Desktop-first editing layout:
- **Top bar:** project name, save/autosave state, undo/redo, time display, workspace switcher, export.
- **Left dock:** media bin, folders/bins, search, metadata, effects, transitions, titles, subtitles, graphics and optional AI tools.
- **Center:** source/program preview monitor with playback, frame stepping, safe areas, viewer scaling and timecode.
- **Bottom:** multi-track timeline with time ruler, playhead, snapping, zoom, track headers, waveforms, thumbnails, markers, selection and range tools.
- **Right inspector:** context-sensitive clip/track properties, transform, crop, speed, audio, color, effect stack and keyframes.
- **Optional scopes:** waveform, vectorscope, RGB parade, histogram and audio meters when supported.

Track types must remain independently selectable and editable: video, audio, text/title, subtitle, image/graphic, overlay and adjustment/effect. Timeline selection must be unambiguous; track lock/mute/solo/visibility and grouping must be discoverable.

## 3. XL CLIP — processing control room
A distinct interface, not a timeline:
- Source/output folder selection, scan depth, filters and naming rules.
- Recipe/profile selection and parameter editor.
- Media scan table with probe details, compatibility and mapping preview.
- Queue with per-file status, progress, logs, retry, skip, cancel and output reveal.
- Resource/concurrency controls, estimated disk use and capability warnings.
- Batch report with counts, durations, failures, output validation and exportable CSV/JSON.

## 4. Shared panels
Project/media browser, export presets, render queue, extension/model/asset manager, keyboard shortcut reference, settings and runtime diagnostics. Advanced controls use progressive disclosure; never hide critical codec, color, audio or overwrite settings from users who need them.

## 5. UX quality
- Professional, clean, calm visual design; consistent typography, spacing, icons and panel behavior.
- Resizable and dockable panels; workspace layouts and user preferences.
- Dark and light themes, accessible contrast, keyboard navigation, tooltips and customizable shortcuts.
- Clear empty/loading/validation/running/paused/failed/completed states.
- Timeline interactions must support mouse and keyboard; touch support is adaptive, not a claim of desktop parity on phones.
- Responsive mobile layout focuses on project review, basic trims, job monitoring and simple controls; dense multi-track work may require desktop/tablet.
- Avoid decorative clutter, excessive gradients and oversized dashboards.

## 6. Storyboard/plan review
Provide scene list, shot/asset mapping, narration/caption cues, scene durations and timeline preview. Missing assets and unsupported operations are visibly flagged before render.
