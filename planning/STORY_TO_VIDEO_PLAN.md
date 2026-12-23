# Story-to-Video Workflow Plan

## Purpose
Turn a user-provided script/story into a structured, editable XL-VID project. Script interpretation may be done by a human or an optional external controller; XL-VID validates and executes supported edit instructions.

## Responsibilities
**User/controller:** propose scene breakdown, narration/dialogue, shot requirements, captions, timing, transitions, music cues and target format. The controller may be Excel Prime, ChatGPT or another authorized client, but no controller is embedded or allowed to act autonomously beyond approved scopes.

**XL-VID:** discover media/capabilities, validate the structured plan, show missing assets and unsupported operations, build storyboard/timeline preview, request approval, create project and render through the normal engine.

## Story Edit Plan
Versioned typed schema includes plan/project IDs, language, target duration, aspect ratio, frame rate, export profile, scenes in order, scene purpose, duration range, narration/dialogue, shot requirements, media-role references, caption/audio cues, transition/effect intent, required/optional skills/assets/models, fallback rules, provenance and approval state. No arbitrary shell code or invented local paths.

## Media sourcing
A scene may use user media, project/library media, installed asset packs or externally generated media explicitly imported by the user. Missing visuals remain visible placeholders; the editor must not pretend that a text description is a media asset. Imported generated media is probed and retains provenance/license details.

## Review and rendering
Show scene list, storyboard, duration, media mapping, captions, audio cues and timeline preview. User can edit or reject before rendering. Final render, paid services, external upload, asset replacement and overwrite require approval according to policy. Approved plans become normal editable projects and may be saved as recipes/workflows.

## Reuse
Support story templates, per-scene role mapping and independent batch jobs for multiple scripts. Every run pins schema, recipe and extension versions.

## Acceptance
- Structured plan validates without an AI model.
- Missing media and unsupported capabilities are reported.
- Preview can be edited/rejected before render.
- Rendered result remains editable in XL EDIT.
- Multiple controller clients use the same contract.
