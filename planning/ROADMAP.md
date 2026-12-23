# XL-VID Product and Engineering Roadmap

**Status:** Master plan and work-package sequence prepared. Production implementation remains gated on Stage 0 completion and explicit approval. This is an evidence-based delivery order, not a calendar estimate.  
**Canonical branch:** `main` only; do not create feature branches for this workflow.

The complete execution contract, architecture, DoR/DoD, test strategy, risk register and open-decision checklist live in [MASTER_PRODUCT_AND_DELIVERY_PLAN.md](MASTER_PRODUCT_AND_DELIVERY_PLAN.md).

## Stage 0 — Technical design freeze (WP-0001…WP-0011)
Freeze repo/dependency/packaging policy; project/sequence/track/media schema and migrations; rational timebase, VFR and audio clock; typed render graph; preview/render separation and parity; UI/timeline prototypes; runtime adapters; capability/preflight/error/resource/recovery contracts; codec/FFmpeg legal and redistribution review; API/extension threat model.
**Exit:** accepted ADRs, high-risk prototype/benchmark evidence, reference test corpus, risk register and test strategy, plus explicit user approval before production implementation.

## Stage 1 — Portable foundation and diagnostics (WP-0101…WP-0108)
Config, structured logs/errors, SQLite/migrations, runtime/storage adapters, CPU/RAM/GPU/disk/codec probes, operation capability evaluator, preflight, resource budgets, isolated workers, cancellation, checkpoint/restart recovery and diagnostics UI.
**Exit:** automated evidence for unsupported CPU/codec/filter, permission denial, stale probes, low RAM/disk, worker crash, process interruption and safe restart.

## Stage 2 — Responsive shell + XL CLIP vertical slice (WP-0201…WP-0207)
One adaptive web shell; workspace switcher; safe recursive scan; FFprobe; dry-run; first deterministic operation; persistent per-file queue; progress/retry/cancel; output validation and CSV/JSON reports.
**Exit:** repeatable desktop folder workflow; mobile controls only operations proven on its runtime; originals remain unchanged.

## Stage 3 — XL EDIT core vertical slice (WP-0301…WP-0308)
Project create/open/save, media bins, canonical sequence and separate tracks, frame-accurate select/trim/split/move, preview, undo/redo, autosave/recovery and deterministic basic export.
**Exit:** manual multi-track project save/reopen/render passes frame/timecode, audio sync and recovery corpus.

## Stage 4 — Professional NLE foundations (WP-0401…WP-0408)
Professional trim modes, keyframe curves, titles/captions, audio mixer, color/LUT/scopes, transitions/masks/chroma key, proxies/cache/relink, render queue and delivery checks.
**Exit:** functional, quality, preview/render parity and platform tests pass for each declared supported operation.

## Stage 5 — Advanced desktop/mobile pro workflows (WP-0501…WP-0507)
Nested/compound sequences, multicam, stabilization/tracking/optical flow research, advanced audio/color, touch timeline, mobile keyframes/speed ramps/masks and project handoff.
**Exit:** each feature has device/runtime capability evidence, resource benchmark, fallback and limitations.

## Stage 6 — Recipe bridge + XL CLIP maturity (WP-0601…WP-0605)
Versioned recipe export/import, role mapping, variables, pinned dependencies, checkpoint/retry/resume and explicit opt-in watch folders.
**Exit:** repeatable recipe processing against a representative mixed-media corpus with validated outputs and reports.

## Stage 7 — Extensions and optional AI (WP-0701…WP-0705)
Skill registry, asset packs, model adapters/packs, optional transcription/captions/VAD/scene/reframe tasks, trust lifecycle and isolation.
**Exit:** optional components can be removed without affecting core; all AI work is explicitly invoked, preflighted and user-reviewed.

## Stage 8 — Story plans and integrations (WP-0801…WP-0804)
Structured Story Edit Plan, storyboard review, generated-asset provenance, scoped typed controller API and cloud-collaboration feasibility only.
**Exit:** approved plan becomes editable project; controllers cannot bypass permissions, capability, resource or consent gates.

## Stage 9 — Release hardening (WP-0901…WP-0905)
Windows/Linux packaging, Colab setup, constrained Termux, responsive/accessibility suite, codec/license/security/performance audit, crash/OOM/disk-full/session-loss tests and docs.
**Exit:** clean-install reproducibility and release evidence match published support matrix.

## Mandatory delivery gates

A work package progresses only through:
1. **Ready:** DoR complete; upstream contracts accepted; scope, tests, risks and rollback documented.
2. **Approved:** explicit approval for the current implementation package; no approval inferred from planning.
3. **Implemented:** only the current package scope is changed.
4. **Verified:** tests and failure cases pass on the declared platform/runtime matrix.
5. **Reviewed:** security, data safety, licensing, performance and docs checked.
6. **Accepted:** evidence recorded; feature IDs and package status updated; checkpoint committed to `main`.
7. **Next:** only then begin the next package.

No mock UI, partial demo, unverified export or planning document is implementation evidence. Do not mark shipped without source changes, automated tests, documentation and platform proof.

## Sequencing rules

- Feature IDs are owned by [FEATURE_CATALOGUE_AND_BENCHMARK.md](FEATURE_CATALOGUE_AND_BENCHMARK.md); WP IDs by [SEQUENTIAL_ENGINEERING_WORK_PACKAGES.md](SEQUENTIAL_ENGINEERING_WORK_PACKAGES.md).
- Strictly one package at a time; dependency order is mandatory.
- Keep deferred P2/P3 and research tasks visible.
- No production code before Stage 0 design freeze and explicit approval.
- Use only `main`; do not create another branch.
- A release must never claim to prevent OS OOM termination; implement best-effort resource supervision and recovery.
