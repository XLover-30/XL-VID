# Command API and Future External Controller

## 1. Purpose

The API is a stable control surface for the same operations exposed by the UI. It does not contain an AI agent or prompt interpreter.

A future external controller (which could be an AI agent or another application) may call this API, subject to authentication, authorization, validation, and user-defined permissions.

## 2. API design principles

- Version all public endpoints.
- Use typed request/response schemas.
- Return operation/job IDs for long-running work.
- Support progress/status polling or event streaming.
- Provide idempotency keys for job-creation operations.
- Validate project state and asset references before mutation.
- Keep API handlers thin; delegate to application services.
- Never expose arbitrary shell execution or unrestricted filesystem access.

## 3. Planned resource groups

Projects and project assets; media library and probing; timeline and editing commands; recipes and workflow definitions; skills and plugin status; batch runs and per-file jobs; render/export jobs; hardware/runtime capabilities.

## 4. Illustrative endpoints

- POST /api/v1/projects
- GET /api/v1/projects/{project_id}
- POST /api/v1/projects/{project_id}/commands
- GET /api/v1/media
- POST /api/v1/recipes
- GET /api/v1/skills
- POST /api/v1/skills/import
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
- Role/permission checks for project and filesystem operations.
- Configured allowed roots for file access.
- Explicit approval for destructive/overwrite actions.
- Audit log for commands that mutate project or batch state.
- Rate limits and request size limits.
- No endpoint that accepts a natural-language prompt and autonomously edits media.

## 6. Future controller compatibility

The API exposes deterministic commands and inspectable state. The future controller remains outside this repository's core. No prompt-to-command translator is part of the initial product scope.