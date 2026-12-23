# XL-VID Professional Feature Catalogue & Benchmark Matrix

**Purpose:** This is the long-term feature inventory for XL-VID. It consolidates professional desktop NLE capabilities and advanced mobile-editor workflows. Listing a feature means it is a planned target, not that it is implemented. Every feature must pass architecture, licensing, platform-capability and acceptance review before being marked shipped.

## 1. Benchmark scope and product positioning

The catalogue is informed by public feature documentation for:
- DaVinci Resolve: Edit/Cut, Fusion compositing and motion graphics, Color, Fairlight audio, Media and Deliver; multicamera, proxy, metadata and advanced finishing.
- Adobe Premiere Pro: text-based editing, professional trim modes, titles, masks, compositing, color, audio enhancement, captions and generative integrations.
- Final Cut Pro for iPad: touch-first magnetic timeline, frame-level jog/shuttle, Apple Pencil/keyboard workflows and multicam.
- LumaFusion: mobile multi-track editing, layered effects, color scopes/LUTs, keyframes, advanced audio and titles.
- KineMaster: multi-layer mobile timeline, chroma key, keyframes, blending, color grading, audio mixer, voiceover and device-side AI utilities.
- PowerDirector: mobile multi-track, masks, chroma key, stabilizer, 4K export, AI utilities and premium asset/cloud offerings.
- CapCut: Standard/Pro distinction, cross-device workflows, commercial assets, collaboration, cloud storage and advanced AI tools.
- VN: mobile multi-track, curves/speed ramps, masks, keyframes, captions, LUT import, templates and non-destructive drafts.
- Kdenlive and Shotcut: open NLE reference for multitrack, 3-point editing, nested timelines, proxy, scopes, filters, subtitle workflows and batch export.

Reference pages:
- DaVinci Resolve: https://www.blackmagicdesign.com/products/davinciresolve
- DaVinci Resolve 20 guide: https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Editors-Guide.pdf
- Adobe Premiere features: https://www.adobe.com/products/premiere/features.html
- Final Cut Pro: https://www.apple.com/final-cut-pro/
- Final Cut Pro for iPad guide: https://support.apple.com/guide/final-cut-pro-ipad/welcome/ipados
- LumaFusion Android listing: https://play.google.com/store/apps/details?id=com.luma_touch.lumafusion
- KineMaster features: https://www.kinemaster.com/features
- PowerDirector Android listing: https://play.google.com/store/apps/details?id=com.cyberlink.powerdirector.DRA140225_01
- CapCut Standard vs Pro: https://www.capcut.com/help/capcut-standard-vs-pro
- VN Android listing: https://play.google.com/store/apps/details?id=com.frontrow.vlog
- Kdenlive manual: https://docs.kdenlive.org/en/getting_started/introduction.html
- Shotcut features: https://www.shotcut.org/features/

Benchmark interpretation: paid products may bundle licensed stock libraries, cloud capacity, collaboration or hosted AI credits. XL-VID should target comparable editing capability where technically and legally feasible, but must not copy proprietary assets, UI artwork, model weights, trademarks or subscription entitlements. Build original tools and support user-owned/licensed assets. Do not promise cloud/stock/AI services without a separately approved provider, cost and licensing plan.

## 2. Feature status and priority vocabulary

- **P0 — Foundation:** necessary for a safe usable first release.
- **P1 — Professional core:** required for a credible editing/processing workflow.
- **P2 — Advanced:** high-value pro workflow capability.
- **P3 — Specialist / research:** complex, hardware-heavy or niche capability.
- **EXT:** supplied through a separately installed skill/backend/asset pack.
- **AI-OPT:** optional, user-invoked model/provider; never a core dependency.
- **PLATFORM:** must be capability-probed and can vary by runtime.
- **RESEARCH:** architecture/prototype/benchmark required before commitment.

Delivery labels:
- Core deterministic; Extension; AI/model-dependent; Backend-dependent; Runtime-limited; Research.
- Each feature implementation ticket must record: feature ID, user story, UX states, schema/API impact, dependencies, resource profile, licensing, platforms, failure cases, tests, documentation and acceptance evidence.

## 3. XL EDIT — media ingest and project management

