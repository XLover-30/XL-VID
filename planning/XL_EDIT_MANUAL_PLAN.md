# XL EDIT — Timeline Editing Workspace Plan

## 1. Purpose
XL EDIT is the manual-first non-linear editor. It uses a frame/time-accurate multi-track timeline. Video, audio, text, subtitles, graphics and effects are independently editable objects. AI is optional and explicitly invoked.

## 2. Media management and ingest
- Import video, audio, stills, image sequences and subtitles supported by the active backend.
- Probe container/streams, codecs, duration, timebase, CFR/VFR, resolution, pixel format, rotation, color metadata, audio channels and sample rate.
- Bins, folders, smart bins, tags, search, metadata, favorites and duplicate detection.
- Thumbnails, filmstrips, waveforms, proxies, offline detection and relink.
- Optional ingest copy, checksum verification, archive/collect and media consolidation.

## 3. Timeline and editing
- Independent video, audio, text/title, subtitle, image/graphic, overlay and adjustment/effect tracks.
- Rational timebase, frame index, timecode, frame stepping, snapping, markers, ranges and loop playback.
- Select, move, trim, split, ripple delete, insert/overwrite, roll, slip, slide, lift/extract and track targeting.
- Track add/remove/reorder, lock, mute, solo, visibility, enable/disable, grouping and linked audio/video.
- Nested/compound sequences, multicam synchronization, still/image sequences and compositing.
- Speed changes, curve-based ramps, reverse, freeze frame, transform, crop, position, scale, rotation and opacity.
- Undo/redo, command history, autosave, crash recovery and customizable shortcuts.

## 4. Text, subtitles and graphics
- Independent title/text objects with font, size, weight, color, stroke, shadow, background, alignment, spacing, position, animation and keyframes.
- Subtitle tracks with SRT/VTT/ASS/SSA import/export, per-cue timing, styling, line breaks, safe margins, burn-in and sidecar export.
- Lower thirds, callouts, animated captions, overlays, stickers, image sequences and alpha workflows.
- Unicode shaping, RTL and Indic-language font fallback are foundational requirements.

## 5. Audio post-production
- Independent tracks, waveforms, gain, fades, volume/pan automation, channel mapping and routing.
- Mixer, meters, mute/solo, buses/submixes and supported multichannel layouts.
- EQ, compressor, limiter, gate, normalization, noise reduction, reverb, ducking and voiceover where supported.
- Audio/video sync, detach/reattach, sample-rate and clock policy; sample-accurate edits where backend supports them.

## 6. Effects, transitions and compositing
- Typed clip/track/sequence effect stacks, presets, enable/disable, reorder and copy/paste.
- Cuts, dissolves, fades, wipes and extension-provided transitions.
- Keyframes with linear, hold and Bezier/ease curves.
- Masks, chroma/luma key, blend modes, blur, sharpen, denoise, stabilization, tracking, corner pin and optical flow where supported.
- Missing effect/asset dependencies are reported; never silently approximate a required effect.

## 7. Color workflow
- Exposure, contrast, primary controls, temperature/tint, saturation, curves and channel controls.
- LUT import/application with color-space metadata.
- Histogram, waveform, vectorscope and RGB parade.
- Explicit color-space, HDR, RAW and high-bit-depth boundaries; node-based grading is advanced/research scope.

## 8. Preview, performance and export
- Source/program monitors, playback quality, proxies, render cache, preview resolution and dropped-frame indication.
- Preview and final render are separate pipelines with parity tests for supported effects, timing, color and audio.
- Export profiles, resolution/FPS, codec/bitrate, pixel format, audio settings, color tags, subtitles, metadata and destination.
- Render queue, multiple jobs, progress, cancel/retry, output validation, logs and delivery presets.

## 9. Recipe bridge and feature catalogue
A project/sequence can be saved as a versioned Edit Recipe with fixed parameters, variable media roles, timing assumptions, dependency versions and export profile. Validate source-specific references and mappings before XL CLIP handoff.

The full feature-by-feature inventory and staged mobile/desktop parity targets are maintained in [FEATURE_CATALOGUE_AND_BENCHMARK.md](FEATURE_CATALOGUE_AND_BENCHMARK.md). Implement features in the order in [SEQUENTIAL_ENGINEERING_WORK_PACKAGES.md](SEQUENTIAL_ENGINEERING_WORK_PACKAGES.md), not all at once.

## 10. Optional AI
User-invoked transcription, subtitle draft/alignment, scene/silence detection, speaker segmentation, denoise and smart reframing. Outputs are reviewable proposals; no silent timeline mutation.
