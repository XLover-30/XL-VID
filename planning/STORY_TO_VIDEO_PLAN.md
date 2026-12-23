# Story-to-Video Workflow Plan

## 1. Purpose

Allow a user to provide a story or video script and produce an editable, scene-based video using XL-VID's existing project, timeline, render and batch systems.

The story may be written by the user or prepared with any external AI (for example Excel Prime or ChatGPT). XL-VID does not need an AI model to execute a valid structured plan.

## 2. Responsibilities

**External controller (optional):**
- Understand the natural-language story/script.
- Propose scene breakdown, visual concepts, shot order, narration/dialogue, pacing and captions.
- Choose among capabilities reported by XL-VID.
- Ask the user for missing creative decisions.
- Submit a structured Story Edit Plan and coordinate review/approval.

**XL-VID:**
- Expose available media, skills, assets, render capabilities and export profiles.
- Validate the submitted plan against supported operations and actual available media.
- Build storyboard, scene list, timeline and render graph.
- Display unresolved items and preview for user approval.
- Render, validate outputs, track jobs and save project/recipe.
- Allow the user to continue editing manually in XL EDIT.

AI is optional at the planning/orchestration layer; it is not a requirement of the video processing engine.

## 3. Example user journey

1. User writes or pastes a story/script.
2. User connects a compatible controller, or prepares the structured plan externally and imports it.
3. Controller queries XL-VID capabilities and available media/assets.
4. Controller proposes scenes, shot requirements, voiceover/dialogue, captions, timing, music cues, transitions and target format.
5. XL-VID validates each scene and reports whether the required visual/audio assets exist.
6. User supplies missing footage/images or explicitly authorizes configured external asset-generation services.
7. XL-VID shows storyboard, scene durations, media mapping and a timeline preview.
8. User edits/reorders scenes, changes assets or adjusts timing; alternatively asks the controller to revise the plan.
9. User approves the plan and render settings.
10. XL-VID creates the project/timeline and renders through its normal engine.
11. User reviews output, makes manual corrections and saves the result as a project, recipe or reusable story workflow.

## 4. Story Edit Plan schema

The canonical input is versioned JSON/typed data, not an untrusted prompt. Suggested top-level fields:
- schema_version, plan_id, title, language, target_duration, aspect_ratio, frame_rate, export_profile.
- story_text or script reference.
- scenes[] in explicit order.
- Each scene: scene_id, narrative purpose, duration target/range, narration/dialogue, shot instructions, media role requirements, caption cues, audio cues, transition in/out, visual treatment and notes.
- Asset references: existing XL-VID asset IDs or user-supplied media IDs. External generated assets are references with provenance/status, not assumed local files.
- Required and optional capabilities, skill IDs, asset-pack IDs and version constraints.
- Fallback rules and unresolved user decisions.
- controller_id, source revision and approval metadata.

Schema versioning and migration policy must be defined before implementation. Do not accept arbitrary executable code or shell commands in plan fields.

## 5. Media sourcing rules

A story plan may request:
- User-provided video/image/audio.
- Existing project/library assets.
- Installed asset-pack resources.
- External generated media supplied by a separately configured service/controller.

XL-VID must not pretend that an asset exists just because a scene description mentions it. Missing media must be shown as a placeholder/requirement. If generation is delegated externally, the returned file must be imported, probed, associated with provenance/license metadata and explicitly accepted before use.

## 6. Timeline and rendering

Convert approved scene plans into ordinary XL-VID project/timeline structures and the canonical render graph. Reuse the same render backends, fonts, transitions, effects, audio mixing, captions and export profiles used by manual editing.

No separate AI renderer is required. Scene order, durations, clip references, captions and audio cues must remain editable in XL EDIT.

## 7. Review and approval gates

Require review before:
- Finalizing ambiguous scene-to-media matches.
- Using paid or external generation services.
- Sending user media to external services.
- Replacing existing project assets.
- Overwriting output files.
- Final render, unless the user has explicitly configured a trusted unattended workflow.

Maintain a preview/dry-run path. Show unsupported operations, missing assets, approximate duration, output settings and expected dependencies before rendering.

## 8. Reuse and batch

An approved Story Edit Plan can be saved as:
- A normal XL-VID project.
- A reusable story recipe with fixed and variable fields.
- A workflow template for future stories.
- A batch template for processing multiple scripts or source folders, provided all required mappings are explicit.

For multiple stories, each story becomes an independently tracked job. Failures should not stop unrelated stories by default.

## 9. Acceptance tests

- Import a valid structured plan without installing an AI model; XL-VID validates it and creates a preview.
- Submit the same plan through two different compatible controller clients; both use the same API contract.
- Unsupported operations and missing media are reported without arbitrary fallback.
- User can approve, revise or reject the storyboard before rendering.
- Rendered project remains editable in XL EDIT.
- Save an approved plan as a recipe and run it again with different compatible media.
- Controller cannot escape allowed filesystem roots or invoke arbitrary shell commands.
