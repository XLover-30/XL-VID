# XL-VID Extension Ecosystem Plan

## Extension categories
- **Skill/Operation:** typed deterministic media operation or effect implementation.
- **AI Model Adapter:** task interface/runtime integration, separate from weights.
- **Model Pack:** independently installed weights, tokenizer/config and metadata.
- **Asset Pack:** fonts, LUTs, transitions, title templates, overlays, animation presets, sound effects and other data-only resources.
- **Style/Workflow:** declarative combination of operations, settings and assets.
- **IO Adapter / Render Backend:** import/export or renderer integration behind stable contracts.

## Optional small AI capabilities
Potential user-invoked tools: speech-to-text, subtitle alignment, voice activity/silence detection, scene/shot detection, speaker segmentation, lightweight denoise, smart reframing and search/tag suggestions. Each capability must declare task, model/runtime, quantization, CPU/GPU needs, RAM/VRAM estimate, license, language support, accuracy limitations and offline/network behavior. Models load on demand and never silently download.

## Lifecycle
Inspect → validate manifest → verify checksum/license/dependencies → install → user approval → enable → configure → update/rollback/disable/uninstall. Discovery must not execute code. Asset packs are data-only. Executable extensions require explicit approval and process isolation.

## Compatibility
Manifests declare stable IDs, semantic version, XL-VID API compatibility, runtime/OS, media types, capabilities, dependencies, permissions, checksums, source and license. Recipes and batch runs pin exact dependency versions.

## Safety
No extension may gain unrestricted filesystem, network or shell access by default. Missing optional models/assets disable only dependent features. Removing an extension must not destroy projects; missing dependencies are surfaced with relink/replace options.

## Acceptance
- Import a compatible skill/asset/model pack independently.
- Reject incompatible or checksum-invalid packages.
- No executable code runs during discovery.
- Removing optional model packs does not break ordinary editing/rendering.
- Project and batch runs preserve dependency versions.
