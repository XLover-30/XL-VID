# XL-VID Acceptance Criteria

## Product and workspaces
- [ ] XL EDIT and XL CLIP have separate purpose-built workspaces and a persistent switcher.
- [ ] Workspace switching preserves project/job context and warns before discarding unsaved changes.
- [ ] One responsive web app adapts to desktop/tablet/mobile viewports and input methods; no duplicated product UI.
- [ ] Desktop exposes full editing layout; mobile prioritizes supported review/basic controls and job monitoring without claiming desktop parity.
- [ ] Capability status is visible and feature controls explain unavailable states.

## XL EDIT timeline
- [ ] Project supports rational/frame-based timebase and accurate timecode.
- [ ] Video, audio, text/title, subtitle, image/graphic and overlay tracks are independently selectable/editable.
- [ ] Multi-track timeline supports zoom, snapping, playhead, markers, ranges, track lock/mute/solo/visibility.
- [ ] Supported trim, split, move, ripple, roll, slip and slide commands are undoable.
- [ ] Preview, thumbnails, waveforms, proxy/cache and relink workflows function.
- [ ] Text styling/animation and subtitle cue timing/import/export are independently editable.
- [ ] Audio tracks support gain, fades, keyframes, meters and available mixing/effects.
- [ ] Effects/transitions support typed parameters, stacks and keyframes; missing dependencies are explicit.
- [ ] Color tools and scopes accurately disclose backend limitations.
- [ ] Project save/open, autosave, backup, crash recovery and migration are reliable.
- [ ] Export profiles, render queue, progress, cancel, output validation and metadata work.

## XL CLIP
- [ ] Current-folder and recursive scanning with filters and safe path handling.
- [ ] User can preview scan results and per-file planned operations before execution.
- [ ] Direct profiles and XL EDIT recipes work without opening the editor.
- [ ] Per-file jobs persist state, logs, progress, retries, cancellation and resume.
- [ ] One failed file does not stop unrelated jobs by default.
- [ ] Source files are never silently overwritten; outputs are validated and reports exportable.

## Capability detection, preflight and errors
- [ ] Runtime snapshot distinguishes SUPPORTED, LIMITED, UNSUPPORTED and UNKNOWN; measurements include source, timestamp and confidence/quality.
- [ ] Capability is evaluated per operation, backend, media input, parameters and runtime—not by device label alone.
- [ ] Preflight returns READY, READY_WITH_WARNINGS, BLOCKED or NEEDS_USER_DECISION with stable error code, reason and remediation.
- [ ] Unsupported codec/filter/permission/CPU architecture or insufficient disk blocks job start with a clear message.
- [ ] Volatile resources are rechecked immediately before execution; stale probe data is not treated as current.
- [ ] Unknown telemetry is disclosed and conservative policy is applied.
- [ ] UI displays actionable examples such as “এই ডিভাইস/রানটাইমে এই ফিচারটি ব্যবহার করা যাচ্ছে না” with the actual cause and a viable alternative where available.

## Resource safety and recovery
- [ ] Resource budgets cover RAM, temporary disk, CPU/GPU concurrency and model residency.
- [ ] Scheduler uses admission control and does not start work exceeding configured safety budgets.
- [ ] Under pressure, system stops admitting new jobs, reduces concurrency, checkpoints, pauses/cancels at safe boundaries and releases optional resources.
- [ ] Worker isolation and bounded termination prevent a stuck child process from requiring a normal whole-app shutdown.
- [ ] Project/job state is transactionally persisted; restart recovery validates checkpoint and partial output before resume.
- [ ] Tests simulate low memory/disk, worker crash, process kill, app restart and Colab session loss.
- [ ] Documentation explicitly states that OS-level OOM kill, sudden power loss and thermal shutdown cannot always be intercepted; recovery is best-effort.
- [ ] Original media and committed project data remain intact after resource failure.

## AI and controller
- [ ] No AI model is required for editing, processing, validation or rendering.
- [ ] Optional small models are independently installed, loaded on demand and invoked explicitly.
- [ ] Model RAM/VRAM estimate and runtime compatibility are checked before loading.
- [ ] AI outputs are reviewable and never silently mutate project state.
- [ ] API commands are typed, scoped, validated and audited; no arbitrary shell/filesystem access.
- [ ] Story plans validate, preview and convert to editable projects.

## Extensions
- [ ] Skills, model adapters, model packs, asset packs, styles and backends have separate versioned contracts.
- [ ] Discovery never executes third-party code; activation requires approval and isolation.
- [ ] Checksums, licenses, dependencies, compatibility and resource needs are checked.

## Platform and quality
- [ ] Core has no hardcoded runtime paths or OS-specific assumptions.
- [ ] Windows, Linux, Colab and Termux adapters expose actual filesystem, codec, hardware and process capabilities.
- [ ] Android support tier is feature/device-specific; no universal hardware codec or background guarantee.
- [ ] Hardware video encoding and AI inference are detected separately.
- [ ] Desktop/mobile responsive layouts are tested at representative viewport sizes and touch/keyboard/pointer modes.
- [ ] Logs, diagnostics, reports and recovery instructions are actionable.
