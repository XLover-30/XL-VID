# XL-VID Product Vision

## 1. Product definition
XL-VID is a modular video-editing and media-processing platform with two first-class, visually distinct workspaces sharing one deterministic media engine.

| Workspace | Purpose | Main interaction |
|---|---|---|
| **XL EDIT** | Professional manual video editing | Frame-accurate multi-track timeline, preview and inspector |
| **XL CLIP** | Processing and batch automation | Folder scan, profile/recipe, persistent job queue and reports |

The product targets a broad professional feature catalogue informed by desktop NLEs and advanced paid mobile editors. This is a staged capability roadmap, not a promise of immediate parity. It will build original editing tools and use user-owned or properly licensed assets; proprietary templates, stock media, fonts, model weights and subscription services will not be copied.

## 2. XL EDIT
A non-linear editor with independently editable video, audio, text/title, subtitle, image/graphic, overlay and adjustment/effect tracks. Its long-term feature scope includes media bins and metadata, frame/time-accurate trims, nested and multicam sequences, proxy workflows, keyframes, motion/effects, masks/chroma key, titles/captions, color/LUT/scopes, audio mixing, preview, export, autosave and recovery. The full ID-based inventory is in FEATURE_CATALOGUE_AND_BENCHMARK.md.

## 3. XL CLIP
A separate batch-processing workspace for current-folder/recursive scanning, media probing, profiles/recipes, dry-run mapping, transcode/remux/trim/resize/crop/audio operations, persistent per-file jobs, bounded concurrency, checkpoints, retry/resume, output verification and reports.

## 4. Responsive product
One Web UI adapts to desktop, tablet and mobile. Desktop receives the full dockable editor and batch control room; tablet uses collapsible panels and touch-adapted controls; mobile prioritizes project review, supported editing tools, compact multi-track workflows and batch-job monitoring. The same project format and application services are used across layouts. Backend/device capability, not viewport alone, decides whether an operation can run.

## 5. Shared journeys
**Edit-to-batch:** create an edit → save a versioned recipe → map input roles → dry-run → process a folder → inspect report.

**Story-to-Video:** create/receive a structured scene plan → validate assets and capabilities → review storyboard/timeline → approve → create editable project and render.

**AI assistance:** explicitly invoke an installed optional model for transcription, captions, scene/silence detection, denoise or reframing; review and accept proposals before project mutation.

## 6. Product principles
- Manual control and inspectable decisions.
- Core editing, batch processing and rendering work without AI.
- Deterministic, versioned projects and recipes.
- Non-destructive media handling and reliable recovery.
- Extensible skills, backends, models, assets and workflows.
- Capability-aware UX with honest unsupported/limited messages.
- No arbitrary shell execution, silent uploads, unapproved paid services or destructive overwrite.

## 7. Platform targets
Windows and Linux desktop/local runtime, Google Colab notebook runtime, and Android/Termux constrained runtime. One repository and portable project format; platform-specific storage, process, codec and hardware adapters. Full desktop NLE parity on phones is not promised.

## 8. Success measures
- Create, save, reopen and render a multi-track project without AI.
- Independently edit video/audio/text/subtitle objects with accurate timing.
- Safely process folders through XL CLIP with recovery and reports.
- Apply pinned EDIT recipes consistently to compatible media.
- Use the same project and validation contracts across supported runtimes.
