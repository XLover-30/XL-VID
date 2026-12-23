# XL-VID — Product & Engineering Plan

**Status:** Comprehensive planning baseline; implementation has not started.

XL-VID is a modular, cross-platform video production suite with two distinct workspaces:
- **XL EDIT:** a professional-style, timestamp-accurate, multi-track non-linear editor for video, audio, text, subtitles, graphics, effects and color.
- **XL CLIP:** a high-throughput processing and batch workspace for folders of video/audio/image media, profiles and reusable recipes.

Both workspaces share one project model, media catalog, render graph, effects/assets registry, job system, capability/preflight services and export engine. The product includes optional user-invoked small AI utilities, Story-to-Video planning, extensible workflows and a permissioned API. It is not an autonomous prompt-driven editor.

## Planning documents
1. [Product vision](PRODUCT_VISION.md)
2. [Workspaces and responsive UI](MODES_AND_UX.md)
3. [System architecture](SYSTEM_ARCHITECTURE.md)
4. [XL CLIP batch processing](XL_CLIP_BATCH_PLAN.md)
5. [XL EDIT timeline editor](XL_EDIT_MANUAL_PLAN.md)
6. [Skills and styles](SKILLS_AND_STYLES_PLAN.md)
7. [Extension ecosystem](EXTENSION_ECOSYSTEM_PLAN.md)
8. [Story-to-Video](STORY_TO_VIDEO_PLAN.md)
9. [External controller API](API_AND_FUTURE_CONTROLLER.md)
10. [Professional feature matrix](PROFESSIONAL_FEATURE_MATRIX.md)
11. [Platform support](PLATFORM_SUPPORT.md)
12. [Mobile resilience and error handling](MOBILE_RESILIENCE_AND_ERROR_HANDLING.md)
13. [Technical readiness review](TECHNICAL_READINESS_REVIEW.md)
14. [Roadmap](ROADMAP.md)
15. [Acceptance criteria](ACCEPTANCE_CRITERIA.md)
16. [Architecture decisions](DECISIONS.md)

## Product invariants
- Two separate, polished workspaces: XL EDIT and XL CLIP.
- XL EDIT has a real timestamp/frame-based multi-track timeline; video, audio, text, subtitle, graphics and effects remain independently selectable/editable.
- XL CLIP is batch-first and never substitutes for the timeline editor.
- Project/timeline data is non-destructive, versioned and portable; source media is not modified.
- Core editing/rendering works without AI. Small AI models are optional, modular, user-invoked and independently installed.
- No mandatory autonomous agent or unrestricted prompt-to-shell execution.
- External controllers use documented typed APIs with scopes and approval checks.
- Extensions, model adapters, model weights, asset packs and workflows are independently managed.
- Windows, Linux and Google Colab are primary targets. Android/Termux is a constrained companion runtime with explicit per-feature capability limits.
- One responsive web UI adapts to desktop/tablet/mobile; UI responsiveness never substitutes for backend capability checks.
- Hardware, codecs, storage, memory and runtime capabilities are detected rather than assumed.
- Expensive work must pass preflight and use resource-aware scheduling, checkpointing and restart recovery.

## Planning gate
Before implementation, approve the technical readiness review, project/timeline contracts, UI flows, capability/error model, resource/recovery design, security model, extension contracts, API schemas, export requirements and phased roadmap. No production code is authorized by this planning update.
