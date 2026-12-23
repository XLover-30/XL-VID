# XL-VID Workspaces and Responsive UI Plan

## 1. Application shell
Launch into one polished responsive web application with a compact workspace switcher: **XL EDIT | XL CLIP**. Keep project status, save state, runtime/capability status, notifications and help consistent. Switching workspaces preserves state and warns before abandoning unsaved changes.

Desktop and mobile are adaptive presentations of the same application—not separate products or codebases. Layout adapts to viewport, orientation and input method; feature availability is independently governed by runtime capability checks.

## 2. XL EDIT — desktop timeline studio
- **Top bar:** project name, save/autosave state, undo/redo, time display, workspace switcher, export and runtime status.
- **Left dock:** media bin, folders/bins, search, metadata, effects, transitions, titles, subtitles, graphics and optional AI tools.
- **Center:** source/program preview monitor with playback, frame stepping, safe areas, viewer scaling and timecode.
- **Bottom:** multi-track timeline with time ruler, playhead, snapping, zoom, track headers, waveforms, thumbnails, markers, selection and range tools.
- **Right inspector:** context-sensitive clip/track properties, transform, crop, speed, audio, color, effect stack and keyframes.
- **Optional scopes:** waveform, vectorscope, RGB parade, histogram and audio meters when supported.

Track types remain independently selectable/editable: video, audio, text/title, subtitle, image/graphic, overlay and adjustment/effect. Timeline selection is unambiguous; track lock/mute/solo/visibility and grouping are discoverable.

## 3. XL CLIP — processing control room
A distinct workspace, not a timeline: source/output folder selection, scan depth, filters, naming rules, recipe/profile selection, parameter editor, media scan table, probe details, compatibility/mapping preview, persistent queue, per-file progress/logs/retry/skip/cancel, resource controls and CSV/JSON reports.

## 4. Responsive layout modes
- **Desktop:** full editor layout, resizable/dockable panels, keyboard shortcuts, dense timeline and complete batch management.
- **Tablet:** collapsible docks, inspector as a sheet, larger touch targets, timeline horizontal navigation and selected advanced tools.
- **Mobile:** compact top-level navigation, one primary panel at a time, bottom navigation/sheets, stacked inspector, touch-first controls and simplified timeline overview. Prioritize review, media inspection, supported basic trims/text/audio adjustments, XL CLIP queue monitoring and job controls. Do not promise full desktop NLE parity on phones.

Use CSS/container breakpoints and pointer/touch/keyboard capability, not device-brand user-agent assumptions alone. Keep the same API, domain model, project format and validation semantics in every layout. Remote runtime capabilities may differ from the device displaying the UI.

## 5. Capability-aware interaction and messages
Every feature control has an availability state: Supported, Limited, Unsupported, Unknown, Checking or Temporarily unavailable. Unsupported controls remain discoverable but disabled or clearly marked; show the reason and a practical next step.

Example: “এই ডিভাইস/রানটাইমে এই ফিচারটি ব্যবহার করা যাচ্ছে না। কারণ: প্রয়োজনীয় encoder/filter পাওয়া যায়নি। বিকল্প: software encoding ব্যবহার করুন অথবা অন্য supported runtime-এ খুলুন।” For memory pressure: “মেমোরি কমে গেছে—নতুন কাজ সাময়িকভাবে বন্ধ করা হয়েছে। বর্তমান কাজ নিরাপদ checkpoint-এ pause করার চেষ্টা চলছে।”

Show estimated resource demand, detected resources, confidence/last-check time and whether a check is approximate. Do not present uncertain estimates as guarantees.

## 6. Shared panels
Project/media browser, export presets, render queue, extension/model/asset manager, keyboard shortcut reference, settings, capability center and runtime diagnostics. Advanced controls use progressive disclosure; critical codec, color, audio and overwrite settings remain accessible.

## 7. UX quality
Professional, calm visual design; consistent typography, spacing, icons and panel behavior; dark/light themes; accessible contrast; keyboard navigation; tooltips; customizable shortcuts; clear empty/loading/validation/running/paused/failed/completed states. Timeline supports mouse and keyboard; touch interactions are adaptive. Avoid decorative clutter.

## 8. Storyboard/plan review
Provide scene list, shot/asset mapping, narration/caption cues, scene durations and timeline preview. Missing assets and unsupported operations are visibly flagged before render.
