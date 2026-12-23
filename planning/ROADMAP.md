# XL-VID Product and Engineering Roadmap

**Status: Planning baseline. No implementation has started or been authorized.** This roadmap describes the complete intended product capability, with dependency-ordered engineering releases. Release boundaries organize delivery; they do not remove any capability from the product vision.

## Workstream A — Product contracts and foundations
- Finalize project/timeline/timebase schema, media references, effect graph, recipe and Story Edit Plan.
- Define runtime capability contract, storage adapters, extension manifests, API schemas and security model.
- Establish tests, logging, migrations, packaging and build matrix.
**Exit:** portable project can be created, validated, saved and reopened; runtimes report capabilities accurately.

## Workstream B — XL EDIT core
- Media ingest/probing, bins, preview, thumbnails and waveforms.
- Multi-track timestamp/frame-accurate timeline with separate video/audio/text/subtitle/graphic tracks.
- Core clip editing, transforms, basic effects/transitions, audio controls, titles/subtitles.
- Non-destructive save/open, undo/redo, autosave/recovery and basic export.
**Exit:** user can manually create, save, reopen and render a multi-track edit without AI.

## Workstream C — Professional editing depth
- Advanced trim modes, nested sequences, grouping, multicam/sync, proxy/cache, markers and keyboard customization.
- Keyframe curves, compositing/masks/keying, stabilization/tracking where backend permits.
- Color controls/scopes/LUT workflow and expanded audio mixer/effects.
- Render queue, delivery presets, metadata and robust export validation.
**Exit:** documented feature matrix is implemented or explicitly marked backend/platform-dependent.

## Workstream D — XL CLIP processing
- Folder scanner, media classification, profiles, typed operations, dry-run and mapping preview.
- Persistent job queue, independent jobs, concurrency controls, retry/resume/checkpoint and reports.
- Output collision, atomic finalization and validation.
**Exit:** batch suite recovers from interruption and processes mixed supported media safely.

## Workstream E — Recipe and workflow bridge
- Publish XL EDIT sequences as versioned recipes with fixed/variable parameters and role mapping.
- Validate dependencies, map input media and send recipe to XL CLIP.
- Reusable styles and workflow presets.
**Exit:** compatible recipe applies to multiple inputs with pinned dependencies.

## Workstream F — Extension and optional AI ecosystem
- Skill/operation and backend contracts; asset packs; extension manager.
- Optional model adapters and independently installed model packs.
- User-invoked speech-to-text, VAD/silence/scene detection, subtitle alignment and smart reframing where models fit target hardware.
- Permissions, integrity, license, compatibility, on-demand loading and rollback.
**Exit:** adding/removing an optional model or skill does not break ordinary editing.

## Workstream G — Story-to-Video and controller API
- Versioned Story Edit Plan schema, storyboard and timeline preview.
- Typed project/timeline/batch/render APIs, auth/scopes, audit and reference SDK.
- Validate with mock and multiple controller clients.
**Exit:** user can approve a script-derived plan and render an editable project without a bundled AI model.

## Workstream H — Cross-platform delivery
- Windows/Linux local server, Google Colab launcher/notebook, Android Termux CLI/backend and responsive browser access.
- Runtime-specific dependencies, codecs, storage permissions, background process behavior and capability reporting.
- Packaging, documentation, performance/security regression matrix.
**Exit:** published support matrix distinguishes fully supported, limited and unsupported features per runtime/device.

## Release governance
Every workstream has design review, tests, migration notes, docs and acceptance sign-off. No implementation begins until the planning baseline and open technical decisions are approved. Feature completeness is measured against the feature matrix, not against a marketing claim of parity with commercial NLEs.
