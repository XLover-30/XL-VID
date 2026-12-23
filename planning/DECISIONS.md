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
| D-010 | Core engine is AI-free; AI utilities are optional and isolated. | Accepted |
| D-011 | API is designed for a future external controller; no built-in agent. | Accepted |
| D-012 | Colab, Windows, and Linux are target runtimes, subject to capability checks. | Accepted |

## Open decisions for planning review

- Web UI framework and whether the initial UI is browser-hosted locally, in Colab, or both.
- Exact first-release media formats and codec support matrix.
- Whether XL EDIT MVP targets simple/manual editing first or a broader NLE feature set.
- Recipe mapping rules for different-duration and differently structured source videos.
- Initial built-in skills and which are core deterministic operations versus optional plugins.
- Plugin packaging, dependency isolation, and trust model.
- Job concurrency defaults for Colab and local machines.
- Project/recipe migration and backward-compatibility policy.
- Authentication model for local-only API versus remote access.
- Accessibility, keyboard shortcut, and responsive layout requirements.

## Change policy

A change to an accepted decision must be documented here with the reason, impact, and approval before implementation work relies on it.