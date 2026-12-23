# Professional Video Editor Feature Matrix

This document is the compact high-level index. The full ID-based inventory, mobile pro feature set, benchmark references, priorities and implementation rules are maintained in [FEATURE_CATALOGUE_AND_BENCHMARK.md](FEATURE_CATALOGUE_AND_BENCHMARK.md).

## Benchmark coverage
- **Desktop professional NLE:** DaVinci Resolve, Adobe Premiere Pro, Kdenlive and Shotcut.
- **Mobile professional/premium:** Final Cut Pro for iPad, LumaFusion, KineMaster, PowerDirector, CapCut and VN.

## Feature domains
1. Media ingest, metadata, bins, smart bins, relink, checksums, proxies and archive.
2. Frame-accurate multi-track editing, professional trim modes, nested sequences, multicam, speed ramps and keyboard/touch interaction.
3. Independent text/title/subtitle/graphic tracks, typography, animated captions, lower thirds and multilingual/Indic text shaping.
4. Effects, transitions, masks, chroma/luma key, blend modes, stabilization, tracking, optical flow and compositing.
5. Color correction, curves, LUTs, scopes, color management and qualified HDR/high-bit-depth support.
6. Multi-track audio, mixer, buses, EQ, dynamics, ducking, voiceover, denoise and channel routing.
7. Preview, proxy/cache, render queue, export profiles, metadata, output validation and project recovery.
8. XL CLIP folder scanning, profiles, dry-run, per-file queue, retry/resume, checkpoint, resource-aware concurrency and reports.
9. Optional AI: transcription, captions, VAD, scene detection, tracking assist, denoise and smart reframing.
10. Mobile pro workflows: touch timeline, frame nudging, multi-layer composition, keyframes, speed curves, LUTs, audio tools, project handoff and job monitoring.

## Classification
Every feature must be marked Core deterministic, Extension, AI/model-dependent, Backend-dependent, Runtime-limited or Research. Each feature has a stable ID, priority, dependencies, platform support, resource estimate, UX states, test plan and acceptance evidence.

## Non-negotiable rules
- Catalogue entries are roadmap targets, not implemented-feature claims.
- Build in dependency order; one work package at a time.
- Mobile support is per device/runtime/operation; do not promise universal 4K/60fps or background rendering.
- Keep mobile and desktop on one canonical project/timeline model.
- No proprietary paid assets, stock media, fonts, models or code copied into XL-VID.
- Licensing, codec patents/redistribution and cloud/AI service costs require explicit review.
