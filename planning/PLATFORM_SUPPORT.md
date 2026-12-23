# XL-VID Platform Support Plan

## 1. Platform strategy
Use one repository, one domain/project format and shared application services. Platform differences belong in runtime, storage, process, codec, hardware and lifecycle adapters. Capability is evaluated per device, runtime, operation and media input—not by OS name alone.

## 2. Windows and Linux
Target local execution of the responsive web UI/API, CLI and media engine. Probe the installed FFmpeg/FFprobe build, codecs, filters, hardware encoders/decoders, GPU, memory, storage and permissions. Provide documented install/run scripts and configurable media/cache/model roots.

## 3. Google Colab
Provide notebook launcher and setup workflow. Detect CPU/GPU, session limits, FFmpeg build, ephemeral disk and mounted persistent storage. Clearly distinguish temporary runtime files from persistent storage. Jobs checkpoint where feasible and warn that sessions can terminate. Never imply that notebook RAM, GPU or mounted drive capacity is guaranteed.

## 4. Android / Termux
Support repository cloning and a constrained CLI/backend path where dependencies are available. Provide responsive browser access for supported local operations. Respect Android storage permissions, Termux private filesystem, external-storage limitations, process/background restrictions, thermal limits, memory, battery and device-specific codec support.

Before an operation, check CPU architecture/instruction support, available memory and storage, FFmpeg build/filters/codecs, read/write permissions, background execution constraints and whether the requested operation has a compatible implementation. Runtime telemetry such as thermal state or available memory may be unavailable or approximate; mark such signals as unknown rather than inventing a value.

Heavy exports may be slow or interrupted. Hardware codec/MediaCodec availability must be probed per device and never assumed. Full desktop-grade multi-track editing, all codecs, hardware acceleration and uninterrupted background rendering are not guaranteed on phones. Android support levels are feature-specific: supported, limited/degraded, unsupported or unknown.

## 5. Responsive web UI: one product, adaptive layouts
The same web application serves desktop, tablet and phone. It is not two separately maintained UIs. Use responsive layout breakpoints plus input-capability detection (touch, pointer, keyboard) and runtime capabilities.

- **Desktop mode:** full XL EDIT workspace with dockable panels, source/program viewers, inspector, media bins and dense multi-track timeline; full XL CLIP queue and batch configuration.
- **Tablet mode:** adaptive panels, collapsible docks, touch-friendly timeline navigation and inspector sheets; editing scope depends on viewport and device capability.
- **Mobile mode:** compact navigation, stacked panels, bottom sheets, large touch targets and simplified controls. Prioritize media review, project inspection, simple trims/text/audio adjustments where supported, XL CLIP job monitoring, queue controls and diagnostics. Dense multi-track editing is not promised on small screens.
- Preserve the same project model, commands, permissions and validation rules across layouts. A UI control being visible does not imply the runtime can execute its operation.

Responsive layout must not be used as a substitute for hardware capability detection. A powerful phone may still lack a codec or API; a desktop browser may be connected to a constrained remote runtime.

## 6. Runtime capability contract
Expose a versioned capability snapshot with:
- Platform/runtime identity, app/backend versions, CPU architecture, logical cores and detectable instruction sets.
- Total/available memory where measurable, app memory budget where known, disk free space and writable roots.
- GPU/VRAM and compute runtime separately from hardware video encoder/decoder availability.
- FFmpeg version/build configuration, demuxers, muxers, codecs, filters, pixel formats and relevant device accelerators.
- File permissions, storage persistence, background execution/lifecycle constraints and network availability.
- Optional model runtimes, model compatibility, estimated memory needs and supported quantization.
- Signal source, timestamp, confidence/quality and unknown/unavailable state for each measurement.

Capability states: SUPPORTED, LIMITED, UNSUPPORTED, UNKNOWN. Report per operation and per input; do not infer universal support from one successful probe.

## 7. Preflight and runtime safety
Every potentially expensive operation must pass preflight validation before it enters RUNNING:
1. Validate input readability, media probe and requested parameters.
2. Resolve backend/codec/filter/extension dependencies.
3. Estimate memory, temporary disk, compute and expected concurrency conservatively.
4. Compare estimates with configurable safety budgets and platform limits.
5. Return READY, READY_WITH_WARNINGS, BLOCKED or NEEDS_USER_DECISION with structured reasons.
6. Recheck critical resources immediately before execution; runtime conditions may have changed.

During execution, monitor available resource signals at a bounded interval. On pressure, reduce concurrency, pause admission of new jobs, checkpoint at safe boundaries, pause or cancel safely where supported, and notify the user. Never claim a hard memory guarantee. If the OS forcibly terminates the process, recovery is based on persisted checkpoints and last committed state, not on catching the termination event.

## 8. Portability requirements
- No hardcoded /content, drive-letter or Android-specific paths in core.
- Use URI/path abstractions and configurable roots.
- Keep project, recipe, manifest and story-plan schemas portable and versioned.
- Provide platform-specific dependency locks and smoke tests.
- Preserve user data across upgrades; never store projects only in ephemeral cache.
- Capability and safety decisions must be logged with runtime/backend version and timestamp.
