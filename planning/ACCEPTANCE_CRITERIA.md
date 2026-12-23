# XL-VID Acceptance Criteria

## Product and responsive UI
- [ ] XL EDIT and XL CLIP have separate purpose-built workspaces and persistent switcher.
- [ ] One responsive web app adapts to desktop/tablet/mobile viewports and pointer/touch/keyboard input.
- [ ] Desktop exposes full editing layout; mobile prioritizes supported review/basic edit and job monitoring without claiming desktop parity.
- [ ] Capability status is visible; unavailable controls explain cause and remediation.
- [ ] All viewports use the same project model, commands and validation semantics.

## XL EDIT timeline and media
- [ ] Project uses rational/frame-based timebase and accurate timecode.
- [ ] Video, audio, text/title, subtitle, image/graphic and overlay tracks are independently selectable/editable.
- [ ] Multi-track timeline supports zoom, snapping, playhead, markers, ranges, track lock/mute/solo/visibility.
- [ ] Supported trim, split, move, ripple, roll, slip and slide commands are undoable.
- [ ] Preview, thumbnails, waveforms, proxy/cache and relink workflows function.
- [ ] Text styling/animation and subtitle cue timing/import/export are independently editable.
- [ ] Audio tracks support gain, fades, keyframes, meters and available mixing/effects.
- [ ] Effects/transitions support typed parameters, stacks and keyframes; missing dependencies are explicit.
- [ ] Color tools/scopes disclose backend and color-management limitations.
- [ ] Project save/open, autosave, backup, crash recovery and migration are reliable.
- [ ] Export profiles, render queue, progress, cancel, output validation and metadata work.

## XL CLIP
- [ ] Current-folder and recursive scanning with filters and safe path handling.
- [ ] User can preview scan results and per-file planned operations before execution.
- [ ] Direct profiles and XL EDIT recipes work without opening the editor.
- [ ] Per-file jobs persist state, logs, progress, retries, cancellation and resume.
- [ ] One failed file does not stop unrelated jobs by default.
- [ ] Source files are never silently overwritten; outputs are validated and reports exportable.

## Professional feature catalogue governance
- [ ] Every catalogue item has a stable feature ID, priority, dependencies, delivery class and acceptance criteria.
- [ ] Each implementation ticket declares target platforms, backend/codec needs, resource profile, UX states, error paths, tests and documentation.
- [ ] P2/P3 and research items remain in the backlog when deferred; catalogue is not misrepresented as shipped.
- [ ] Premium workflows use original implementation and properly licensed assets; proprietary paid content is not copied.
- [ ] One work package is implemented, tested, documented and accepted before the next begins.

## Capability detection, preflight and errors
- [ ] Runtime snapshot distinguishes SUPPORTED, LIMITED, UNSUPPORTED and UNKNOWN; measurements include source, timestamp and confidence/quality.
- [ ] Capability is evaluated per operation, backend, media input, parameters and runtime—not by device label alone.
- [ ] Preflight returns READY, READY_WITH_WARNINGS, BLOCKED or NEEDS_USER_DECISION with stable error code, reason and remediation.
- [ ] Unsupported codec/filter/permission/CPU architecture or insufficient disk blocks job start with a clear message.
- [ ] Volatile resources are rechecked immediately before execution; stale probe data is not treated as current.
- [ ] Unknown telemetry is disclosed and conservative policy is applied.
- [ ] UI displays actionable messages in the user's language with cause and viable alternative where available.

## Resource safety and recovery
- [ ] Resource budgets cover RAM, temporary disk, CPU/GPU concurrency and model residency.
- [ ] Scheduler uses admission control and does not start work exceeding configured safety budgets.
- [ ] Under pressure, system stops admitting new jobs, reduces concurrency, checkpoints, pauses/cancels at safe boundaries and releases optional resources.
- [ ] Worker isolation and bounded termination prevent a stuck child process from requiring normal whole-app shutdown.
- [ ] Project/job state is transactionally persisted; restart recovery validates checkpoint and partial output before resume.
- [ ] Tests simulate low memory/disk, worker crash, process kill, app restart and Colab session loss.
- [ ] Documentation states OS-level OOM kill, sudden power loss and thermal shutdown cannot always be intercepted; recovery is best-effort.
- [ ] Original media and committed project data remain intact after resource failure.

## AI, extensions and controller
- [ ] No AI model is required for editing, processing, validation or rendering.
- [ ] Optional small models are independently installed, loaded on demand and invoked explicitly.
- [ ] Model RAM/VRAM estimate and runtime compatibility are checked before loading.
- [ ] AI outputs are reviewable and never silently mutate project state.
- [ ] Extensions have separate versioned contracts, license/checksum validation and explicit executable activation.
- [ ] API commands are typed, scoped, validated and audited; no arbitrary shell/filesystem access.
- [ ] Story plans validate, preview and convert to editable projects.

## Platform and quality
- [ ] Core has no hardcoded runtime paths or OS-specific assumptions.
- [ ] Windows, Linux, Colab and Termux adapters expose actual filesystem, codec, hardware and process capabilities.
- [ ] Android support tier is feature/device-specific; no universal hardware codec or background guarantee.
- [ ] Hardware video encoding and AI inference are detected separately.
- [ ] Desktop/mobile responsive layouts are tested at representative viewport sizes and input modes.
- [ ] Logs, diagnostics, reports and recovery instructions are actionable.
