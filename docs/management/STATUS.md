# Status

**Last updated:** 2026-12-12  
**Current phase:** **Phase 1 (Ingest Mundusform)** — GP-1.1 done  
**Current milestone:** next [M1 Buildable Mundusform base](MILESTONES.md#m1--buildable-mundusform-base)  
**Active goalpost focus:** **GP-1.2** Documented build · **GP-1.3** Inventory · **GP-1.4** Golden bake pipeline

## Snapshot

| Field | Value |
| --- | --- |
| Product | Seeded CK authoring helper → **baked variety** packaging (limited runtime); Mundusform-based ([ADR 0005](../decisions/0005-ck-authoring-helper-baked-variety.md)) |
| Repo state | Mundusform **submodule** at `vendor/Mundusform`; offline gen + pytest + CK packaging; SKSE build not yet verified |
| Version | `0.0.0-scaffold` ([VERSION](../../VERSION)) |
| Upstream | [hefftv/Mundusform](https://github.com/hefftv/Mundusform) @ `4f7b2fb` |
| Blockers | Need verified Windows/VS/SKSE build recipe (GP-1.2) |

## Progress by phase

| Phase | Name | Status | Goalposts |
| --- | --- | --- | --- |
| 0 | Scaffold | **Done** | GP-0.* incl. GP-0.6 |
| 1 | Ingest Mundusform | **In progress** | GP-1.1 + GP-1.6 done; GP-1.2–1.5 open |
| 2 | Generator core | Partial offline preview | Port `dungeonform_gen` → SKSE later |
| 3 | Navmesh hardening | Not started | GP-3.* |
| 4 | Runtime / SkyMP readiness | Not started | GP-4.* |
| 5 | Author tooling | Partial (pytest schema) | GP-5.1 early slice |

## What just landed

- **GP-1.1** Mundusform submodule `vendor/Mundusform` @ `4f7b2fb`.
- ADR 0004 (Blocks/ tile install) + ADR 0005 (CK authoring helper + baked variety).
- Packaging stub `Mundusform/Blocks/README.md`.
- Earlier: offline generator, pytest, CK packaging, CKPE required, Nexus FOMOD.

## What is next (pull from TODO)

1. Record a verified Windows/VS/SKSE build recipe (GP-1.2).
2. Inventory natives, JSON paths, and toolbench flows (GP-1.3).
3. Golden bake pipeline: generate → `.pas` → SSEEdit → CKPE polish (GP-1.4).
4. Batch seed authoring helper for 100s of baked cells (post GP-1.4).

## Risks to watch

See [RISKS.md](RISKS.md). Top: build-environment fragility (R1), navmesh quality (R2), offline↔SKSE parity drift (new).

## How to refresh this file

On each meaningful session end: update **Last updated**, **Active goalpost focus**, **What just landed**, and checkboxes in [TODO.md](TODO.md) / [GOALPOSTS.md](GOALPOSTS.md).
