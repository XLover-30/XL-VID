# XL EDIT — Timeline Editing Workspace Plan

## 1. Purpose
XL EDIT is the primary manual, non-linear editing workspace. It uses a frame/time-accurate multi-track timeline. Video, audio, text, subtitles, graphics and effects are separate editable objects. Creative control remains with the user; AI tools are optional and explicitly invoked.

## 2. Media management and ingest
- Import common video, audio, still-image, image-sequence and subtitle formats supported by the installed backend.
- Probe codec, container, duration, frame rate, variable-frame-rate status, resolution, pixel format, color metadata, audio streams/channels/sample rate and rotation.
- Media bins, folders, tags, search, sorting, metadata, favorites and duplicate detection.
- Generate thumbnails, filmstrips, audio waveforms and proxy media.
- Relink moved/offline media; never silently substitute files.
- Optional checksum verification, ingest copy and project media collection.

## 3. Timeline and editing
- Multi-track video/audio timeline with separate text/title, subtitle, image/graphic, overlay and adjustment/effect tracks.
- Frame-accurate time ruler/timecode, playhead, zoom, horizontal scroll, snapping, markers, in/out ranges and loop playback.
- Select, move, trim, split, ripple delete, insert/overwrite, roll, slip, slide, lift/extract and track targeting where supported.
- Track add/remove/reorder, lock, mute, solo, visibility, enable/disable, grouping and linked audio/video.
- Nested sequences, compound clips, still/image sequences and track compositing.
- Speed changes, reverse, freeze frame, transform, crop, position, scale, rotation, opacity and aspect-ratio reframing.
- Undo/redo, operation history, autosave, crash recovery and keyboard shortcuts.

## 4. Independent text and subtitle editing
- Text/title objects on dedicated tracks, with font, size, weight, color, stroke, shadow, background, alignment, position, animation and keyframes.
- Subtitle tracks with SRT/VTT/ASS import/export, per-cue timing, line breaks, styling, safe margins and optional burn-in or sidecar export.
- Text objects are independent from video clips and can be moved, trimmed, styled and animated without changing source footage.
- Template/title/lower-third packs with license and font dependency metadata.

## 5. Audio post-production
- Independent audio tracks, waveform display, gain/volume, clip and track fades, keyframes, pan, channel mapping and routing.
- Track mixer, meters, mute/solo, bus/submix concepts, stereo downmix and supported multichannel layouts.
- Basic EQ, compressor, limiter, gate, normalization, noise reduction and reverb where backend/skills provide them.
- Voiceover recording where runtime permissions and audio devices allow; music/SFX placement and ducking.
- Audio/video sync, detach/reattach audio, sample-accurate trims where supported.

## 6. Effects, transitions, compositing and motion
- Clip-, track- and sequence-level effect stacks with enable/disable, reorder, copy/paste and presets.
- Transitions: cuts, dissolves, wipes and extension-provided transitions.
- Keyframes with linear, hold and Bezier/ease curves; animated transform, opacity, volume, color and supported effect parameters.
- Masks, chroma/luma key, blend modes, crop, blur, sharpen, denoise, stabilization, motion tracking and optical-flow interpolation when supported by installed backends/skills.
- Titles, lower thirds, overlays, stickers, LUTs, compositing and alpha-channel workflows.
- Missing effect/asset dependencies must be reported; never silently approximate a required effect.

## 7. Color workflow
- Exposure, contrast, lift/gamma/gain or equivalent primary controls, temperature/tint, saturation, curves and channel controls.
- LUT import/application with color-space metadata.
- Scopes: histogram, waveform, vectorscope and RGB parade where supported.
- Project/clip color-management metadata; document limitations for HDR, RAW and high-bit-depth workflows.
- Advanced node-based grading is an extension/future capability, not assumed by the initial renderer.

## 8. Preview, performance and export
- Playback quality controls, proxy toggle, render cache, preview resolution, dropped-frame indication and background waveform/thumbnail generation.
- Export profiles, custom resolution/frame rate, codec, bitrate/quality, pixel format, audio codec/sample rate/channels, color tags, subtitles, metadata and destination.
- Render queue, multiple export jobs, progress, cancel/retry, output validation and export presets for landscape, portrait, square and platform-specific delivery.
- Preserve source quality where possible; explain unavoidable conversions.

## 9. Project integrity and recipe bridge
Project is non-destructive and versioned. Save/open, autosave, backup, recovery, relink and migration are required. A project/sequence may be saved as a reusable Edit Recipe with fixed parameters, variable media roles, timing assumptions, dependency versions and export profile. Recipe validation must identify source-specific references and unresolved mappings before XL CLIP handoff.

## 10. Optional AI assistance
User-invoked model tasks may include transcription, subtitle draft/alignment, scene detection, silence detection, speaker segmentation, denoise and smart reframing. AI outputs appear as reviewable proposals or separate assets; no automatic timeline mutation without acceptance.
