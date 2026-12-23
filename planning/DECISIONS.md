# XL-VID Architecture Decision Record

This document records decisions established in product discussions. Open technical choices remain open until reviewed.

## Accepted product decisions

| ID | Decision | Status |
|---|---|---|
| D-001 | Product has two primary workspaces: XL CLIP and XL EDIT. | Accepted |
| D-002 | XL CLIP is for bulk/batch media processing. | Accepted |
| D-003 | XL EDIT is for manual timeline-based video editing. | Accepted |
| D-004 | XL EDIT can publish an edit as a reusable recipe for XL CLIP. | Accepted |
| D-005 | XL CLIP can run previously saved profiles directly. | Accepted |
| D-006 | XL CLIP and XL EDIT have separate interfaces and a compact top-level switcher. | Accepted |
| D-007 | Folder scanning supports current-folder and recursive modes. | Accepted |
| D-008 | Editing styles include built-in presets and custom workflows. | Accepted |
| D-009 | Skills can be imported by folder and through the UI. | Accepted |
| D-010 | Core editing/rendering is AI-free; AI is optional and external controllers are supported. | Accepted |
| D-011 | API is vendor-neutral and designed for external controllers; no built-in agent. | Accepted |
| D-012 | Colab, Windows, and Linux are target runtimes, subject to capability checks. | Accepted |
| D-013 | Extension platform distinguishes executable skills, model adapters, model packs and non-executable asset packs. | Accepted |
| D-014 | Model weights and optional AI dependencies are installed separately and loaded on demand. | Accepted |
| D-015 | Asset packs can add supported fonts, transitions, effects, animations and templates. | Accepted |
| D-016 | Recipes and batch runs pin exact versions of required skills, models and assets. | Accepted |
| D-017 | Third-party executable extensions require explicit approval; non-executable asset packs are treated as data. | Accepted |
| D-018 | Story/script interpretation can be performed by any compatible external controller; XL-VID consumes a versioned structured Story Edit Plan. | Accepted |
| D-019 | XL-VID validates, previews and executes supported plan operations; it does not require or bundle an AI model for this workflow. | Accepted |
| D-020 | External controllers use a vendor-neutral API with scoped permissions, capability discovery and user approval gates. | Accepted |

## Open decisions for planning review

- Web UI framework and whether the initial UI is browser-hosted locally, in Colab, or both.
- Exact first-release media formats and codec support matrix.
- Whether XL EDIT MVP targets simple/manual editing first or a broader NLE feature set.
- Story Edit Plan exact schema details, scene timing rules and shot-to-media mapping strategy.
- Whether first Story-to-Video release uses only user-provided media or also supports external generated media references.
- External controller connection mode (local, tunnel or remote) and token/session UX.
- Recipe mapping rules for different-duration and differently structured source videos.
- Initial built-in skills and which are core deterministic operations versus optional plugins.
- Initial model adapter/runtime choices and supported model-pack formats.
- Extension signing/trust policy and exact process/container isolation mechanism.
- Asset-pack format and font licensing/registration behavior across runtimes.
- Job concurrency defaults for Colab and local machines.
- Project/recipe/manifest migration and backward-compatibility policy.
- Accessibility, keyboard shortcut, and responsive layout requirements.

## Change policy

A change to an accepted decision must be documented here with the reason, impact, and approval before implementation work relies on it.
