# XL-VID Platform Support Plan

## Platform strategy
Use one repository, one domain/project format and shared application services. Platform differences belong in runtime, storage, process, codec and hardware adapters.

## Windows and Linux
Target local execution of the web UI/API, CLI and media engine. Probe installed FFmpeg build, codecs, GPU/encoder, memory and storage. Provide documented install/run scripts and configurable media/cache/model roots.

## Google Colab
Provide notebook launcher and setup workflow. Detect CPU/GPU, session limits, FFmpeg build, ephemeral disk and mounted persistent storage. Clearly distinguish temporary runtime files from persistent storage. Jobs checkpoint where feasible and warn that sessions can terminate.

## Android / Termux
Support repository cloning and a constrained CLI/backend path where dependencies are available. Provide responsive browser access for supported local operations. Respect Android storage permissions, Termux private filesystem, external-storage limitations, process/background restrictions, thermal limits, memory and battery. Heavy exports may be slow or interrupted. Hardware codec/MediaCodec availability must be probed per device and never assumed. Full desktop-grade multi-track editing, all codecs and GPU acceleration are not guaranteed on phones.

## Responsive web UI
The UI can be opened from a browser on desktop or mobile when the server is reachable. Mobile mode prioritizes media review, simple trims, project inspection, basic text/audio changes, batch monitoring and job controls. Dense multi-track editing is optimized for desktop/tablet; capabilities adapt to screen size and input method.

## Runtime capability contract
Expose OS/runtime, CPU architecture, RAM, available disk, GPU/VRAM, encoder/decoder, FFmpeg filters/codecs, file permissions, persistent storage, background execution and optional model support. Features are enabled only when the active runtime reports compatible capabilities.

## Portability requirements
- No hardcoded /content, drive-letter or Android-specific paths in core.
- Use URI/path abstractions and configurable roots.
- Keep project, recipe, manifest and story-plan schemas portable and versioned.
- Provide platform-specific dependency locks and smoke tests.
- Preserve user data across upgrades; never store projects only in ephemeral cache.