| ID | Feature | Priority | Notes |
|---|---|---:|---|
| MED-001 | Import video, audio, stills, image sequences, subtitles | P0 | Backend/container dependent |
| MED-002 | Media probe: streams, codecs, duration, timebase, frame rate, VFR, resolution, pixel format, rotation, color/audio metadata | P0 | FFprobe |
| MED-003 | Media bins, folders, smart bins, tags, ratings, favorites | P1 | Project metadata |
| MED-004 | Search, filter, sort, metadata columns, duplicate detection | P1 | Fingerprints/checksums |
| MED-005 | Offline media detection, relink and path remapping | P0 | Never silently substitute |
| MED-006 | Ingest copy, checksum verification, project media collection | P1 | User chooses copy/link |
| MED-007 | Thumbnails, filmstrips, waveforms, preview cache | P0 | Background jobs |
| MED-008 | Proxy and optimized media generation/switching | P1 | Low-resource editing |
| MED-009 | Media markers, notes, source in/out, subclips | P2 | Media organization |
| MED-010 | Metadata presets and custom columns | P2 | Extensible schema |
| MED-011 | Project archive/collect/consolidate | P2 | Relinkable portable package |
| MED-012 | Multi-user media review and shared bins | P3 | Cloud/collaboration not in MVP |

## 4. XL EDIT — timeline and editing tools

| ID | Feature | Priority | Notes |
|---|---|---:|---|
| TIM-001 | Multi-track timeline with independent video/audio tracks | P0 | Core |
| TIM-002 | Independent text/title, subtitle, image/graphic, overlay, adjustment tracks | P0 | Separate editable objects |
| TIM-003 | Rational timebase, frame index, timecode and frame stepping | P0 | No float seconds as canonical time |
| TIM-004 | Select, move, split, trim, delete, duplicate, copy/paste | P0 | Undoable commands |
| TIM-005 | Insert, overwrite, append, lift/extract and ripple delete | P1 | Edit modes |
| TIM-006 | Ripple, roll, slip and slide trim tools | P1 | Professional trim semantics |
| TIM-007 | Snapping, magnetic alignment, track targeting, sync locks | P0 | User-configurable |
| TIM-008 | Track lock, mute, solo, visibility, enable, reorder, height | P0 | Per-track controls |
| TIM-009 | Linked audio/video and detach/reattach | P1 | Sync metadata |
| TIM-010 | Markers, ranges, in/out, loop playback, timeline notes | P1 | Export range |
| TIM-011 | Grouping, compound clips, nested sequences | P2 | Project graph |
| TIM-012 | Multicam sync and angle switching | P2 | Audio/timecode sync |
| TIM-013 | Speed change, reverse, freeze frame, speed ramp curves | P1 | Optical-flow optional |
| TIM-014 | Transform, crop, position, scale, rotation, anchor, opacity | P0 | Keyframe capable |
| TIM-015 | Frame-accurate jog/shuttle and keyboard shortcuts | P1 | Touch/keyboard mapping |
| TIM-016 | Timeline versions, history, undo/redo, autosave, crash recovery | P0 | Durable command history |
| TIM-017 | Mixed frame rate/resolution sequences | P1 | Explicit conform policy |
| TIM-018 | VFR media timestamp mapping and CFR conform | P1 | Avoid silent drift |
| TIM-019 | Nested timeline audio/video compositing | P2 | Render graph |
| TIM-020 | Timeline comparison, version snapshots and restore | P2 | Non-destructive |

## 5. XL EDIT — titles, captions and graphics

| ID | Feature | Priority | Notes |
|---|---|---:|---|
| TXT-001 | Independent editable text/title clips | P0 | Separate track |
| TXT-002 | Font, weight, size, color, alignment, spacing, stroke, shadow, background | P0 | Font fallback |
| TXT-003 | Position, safe areas, anchors, rotation and transform | P0 | Keyframe support |
| TXT-004 | Lower thirds, callouts, end cards and title templates | P1 | Asset packs |
| TXT-005 | Animated text, per-word/character animation and presets | P2 | Motion engine |
| TXT-006 | Subtitle import/export: SRT, VTT, ASS/SSA | P1 | Format validation |
| TXT-007 | Per-cue timing, styling, line breaks, positioning and track editing | P1 | Editable cues |
| TXT-008 | Burn-in, sidecar and muxed subtitle export | P1 | Container support |
| TXT-009 | Caption safe-area and platform layout presets | P1 | Responsive output |
| TXT-010 | Motion graphics/vector animation integration | P3 | EXT/RESEARCH |
| TXT-011 | RTL, Indic scripts, Unicode shaping and font fallback | P0 | Internationalization |
| TXT-012 | Animated stickers, emojis and overlay packs | P2 | Licensed assets |

