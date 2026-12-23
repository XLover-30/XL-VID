# XL-VID Architecture Decision Record

This file records accepted product direction and open engineering decisions. Changes require rationale, impact and review.

## Accepted decisions
| ID | Decision | Status |
|---|---|---|
| D-001 | Two primary workspaces: XL EDIT timeline editor and XL CLIP batch processor. | Accepted |
| D-002 | XL EDIT has independent video/audio/text/subtitle/graphic tracks on a frame/time-accurate timeline. | Accepted |
| D-003 | XL CLIP supports folder processing, profiles, queues, per-file jobs and reports. | Accepted |
| D-004 | XL EDIT projects/sequences can become versioned recipes for XL CLIP. | Accepted |
| D-005 | Shared canonical project/timeline/render graph powers UI, API, story plans and recipes. | Accepted |
| D-006 | Non-destructive editing; originals are never silently modified or overwritten. | Accepted |
| D-007 | Core editing/rendering is AI-independent; small AI models are optional, modular and user-invoked. | Accepted |
| D-008 | No embedded autonomous prompt agent or unrestricted natural-language-to-shell execution. | Accepted |
| D-009 | External controllers use a vendor-neutral, scoped, audited typed API and cannot bypass user approvals. | Accepted |
| D-010 | Story/script input becomes a versioned structured Story Edit Plan, validated and previewed before render. | Accepted |
| D-011 | Extension types are distinct: skills, AI adapters, model packs, asset packs, workflows, IO adapters and render backends. | Accepted |
| D-012 | Model weights and large assets are independently installed, verified and loaded on demand. | Accepted |
| D-013 | Windows, Linux and Colab are primary runtime targets; Android/Termux is a constrained target with explicit limits. | Accepted |
| D-014 | Web UI is the primary interface; CLI/notebook launchers share the same application services. | Accepted |
| D-015 | FFmpeg/FFprobe are primary media backends; project format is renderer-independent. | Accepted |
| D-016 | Time is stored using rational/frame-based representation, not floating-point seconds as canonical timing. | Accepted |

## Open engineering decisions
- Web framework, UI component system and timeline rendering strategy.
- Exact project file format and schema migration mechanism.
- Supported media/codec matrix and licensing/redistribution policy.
- Preview renderer and proxy/cache format.
- Audio engine/mixer strategy and supported channel layouts.
- Color-management, HDR and high-bit-depth support boundary.
- GPU/hardware encoder discovery and platform-specific backends.
- Termux package/dependency strategy, storage access and background job limits.
- API transport/authentication strategy for local, Colab tunnel and remote controller modes.
- Extension sandbox/signing/trust and package format.
- Small model families, quantization, licenses and minimum hardware profiles.
- Multicam synchronization, nested sequence and advanced trim semantics.
- Collaboration/cloud sync scope, if any; not assumed in initial contract.
- Keyboard accessibility, localization and mobile interaction details.
