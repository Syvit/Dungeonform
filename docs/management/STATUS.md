# Status

**Last updated:** 2026-12-12  
**Current phase:** **Phase 1 (Ingest Mundusform)** — GP-1.1–1.3 done; GP-1.4 in progress  
**Current milestone:** [M1 Buildable Mundusform base](MILESTONES.md#m1--buildable-mundusform-base)  
**Active goalpost focus:** **GP-1.4** one recorded in-game bake · batch authoring · GP-1.5 rename ADR

## Snapshot

| Field | Value |
| --- | --- |
| Product | Seeded CK authoring helper → **baked variety** ([ADR 0005](../decisions/0005-ck-authoring-helper-baked-variety.md)) |
| Repo state | Mundusform submodule; build recipe + capability inventory; offline batch layouts; in-game bake pending local SE run |
| Version | `0.0.0-scaffold` ([VERSION](../../VERSION)) |
| Upstream | [hefftv/Mundusform](https://github.com/hefftv/Mundusform) @ `4f7b2fb` |
| Blockers | Agent host lacks VS C++/v142 (use prebuilt 1.5.97 DLL); GP-1.4 needs one human Path A run |

## Progress by phase

| Phase | Name | Status | Goalposts |
| --- | --- | --- | --- |
| 0 | Scaffold | **Done** | GP-0.* incl. GP-0.6 |
| 1 | Ingest Mundusform | **In progress** | GP-1.1–1.3 + 1.6 done; GP-1.4 in_progress; GP-1.5 open |
| 2 | Generator core | Partial offline preview | Port `dungeonform_gen` → SKSE later |
| 3 | Navmesh hardening | Not started | GP-3.* |
| 4 | Runtime / SkyMP readiness | Deferred for player path | Light variance only (ADR 0005) |
| 5 | Author tooling | Batch offline layouts | GP-5.* |

## What just landed

- GP-1.2 [`mundusform-build.md`](../guides/mundusform-build.md)  
- GP-1.3 [`mundusform-capability-inventory.md`](../architecture/mundusform-capability-inventory.md)  
- GP-1.4 docs + `tools/batch_generate_layouts.py`  
- Earlier: submodule, ADR 0004/0005, packaging Blocks README  

## What is next (pull from TODO)

1. Complete one in-game Path A bake; log under `research/experiments/` → close GP-1.4.  
2. GP-1.5 rename/packaging ADR.  
3. Automate SSEEdit apply / multi-seed ESP loop for “100s of dungeons”.  

## Risks to watch

See [RISKS.md](RISKS.md). Top: build-environment fragility (R1), navmesh quality (R2), AE vs 1.5.97 prebuilt DLL.

## How to refresh this file

On each meaningful session end: update **Last updated**, **Active goalpost focus**, **What just landed**, and checkboxes in [TODO.md](TODO.md) / [GOALPOSTS.md](GOALPOSTS.md).
