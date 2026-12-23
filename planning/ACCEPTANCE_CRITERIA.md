# XL-VID Acceptance Criteria

## Product and workspaces
- [ ] XL EDIT and XL CLIP have separate purpose-built interfaces and a persistent compact switcher.
- [ ] Workspace switching preserves project/job context and warns before discarding unsaved changes.
- [ ] UI is polished, accessible, resizable and responsive; mobile layouts disclose their reduced editing scope.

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

## AI and controller
- [ ] No AI model is required for editing, processing, project validation or rendering.
- [ ] Optional small models are independently installed, loaded on demand and invoked explicitly by the user.
- [ ] AI outputs are reviewable and never silently mutate timeline/project state.
- [ ] API supports typed project, timeline, batch, render and story-plan commands.
- [ ] Controller tokens are scoped; all mutations are validated and audited; no arbitrary shell/filesystem access.
- [ ] Story Edit Plan validation, storyboard preview, approval and editable project conversion work.

## Extensions
- [ ] Skills, model adapters, model packs, asset packs, styles and backends have separate versioned contracts.
- [ ] Discovery never executes third-party code; executable activation requires approval and isolation.
- [ ] Checksums, licenses, dependencies, compatibility and resource needs are checked.
- [ ] Missing optional dependencies disable only affected features.

## Platform and reliability
- [ ] Core has no hardcoded runtime paths or OS-specific assumptions.
- [ ] Windows, Linux, Colab and Termux adapters expose actual filesystem, codec, hardware and process capabilities.
- [ ] Android limitations are documented; desktop feature parity is not falsely claimed.
- [ ] Hardware video encoding and AI inference capability are detected separately.
- [ ] Jobs and projects recover after supported interruptions.
- [ ] Logs, errors, diagnostics and reports are actionable.