## 6. XL EDIT — effects, compositing and motion graphics

| ID | Feature | Priority | Notes |
|---|---|---:|---|
| VFX-001 | Typed effect stack per clip/track/sequence | P1 | Enable/reorder/copy/paste |
| VFX-002 | Transitions: cut, dissolve, fade, wipe, slide, push | P1 | Core presets |
| VFX-003 | Keyframes: linear, hold, Bezier/ease curves | P1 | Typed parameters |
| VFX-004 | Blend modes and alpha compositing | P1 | Backend support |
| VFX-005 | Shape masks, feather, invert, tracking attachment | P2 | GPU/backend dependent |
| VFX-006 | Chroma key and luma key | P1 | Green/blue screen |
| VFX-007 | Blur, sharpen, glow, vignette, noise/grain, distortion | P1 | Filter pack |
| VFX-008 | Stabilization and rolling-shutter correction | P2 | Analysis pass |
| VFX-009 | Motion/object tracking | P2 | Optional backend/AI |
| VFX-010 | Corner pin, perspective transform and planar tracking | P2 | Advanced compositing |
| VFX-011 | Optical-flow frame interpolation and motion blur | P2 | High resource |
| VFX-012 | Speed effects, reverse, freeze, boomerang | P1 | Deterministic |
| VFX-013 | Adjustment layers and reusable effect presets | P2 | Project graph |
| VFX-014 | Node-based compositing/graph editor | P3 | Research; separate engine |
| VFX-015 | 2D/3D motion graphics and particle systems | P3 | Extension/research |
| VFX-016 | Background removal/object isolation | P2 | AI-OPT or specialist backend |
| VFX-017 | Effect dependency/license/compatibility checker | P0 | No silent substitution |

## 7. XL EDIT — color management and grading

| ID | Feature | Priority | Notes |
|---|---|---:|---|
| COL-001 | Exposure, contrast, lift/gamma/gain or equivalent primary controls | P1 | Defined color pipeline |
| COL-002 | White balance, temperature, tint, saturation, vibrance | P1 | |
| COL-003 | Curves, channel mixer, hue/sat controls | P2 | |
| COL-004 | LUT import/application (.cube and validated formats) | P1 | License/metadata |
| COL-005 | Histogram, waveform, vectorscope, RGB parade | P2 | Scope correctness |
| COL-006 | Clip/sequence color-space metadata and transform policy | P1 | Color management |
| COL-007 | HDR transfer functions, 10-bit and high-bit-depth workflow | P3 | Hardware/backend gated |
| COL-008 | RAW camera workflow | P3 | Format-specific |
| COL-009 | Shot matching and reference stills | P2 | Manual first |
| COL-010 | Node-based grading and advanced qualifiers | P3 | Research |
| COL-011 | Color render parity tests and metadata validation | P0 | Required before claiming color accuracy |

## 8. XL EDIT — audio post-production

| ID | Feature | Priority | Notes |
|---|---|---:|---|
| AUD-001 | Independent audio tracks, waveforms, gain and fades | P0 | |
| AUD-002 | Clip/track volume and pan automation/keyframes | P1 | |
| AUD-003 | Track mixer, meters, mute/solo and routing | P1 | |
| AUD-004 | Buses/submixes and master output | P2 | |
| AUD-005 | EQ, compressor, limiter, gate, normalization | P1 | |
| AUD-006 | Noise reduction and voice enhancement | P2 | DSP/AI-OPT |
| AUD-007 | Reverb, delay, stereo width and voice effects | P2 | |
| AUD-008 | Ducking and dialogue/music balance | P1 | |
| AUD-009 | Voiceover recording and punch-in | P2 | Device permissions |
| AUD-010 | Audio sync, channel mapping, dual mono and multichannel | P1 | |
| AUD-011 | Sample-accurate edit boundaries and audio clock | P1 | |
| AUD-012 | Stem separation and source separation | P3 | AI-OPT |
| AUD-013 | Loudness meters and delivery targets | P2 | Standards-aware |
| AUD-014 | Audio-only export and mixdown | P1 | |

