# XL-VID Technical Readiness Review

## 1. Review scope and verdict
This review checks whether the current product plan's terminology and component boundaries fit a technically coherent implementation. It is a planning review, not an implementation audit: no code has been run and no feature is claimed as implemented.

**Verdict:** the core product direction is technically coherent. XL EDIT, XL CLIP, a canonical project model, render graph, FFmpeg/FFprobe backend, optional AI adapters and portable runtime adapters fit together. The plan needed more explicit contracts for capability detection, preflight, structured errors, resource supervision, interruption recovery and responsive UI. These are now specified in companion documents and the roadmap.

## 2. Terminology and responsibility check
| Term | Correct responsibility | Boundary / clarification |
|---|---|---|
| Project / Sequence / Timeline | Canonical non-destructive edit data | Persist rational timebase/frame indices; UI timecode is not the storage format. |
| Track / Clip / Timeline Object | Independently editable media or graphic objects | Text/subtitle/audio/video remain distinct object/track types. |
| Render Graph | Typed execution plan derived from project | Not the project file and not raw FFmpeg command strings. |
| Preview Engine | Interactive, latency-oriented playback path | May use proxies, reduced resolution and cached frames; not necessarily final-render identical unless validated. |
| Render Engine | Deterministic export path | Resolves graph nodes to backend operations, validates outputs and records settings/versions. |
| Media Backend | Probe/decode/filter/encode/mux implementation | FFmpeg/FFprobe primary; optional specialized backends behind adapters. |
| Runtime Adapter | OS/runtime storage/process/hardware/lifecycle integration | Does not contain product editing rules. |
| Capability Snapshot | Versioned observations about runtime/device/backend | Values can be unknown or stale; include source, timestamp and quality. |
| Operation Capability | Decision for one operation + inputs + parameters | Do not infer from device class alone. |
| Preflight | Checks whether a planned operation may safely start | Static dependency checks plus volatile resource recheck. |
| Resource Supervisor | Budgeting, admission control and pressure response | Best-effort; cannot guarantee prevention of OS-level termination. |
| Job Scheduler | Queue ordering, concurrency and persisted job states | Resource supervisor provides limits; scheduler enforces them. |
| Checkpoint / Recovery | Durable safe restart state | Not every codec/render operation supports mid-stream resume; restart individual file when necessary. |
| Responsive UI | Same app shell adapting to viewport/input | UI layout and backend feature availability are separate decisions. |

## 3. Technical consistency findings
### Strongly aligned
- A single canonical project/timeline model can serve editor UI, recipe bridge, story plans and typed API.
- Rational timebase/frame indices are the correct direction for frame-accurate editing; floating-point seconds should remain presentation/conversion values.
- Render graph separation avoids coupling project data to FFmpeg command syntax.
- XL EDIT and XL CLIP share media/render services but retain distinct interaction models.
- Optional model packs and adapters keep core workflows AI-independent.
- Platform-specific storage/process/codec behavior belongs in adapters, not core domain logic.

### Clarifications now required
- Preview and final rendering are separate execution paths with explicit parity tests for supported effects, timing and color/audio behavior.
- Variable-frame-rate media needs a documented ingest/time mapping policy; do not silently reinterpret timestamps as constant frame rate.
- Codec availability is a combination of container demux/mux, decoder/encoder, pixel format, filter graph and build options—not just a codec name.
- GPU compute, AI inference and hardware video encode/decode are independent capability dimensions.
- Capability is per operation and input; “Android supported” is too coarse.
- A resource estimate is not a guarantee. Reserve headroom and use staged degradation/recovery.
- Process interruption recovery must not claim arbitrary FFmpeg jobs can resume at an exact frame. Resume only when the operation provides a validated checkpoint; otherwise restart the affected file.
- Responsive layout does not make every operation possible on a phone. Disable or explain unsupported features using backend preflight.

## 4. Recommended execution boundaries
1. **Domain:** immutable/versioned project schema, timeline commands, rational timebase, recipe and story plan.
2. **Application:** use cases for import, edit, preflight, queue, render, recovery and export.
3. **Media services:** probe, preview, render, waveform, thumbnail and proxy services.
4. **Runtime services:** capability probes, storage/process adapters and resource telemetry.
5. **Safety services:** error catalog, resource budgets, scheduler admission control, checkpoint manager and recovery coordinator.
6. **Presentation:** one responsive web UI with XL EDIT and XL CLIP workspaces, diagnostics and accessible status messaging.

## 5. Open decisions that must be closed in Phase 0
- Web framework and component/design system.
- Timeline interaction and rendering strategy (DOM/canvas/WebGL/WebGPU choice must be benchmarked, not assumed).
- Preview playback pipeline and audio/video synchronization approach.
- Project file serialization, schema migrations and asset path/relocation policy.
- VFR ingest policy, frame-rate conversion and audio clock/synchronization rules.
- Supported codec/container/filter matrix and FFmpeg redistribution/licensing policy.
- Audio mixer/monitoring architecture and supported channel layouts.
- Color-management baseline and HDR/RAW/high-bit-depth boundaries.
- Windows/Linux/Colab/Termux packaging and dependency strategy.
- Android browser-to-backend topology, permissions and foreground lifecycle model.
- Checkpoint granularity for each operation class; some operations will be restart-only.
- Extension sandbox/trust model and model-pack license policy.

## 6. Initial implementation strategy
Do not build the entire commercial-NLE feature list in one pass. First prove a vertical slice: import/probe one file → create project/sequence → add independent video/audio/text tracks → frame-accurate trim → preview → save/reopen → render → validate output. In parallel, prove XL CLIP: folder scan → preflight → one deterministic operation → persistent job → output verification → report. Test both on desktop first, then exercise the same contracts through mobile layout and constrained runtime fixtures.

## 7. Readiness gate
The plan is ready to move into implementation planning once Phase 0 decisions are approved and the vertical-slice scope is frozen. Production coding remains gated on explicit user approval. This review does not assert feature implementation or commercial-editor parity.
