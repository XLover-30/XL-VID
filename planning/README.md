# XL-VID — Planning Hub

**Status:** Planning only — implementation has not started.

XL-VID is a modular, AI-neutral media production platform with two primary workspaces and a structured automation interface:

- **XL EDIT** — manual editing workspace. The user edits a representative video/project and controls creative decisions.
- **XL CLIP** — batch-processing workspace. The user selects a saved processing system or sends a reusable recipe from XL EDIT, then applies it to a folder of media.
- **Story-to-Video workflow** — an external AI or human supplies a story/script and structured edit plan; XL-VID validates, previews, assembles and renders it.
- **External controller API** — Excel Prime, ChatGPT or another authorized controller can orchestrate the workflow through documented commands. No particular AI is bundled or required.

The workspaces share project/media services, a processing engine, extension registries, hardware management, and a versioned command API.

## Planning documents

1. [Product vision and principles](PRODUCT_VISION.md)
2. [Product modes and user experience](MODES_AND_UX.md)
3. [System architecture](SYSTEM_ARCHITECTURE.md)
4. [XL CLIP batch-processing plan](XL_CLIP_BATCH_PLAN.md)
5. [XL EDIT manual-editing plan](XL_EDIT_MANUAL_PLAN.md)
6. [Skills and editing styles](SKILLS_AND_STYLES_PLAN.md)
7. [Extension ecosystem: models, assets, effects and packs](EXTENSION_ECOSYSTEM_PLAN.md)
8. [Story-to-Video workflow](STORY_TO_VIDEO_PLAN.md)
9. [API and external controller](API_AND_FUTURE_CONTROLLER.md)
10. [Roadmap](ROADMAP.md)
11. [Acceptance criteria](ACCEPTANCE_CRITERIA.md)
12. [Architecture decisions](DECISIONS.md)

## Non-negotiable scope

- Core editing and rendering are AI-free and work without an AI model or external AI account.
- External AI is optional and connects through a versioned, permissioned API.
- Story/script interpretation may be performed by any compatible external controller; XL-VID receives structured, validated instructions rather than depending on one AI vendor.
- Manual editing remains available and reviewable; AI-generated plans never silently override user decisions.
- Small AI models/utilities may be installed as optional, independently managed extensions.
- Fonts, transitions, effects, animations, templates and other asset packs are extensible.
- Batch processing is a first-class capability.
- A manual edit or approved story plan can become a reusable recipe/workflow and be applied to compatible media.
- XL CLIP and XL EDIT have separate, purpose-built user interfaces.
- New compatible extensions should be addable without modifying core modules.
- Project and workflow definitions should be portable across Colab, Windows, and Linux where dependencies permit.

## Planning gate

No production implementation begins until product scope, UX flows, architecture, story-plan schema, external-controller contract, extension contracts, batch semantics, security model, and phased roadmap have been reviewed and approved.
