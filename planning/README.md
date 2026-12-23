# XL-VID — Product & Engineering Plan

**Status:** Comprehensive planning baseline; implementation has not started.

XL-VID is a modular, cross-platform video production suite with two distinct workspaces:
- **XL EDIT:** a professional-style, timestamp-accurate, multi-track non-linear editor for video, audio, text, subtitles, graphics, effects and color.
- **XL CLIP:** a high-throughput processing and batch workspace for folders of video/audio/image media, profiles and reusable recipes.

Both workspaces share one project model, media catalog, render graph, effects/assets registry, job system and export engine. The product also includes optional user-invoked small AI utilities, Story-to-Video planning, reusable workflows, and a permissioned API for external controllers. It is not an autonomous prompt-driven editor.

## Planning documents
1. [Product vision](PRODUCT_VISION.md)
2. [Workspaces and UI](MODES_AND_UX.md)
3. [System architecture](SYSTEM_ARCHITECTURE.md)
4. [XL CLIP batch processing](XL_CLIP_BATCH_PLAN.md)
5. [XL EDIT timeline editor](XL_EDIT_MANUAL_PLAN.md)
6. [Skills and styles](SKILLS_AND_STYLES_PLAN.md)
7. [Extension ecosystem](EXTENSION_ECOSYSTEM_PLAN.md)
8. [Story-to-Video](STORY_TO_VIDEO_PLAN.md)
9. [External controller API](API_AND_FUTURE_CONTROLLER.md)
10. [Professional feature matrix](PROFESSIONAL_FEATURE_MATRIX.md)
11. [Platform support](PLATFORM_SUPPORT.md)
12. [Roadmap](ROADMAP.md)
13. [Acceptance criteria](ACCEPTANCE_CRITERIA.md)
14. [Architecture decisions](DECISIONS.md)

## Product invariants
- Two separate, polished workspaces: XL EDIT and XL CLIP.
- XL EDIT has a real timestamp/frame-based multi-track timeline; video, audio, text, subtitle, graphics and effects remain independently selectable/editable.
- XL CLIP is batch-first and never substitutes for the timeline editor.
- Project/timeline data is non-destructive, versioned and portable; source media is not modified.
- Core editing/rendering works without AI. Small AI models are optional, modular, user-invoked and independently installed.
- No mandatory autonomous agent, hidden prompt interpreter, or unrestricted prompt-to-shell execution.
- External controllers can use documented typed APIs with scopes and approval checks; they do not own or bypass the editing engine.
- Extensions, model adapters, model weights, asset packs and workflows are independently managed.
- Windows, Linux and Google Colab are primary targets. Android/Termux is a constrained companion runtime with explicit capability limits; responsive browser UI is supported.
- Hardware, codecs, storage, memory and runtime capabilities are detected rather than assumed.

## Planning gate
Before implementation, review the complete feature matrix, project/timeline contracts, UI flows, platform capability matrix, security model, extension contracts, API schemas, export requirements and roadmap. No production code is authorized by this planning update.
