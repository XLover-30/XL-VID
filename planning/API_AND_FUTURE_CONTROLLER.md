# Command API and Future External Controller

## 1. Purpose

The API is a stable control surface for the same operations exposed by the UI. It does not contain an AI agent or prompt interpreter.

A future external controller (which could be an AI agent or another application) may call this API, subject to authentication, authorization, validation, and user-defined permissions.

## 2. API design principles

- Version all public endpoints and schemas.
- Use typed request/response schemas.
- Return operation/job IDs for long-running work.
- Support progress/status polling or event streaming.
- Provide idempotency keys for job-creation and installation operations.
- Validate project state, extension compatibility and asset references before mutation.
- Keep API handlers thin; delegate to application services.
- Never expose arbitrary shell execution or unrestricted filesystem access.
- Expose capabilities and dependency status so clients can determine what is available before invoking an operation.

## 3. Planned resource groups

Projects and project assets; media library and probing; timeline and editing commands; recipes and workflow definitions; skills and plugin status; model adapters and model packs; asset packs and font/effect/transition catalogs; extension installation/update lifecycle; batch runs and per-file jobs; render/export jobs; hardware/runtime capabilities.

## 4. Illustrative endpoints

- POST /api/v1/projects
- GET /api/v1/projects/{project_id}
- POST /api/v1/projects/{project_id}/commands
- GET /api/v1/media
- POST /api/v1/recipes
- GET /api/v1/skills
- POST /api/v1/skills/import
- GET /api/v1/models/adapters
- GET /api/v1/models/packs
- POST /api/v1/models/packs/install
- GET /api/v1/assets/packs
- POST /api/v1/assets/packs/import
- GET /api/v1/extensions
- POST /api/v1/extensions/{extension_id}/enable
- POST /api/v1/extensions/{extension_id}/disable
- GET /api/v1/styles
- POST /api/v1/batch/scan
- POST /api/v1/batch/runs
- GET /api/v1/batch/runs/{run_id}
- GET /api/v1/batch/runs/{run_id}/jobs
- POST /api/v1/render-jobs
- GET /api/v1/runtime/capabilities

Exact endpoint semantics and schemas are finalized before implementation.

## 5. Security and control

- Authentication for remote access.
- Role/permission checks for project, extension and filesystem operations.
- Configured allowed roots for file access.
- Explicit approval for destructive/overwrite actions, third-party code activation and model/asset downloads.
- Audit log for commands that mutate project, extension or batch state.
- Rate limits and request size limits.
- No endpoint that accepts a natural-language prompt and autonomously edits media.
- Model and asset sources, licenses, checksums and storage size must be visible before installation.

## 6. Future controller compatibility

The API exposes deterministic commands, extension capability metadata and inspectable state. The future controller remains outside this repository's core. No prompt-to-command translator is part of the initial product scope.
