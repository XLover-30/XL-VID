# Command API and External Controller

## 1. Purpose

The API is a stable, vendor-neutral control surface for the same operations exposed by the UI. It does not contain an AI agent or prompt interpreter.

External controllers such as Excel Prime, ChatGPT, another AI model, or a conventional application can use the API to orchestrate an end-to-end video workflow. The controller may interpret a script and prepare a Story Edit Plan; XL-VID validates and executes supported structured operations.

XL-VID must not require the external controller to be installed in the same runtime. A controller can run remotely or locally, subject to network configuration and authentication.

## 2. End-to-end controller workflow

1. Authenticate and negotiate API/schema version.
2. Read runtime capabilities, installed skills, models, asset packs and export profiles.
3. Inspect/select source media and authorized storage locations.
4. Submit a structured Story Edit Plan or deterministic edit commands.
5. Request validation and receive a structured validation report.
6. Resolve missing media, unavailable capabilities, duration mismatches and required user decisions.
7. Request a preview/storyboard/timeline assembly.
8. Obtain user approval for the plan and configured high-impact actions.
9. Start render or batch jobs.
10. Monitor job progress, logs and outputs; request retry or correction where permitted.
11. Retrieve output metadata and save the approved plan as a reusable recipe/workflow.

The controller can perform multiple steps through the API, but it must not bypass XL-VID validation, permission checks or user approval gates.

## 3. API design principles

- Version all public endpoints and schemas.
- Use typed request/response schemas, including a versioned Story Edit Plan schema.
- Return operation/job IDs for long-running work.
- Support progress/status polling or event streaming.
- Provide idempotency keys for job-creation and installation operations.
- Validate project state, extension compatibility, media references and asset references before mutation.
- Keep API handlers thin; delegate to application services.
- Never expose arbitrary shell execution or unrestricted filesystem access.
- Expose capabilities and dependency status so controllers can adapt plans to what is actually installed.
- Provide structured error codes and actionable remediation details.

## 4. Planned resource groups

Projects and project assets; media library and probing; timeline and editing commands; Story Edit Plans and previews; recipes and workflow definitions; skills and plugin status; model adapters and model packs; asset packs and font/effect/transition catalogs; extension installation/update lifecycle; batch runs and per-file jobs; render/export jobs; runtime capabilities; controller sessions and permissions.

## 5. Illustrative endpoints

- GET /api/v1/capabilities
- GET /api/v1/runtime/capabilities
- POST /api/v1/controller/sessions
- POST /api/v1/story-plans/validate
- POST /api/v1/story-plans
- GET /api/v1/story-plans/{plan_id}
- POST /api/v1/story-plans/{plan_id}/preview
- POST /api/v1/story-plans/{plan_id}/approve
- POST /api/v1/story-plans/{plan_id}/render
- POST /api/v1/projects
- GET /api/v1/projects/{project_id}
- POST /api/v1/projects/{project_id}/commands
- GET /api/v1/media
- POST /api/v1/recipes
- GET /api/v1/skills
- GET /api/v1/models/adapters
- GET /api/v1/models/packs
- GET /api/v1/assets/packs
- GET /api/v1/styles
- POST /api/v1/batch/scan
- POST /api/v1/batch/runs
- GET /api/v1/batch/runs/{run_id}
- GET /api/v1/batch/runs/{run_id}/jobs
- POST /api/v1/render-jobs
- GET /api/v1/jobs/{job_id}

Exact endpoint semantics and schemas are finalized before implementation.

## 6. Security and control

- Authentication for remote access; TLS for network transport.
- Role/permission checks for project, extension and filesystem operations.
- Configured allowed roots for file access.
- Scope controller tokens to permitted projects, roots and operations.
- Explicit approval for destructive/overwrite actions, third-party code activation, external paid services and model/asset downloads.
- Audit log for controller commands and state mutations.
- Rate limits and request size limits.
- No endpoint that accepts a natural-language prompt and autonomously executes arbitrary commands.
- Do not trust controller-provided local paths; resolve media through authorized XL-VID asset IDs or allowed roots.
- API must support revoking controller access.

## 7. Controller interoperability

Publish an OpenAPI specification, JSON schemas, examples and a small client SDK/reference client. A controller should be able to discover capabilities instead of assuming a fixed set of models, skills or effects.

The API should be usable by Excel Prime or any other compatible AI/application without adding vendor-specific code to the core. No specific controller is bundled in the initial release.
