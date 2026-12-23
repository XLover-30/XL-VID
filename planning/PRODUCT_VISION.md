# XL-VID Product Vision

## 1. Product definition
XL-VID is a modular video-editing and media-processing platform with two first-class, visually distinct workspaces sharing one deterministic media engine.

| Workspace | Purpose | Main interaction |
|---|---|---|
| **XL EDIT** | Detailed manual video editing | Frame/time-accurate multi-track timeline, preview and inspector |
| **XL CLIP** | Processing and batch automation | Folder scan, processing profile, job queue and reports |

Supporting capabilities include reusable edit recipes, optional small AI utilities, story/script planning, extensible effects/assets/models, and a vendor-neutral external-controller API. XL-VID is user-directed software, not an autonomous prompt-driven editor.

## 2. XL EDIT
A non-linear editor with independently editable tracks and objects:
- Video, audio, text/title, subtitle, image/graphic, overlay and adjustment/effect tracks.
- Timestamp/timecode and frame-accurate timeline, snapping, zoom, markers, ranges and playhead.
- Clip trim, split, move, ripple/roll/slip/slide operations where supported.
- Multi-track compositing, transitions, keyframes and effect stacks.
- Preview monitor, source monitor, media bins, inspector and timeline.
- Audio mixing, color correction, captions, titles, graphics and export.
- Non-destructive project save, autosave, undo/redo, recovery and relinking.

## 3. XL CLIP
A separate processing workspace for:
- Current-folder and recursive scanning; media filters and safe source/output rules.
- One-file and multi-file jobs, profiles, recipes, mapping and dry-run previews.
- Transcode, remux, resize, crop, trim, extract audio, normalize audio, watermark, subtitle burn/mux and other registered deterministic operations.
- Persistent queues, per-file progress, concurrency/resource limits, retries, checkpoints, resume, skip, cancellation and reports.
- Processing outputs never silently overwrite source files.

## 4. Shared user journeys
**Edit-to-batch:** create an edit in XL EDIT → validate and save a versioned recipe → map input roles/variables → send to XL CLIP → preview mappings → process folder → inspect report.

**Story-to-Video:** user supplies a script → optional external AI/controller or human creates a structured scene plan → XL-VID validates media/capabilities → user reviews storyboard/timeline → project is created and rendered → project remains editable in XL EDIT.

**AI-assisted editing:** user explicitly invokes an installed small model for transcription, subtitle timing, scene detection, silence detection, speech cleanup, smart reframing or similar supported tasks. Results are proposals/assets; the user reviews and accepts them.

## 5. Product principles
- **Manual control:** all creative decisions are inspectable and editable.
- **AI optionality:** no AI dependency for ordinary editing, processing or rendering. Small models are optional extensions, loaded on demand.
- **Deterministic execution:** a validated project/recipe produces predictable render operations with recorded versions/settings.
- **One canonical project model:** UI, API, recipes and story plans operate on shared typed domain services.
- **Non-destructive editing:** source files remain unchanged; edits are stored as project instructions and rendered to new outputs.
- **Professional workflow depth:** prioritize timeline precision, media management, audio, color, effects, export, reliability and accessibility.
- **Extensible by contract:** new skills, adapters, models, assets, styles and backends do not require rewriting core.
- **Portability with honest capability reporting:** runtime adapters isolate platform differences; unsupported features are clearly disabled/reported.
- **Safe user authority:** no arbitrary shell execution, silent external uploads, unapproved paid services or destructive overwrite.

## 6. Platform targets
Windows and Linux desktop/local server, Google Colab notebook runtime, and Android via Termux are supported through adapters. The same repository and project format should be usable where dependencies permit. On Android, the intended baseline is CLI/backend and responsive browser access; full desktop-grade multi-track editing, long-running jobs and hardware encoding are device-dependent and must not be promised universally.

## 7. Success measures
- A user can create, save, reopen and render a multi-track edit without AI.
- Video, audio, text and subtitle objects can be edited independently at frame/time precision.
- XL CLIP can safely process large folders with recovery and auditable reports.
- Recipes preserve edit intent and declare per-input mappings.
- Optional models can be installed/removed without breaking core.
- The same project and API contracts work across authorized controllers and supported runtimes.
