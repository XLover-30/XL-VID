# XL-VID API and External Controller Contract

## 1. Purpose
Provide a stable, vendor-neutral API for the UI, CLI, notebooks and authorized external controllers. It exposes the same typed application operations; it is not an embedded autonomous agent and does not accept free-form prompts as executable commands.

## 2. API capabilities
- Discover app/API/schema versions, runtime limits, codecs, render backends and hardware.
- Create/open/save projects; import/probe/list media; manage bins and relink assets.
- Read and mutate timeline through typed commands: tracks, clips, trim/split/move, text, subtitles, effects, keyframes, markers and export settings.
- Validate projects/recipes/story plans; create previews and render jobs.
- Manage XL CLIP scans, profiles, queues, per-file jobs, retry, pause/resume/cancel and reports.
- Discover optional skills, AI adapters, model packs, asset packs and styles; installation/activation requires separate permissions and approval.
- Retrieve logs, progress events, output metadata and diagnostics.

## 3. Controller behavior
A controller such as Excel Prime, ChatGPT or another app may translate user-approved intent into typed project commands or a versioned Story Edit Plan. The controller must show the proposed changes and request approval according to the user's policy. No controller can bypass validation, allowed roots, job/resource limits, audit logs or destructive-action confirmation. Controllers do not receive arbitrary shell or unrestricted filesystem APIs.

## 4. API design
- Version all endpoints and request/response schemas.
- Use typed Pydantic-compatible contracts and publish OpenAPI/JSON schemas and examples.
- Long-running tasks return job IDs with status/progress/log endpoints or event streaming.
- Use idempotency keys for job creation and extension installation.
- Commands include project revision/expected state to prevent stale writes.
- Return structured error codes, field paths and remediation guidance.
- Support cancellation, access revocation, scoped tokens and audit history.

## 5. Example resource groups
Capabilities/runtime; controller sessions; projects/sequences/tracks/clips; media/assets/bins; timeline commands; effects/transitions/fonts; subtitles; recipes/styles; skills/models/packs; scans/batch runs/jobs; previews/renders/exports; logs/reports.

## 6. Security
TLS for remote access, authentication, least-privilege scopes, per-project permissions, allowed filesystem roots, request limits, rate limits and audit logs. Explicit approval is required for destructive overwrite, external upload, paid service use, model/asset download and executable extension activation. No endpoint may expose unrestricted shell execution.

## 7. Story plans
Accept only versioned structured Story Edit Plans, validate capabilities and media, and create a preview before applying. Plans are editable and reviewable. Missing required media or unsupported operations block render; optional fallbacks must be declared.

## 8. Reference client
Provide a Python client and CLI examples, plus a mock controller test suite. Keep client SDK optional and API contracts independent of a specific AI provider.
