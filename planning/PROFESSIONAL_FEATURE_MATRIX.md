# Professional Video Editor Feature Matrix

This matrix is a product capability target informed by documented workflows in DaVinci Resolve, Adobe Premiere Pro, Kdenlive and Shotcut. It is not a claim of current implementation or universal parity.

## Editing and timeline
- Multi-track video/audio plus independent text, subtitle, image, graphic, overlay and adjustment tracks.
- Frame-accurate timecode, rational timebase, snapping, markers, ranges, ripple/roll/slip/slide trims, insert/overwrite, linked clips and track targeting.
- Nested sequences, compound clips, grouping, multicam editing/synchronization and proxy workflows.
- Timeline zoom, thumbnails, waveforms, track lock/mute/solo/visibility, keyboard shortcuts and undo/redo.

## Media management
- Broad FFmpeg-supported ingest/export formats subject to build and licensing matrix.
- Bins/folders, tags, search, metadata, duplicate detection, relink, checksums and ingest verification.
- Thumbnail/filmstrip/waveform cache, proxies, optimized media and background generation.

## Titles, subtitles and graphics
- Independent text/title tracks, typography, outlines, shadows, backgrounds, positioning and animation.
- SRT, VTT, ASS/SSA import/export, cue-level timing, styling and burn-in/sidecar options.
- Lower thirds, overlays, stickers, stills, image sequences and alpha-channel workflows.

## Effects and compositing
- Clip/track/sequence effect stacks, presets, keyframes and easing curves.
- Transitions, blend/composite modes, masks, chroma/luma key, blur, sharpen, transform, crop, stabilization, motion tracking and speed effects when supported.
- Typed extension interface for new effects; missing required dependencies must be explicit.

## Color
- Primary correction, curves, white balance, saturation, LUTs and color metadata.
- Histogram, waveform, vectorscope, RGB parade and audio/video scopes as available.
- Explicitly declare color-space, HDR, RAW and high-bit-depth limitations.

## Audio
- Multi-track mixer, gain, pan, fades, keyframes, buses/submix, channel mapping and meters.
- EQ, compressor, limiter, gate, normalization, noise reduction, reverb, ducking and voiceover recording where supported.
- Sample-rate/channel handling, sync and audio-only export.

## Delivery and reliability
- Export presets, custom codecs/containers, resolution, frame rate, bitrate/quality, pixel format, audio settings, subtitles, metadata and color tags.
- Render queue, multiple jobs, progress, cancellation, retry, output validation and atomic finalization.
- Autosave, crash recovery, backup, project migration and missing-media recovery.

## XL CLIP processing
- Folder scanning, recursive filters, batch transcode/remux/trim/resize/crop/normalize/extract/mux/watermark/proxy operations.
- Dry-run, per-file mapping, persistent queue, resource-aware concurrency, checkpoints, retry/resume, logs and CSV/JSON reports.

## Optional AI assistance
- User-invoked transcription, subtitle alignment, VAD/silence detection, scene detection, speaker segmentation, denoise and smart reframing.
- Models are optional packs; results are reviewable proposals, not autonomous timeline edits.

## Feature classification
Every feature must be marked: Core deterministic; Optional extension; AI/model-dependent; Backend-dependent; Runtime-limited; or Future/Research. Each entry lists supported platforms, backend requirements, tests and known limitations.