## 9. XL EDIT — preview, performance and export

| ID | Feature | Priority | Notes |
|---|---|---:|---|
| PRE-001 | Source/program monitor, playback, frame step, timecode | P0 | |
| PRE-002 | Proxy, half/quarter preview resolution and cache | P0 | |
| PRE-003 | Dropped-frame/performance indicator | P1 | |
| PRE-004 | Background thumbnail/waveform/proxy generation | P1 | Bounded jobs |
| PRE-005 | Preview/final render parity test suite | P0 | Explicit accepted differences |
| EXP-001 | Export presets for landscape, portrait, square and custom | P0 | |
| EXP-002 | Container, codec, profile, bitrate/quality, resolution, FPS | P0 | Capability gated |
| EXP-003 | Audio codec, sample rate, channels, loudness | P1 | |
| EXP-004 | Color tags, pixel format, HDR metadata, subtitles, chapters | P2 | Backend gated |
| EXP-005 | Render queue, concurrent/sequential scheduling, progress | P0 | |
| EXP-006 | Pause/cancel/retry and resumable operation classes | P1 | Not all encoders resume |
| EXP-007 | Output validation, stream probe and file integrity | P0 | |
| EXP-008 | Watermark policy, metadata and filename templates | P1 | User-controlled |
| EXP-009 | Batch/range export and multiple deliverables | P1 | |
| EXP-010 | Render logs, reproducibility manifest and version capture | P1 | |

## 10. XL CLIP — batch media processing

| ID | Feature | Priority | Notes |
|---|---|---:|---|
| BATCH-001 | Current-folder and recursive scan, include/exclude filters | P0 | |
| BATCH-002 | Media probe, compatibility classification and dry-run | P0 | |
| BATCH-003 | Typed operation/profile/recipe selection | P0 | |
| BATCH-004 | Per-file independent persistent queue | P0 | |
| BATCH-005 | Transcode, remux, trim, resize, crop, pad, rotate, FPS convert | P0 | |
| BATCH-006 | Extract/convert/normalize audio and loudness | P1 | |
| BATCH-007 | Watermark, overlay, subtitle burn/mux, proxy | P1 | |
| BATCH-008 | Naming templates, folder structure, collision policy | P0 | |
| BATCH-009 | Resource-aware concurrency and per-operation budgets | P0 | |
| BATCH-010 | Retry, skip, pause, cancel, checkpoints and restart recovery | P0 | |
| BATCH-011 | Output verification and CSV/JSON reports | P0 | |
| BATCH-012 | Recipe variables and media-role mapping from XL EDIT | P1 | |
| BATCH-013 | Watch folders / scheduled folder processing | P2 | Explicit user opt-in |
| BATCH-014 | Parallel job groups and priority queue | P2 | Runtime gated |
| BATCH-015 | Compare source/output metadata and quality diagnostics | P2 | |
| BATCH-016 | Failure isolation and quarantine of invalid inputs | P1 | Never block unrelated jobs |

## 11. Advanced mobile editing feature set

Mobile is a first-class responsive workspace, not a reduced desktop screenshot. Implement the following in tiers based on device capability and screen size:

### Mobile Core (P0/P1)
- Touch-first multi-track timeline with pinch zoom, horizontal scroll, snap, frame nudge, trim handles and track selection.
- Separate video, audio, title/text, subtitle, image/overlay tracks in a compact/toggleable track view.
- Frame-accurate jog controls, split, ripple trim, reorder, undo/redo and autosave.
- Portrait/landscape/square project presets; rotate/crop/scale/position and speed control.
- Keyframe editor for position, scale, rotation, opacity, volume and supported effects.
- Text/title templates, custom fonts, captions, subtitle timing and safe-area guides.
- Audio waveform, voiceover capture, music/SFX, volume envelopes, ducking and basic EQ.
- LUT/filter presets, basic color controls, chroma key and blend modes where backend permits.
- 1080p export baseline where the device/backend passes preflight; 4K/60fps only when verified.
- Draft recovery, low-memory preview, proxy media and export queue.
- Project review, diagnostics and XL CLIP job monitoring.

