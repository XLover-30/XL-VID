# XL-VID — Planning Hub

**Status:** Planning only — implementation has not started.

XL-VID is a modular, manual-first video production platform with two primary workspaces:

- **XL EDIT** — manual editing workspace. The user edits a representative video/project and controls every creative decision.
- **XL CLIP** — batch-processing workspace. The user selects a saved processing system or sends a reusable recipe from XL EDIT, then applies it to a folder of media.

The workspaces have distinct interfaces but share project/media services, a processing engine, extension registries, hardware management, and a versioned command API.

## Planning documents

1. [Product vision and principles](PRODUCT_VISION.md)
2. [Product modes and user experience](MODES_AND_UX.md)
3. [System architecture](SYSTEM_ARCHITECTURE.md)
4. [XL CLIP batch-processing plan](XL_CLIP_BATCH_PLAN.md)
5. [XL EDIT manual-editing plan](XL_EDIT_MANUAL_PLAN.md)
6. [Skills and editing styles](SKILLS_AND_STYLES_PLAN.md)
7. [Extension ecosystem: models, assets, effects and packs](EXTENSION_ECOSYSTEM_PLAN.md)
8. [API and future external controller](API_AND_FUTURE_CONTROLLER.md)
9. [Roadmap](ROADMAP.md)
10. [Acceptance criteria](ACCEPTANCE_CRITERIA.md)
11. [Architecture decisions](DECISIONS.md)

## Non-negotiable scope

- Manual editing is the primary creative workflow.
- The core engine contains no AI model, prompt interpreter, autonomous editor, or built-in AI agent.
- Small AI models/utilities may be installed as optional, independently managed extensions.
- Fonts, transitions, effects, animations, templates and other asset packs are also extensible.
- Batch processing is a first-class capability.
- A manual edit can be saved as a reusable recipe and applied to a batch.
- XL CLIP and XL EDIT have separate, purpose-built user interfaces.
- New compatible extensions should be addable without modifying core modules.
- Project and workflow definitions should be portable across Colab, Windows, and Linux where dependencies permit.

## Planning gate

No production implementation begins until product scope, UX flows, architecture, extension contracts, data contracts, batch semantics, API contract, security model, and phased roadmap have been reviewed and approved.