### Mobile Pro (P2)
- Multiple overlay/layer tracks, nested/compound clips where UI can expose them clearly.
- Curve-based speed ramps, freeze/reverse, motion tracking, stabilization, masks and advanced keyframes.
- Advanced audio mixer, voice enhancement/noise reduction, vocal isolation as optional processing.
- Multi-layer titles, animated captions, per-word animation and reusable templates.
- LUT import, scopes where viewport allows, shot matching and advanced compositing.
- Multicam sync/editing where device resources and interaction design justify it.
- External display/keyboard/controller workflows where runtime supports them.
- Local proxy/offline workflow, project archive, transfer between mobile and desktop.

### Mobile AI-Optional (P2/P3)
- On-device speech-to-text, auto captions, translation, speaker labels.
- Silence/filler-word detection, scene/shot detection, beat markers.
- Background/object removal, tracking assist, denoise, super-resolution and frame interpolation.
- Smart reframe and subject tracking.
- AI tools must be explicit, reviewable, optional, model/runtime licensed and preflighted for RAM/thermal cost. Cloud AI is a separately approved integration and must disclose upload, price and privacy implications.

### Mobile premium-service parity (P2/P3)
- Asset/template browser with user-imported and properly licensed packs.
- Brand kits: logo, colors, fonts, intro/outro and reusable presets.
- Cloud sync/collaboration/review only as an optional service with cost, auth, storage and conflict-resolution design.
- Cross-device project handoff via portable project package and media relinking.
- No imitation or redistribution of proprietary paid templates, stock libraries, fonts or effects.

## 12. Optional AI and automation catalogue

| ID | Capability | Class | Notes |
|---|---|---|---|
| AI-001 | Speech recognition/transcription | AI-OPT | Offline model option |
| AI-002 | Subtitle draft/alignment/translation | AI-OPT | Human review |
| AI-003 | VAD, silence and filler-word detection | AI-OPT | |
| AI-004 | Scene/shot/face/speaker detection | AI-OPT | |
| AI-005 | Smart reframe and tracking proposals | AI-OPT | |
| AI-006 | Denoise, speech enhancement, source separation | AI-OPT | |
| AI-007 | Super-resolution/interpolation | AI-OPT | Heavy runtime |
| AI-008 | Beat/tempo detection and marker suggestions | AI-OPT | |
| AI-009 | Media semantic search/tag suggestions | AI-OPT | |
| AI-010 | Story Edit Plan generation | External controller/AI | User approval |
| AI-011 | Text-to-image/video generation | External provider only | Never pretend built-in if absent |
| AI-012 | Voice generation/cloning | External/local model | Consent and legal safeguards |

## 13. Cross-cutting professional capabilities

- Internationalization, Unicode/RTL/Indic typography and subtitle shaping.
- Keyboard shortcut map, touch gestures, accessibility and customizable workspace layouts.
- Project versioning, backups, autosave, crash recovery and schema migrations.
- Plugin/skill/model/asset manager with compatibility, license and checksum verification.
- Capability center, preflight report, structured errors and resource diagnostics.
- Reproducible exports, render manifests and output validation.
- User settings, privacy controls, local-first project/media handling.
- Optional remote collaboration only after security and sync conflict design.
- Documentation, tutorials, sample projects, benchmark fixtures and support matrix.

## 14. Implementation rules

1. Catalogue is not a promise of all features in the first release.
2. Build vertical slices and ship in dependency order; every feature is an independently tracked work package.
3. P0 safety, project integrity, media compatibility and timeline contracts precede advanced effects.
4. Mobile feature support is determined per operation/device/runtime; no arbitrary 4K/60fps or background-render guarantee.
5. Avoid implementing a second timeline model for mobile; use the same domain commands with an adaptive touch UI.
6. Each feature must have a capability probe, preflight rule, structured errors, tests and a documented fallback.
7. Keep deterministic tools available without AI; models and cloud providers remain optional.
8. Keep asset licensing and FFmpeg/codec redistribution review as release blockers.
