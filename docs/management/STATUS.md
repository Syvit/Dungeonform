# Status

**Last updated:** 2026-08-27  
**Current phase:** Phase 0 complete (incl. GP-0.6) → **Phase 1 (Ingest Mundusform)**  
**Current milestone:** M0 done · GP-1.6 CK packaging done · next [M1 Buildable Mundusform base](MILESTONES.md#m1--buildable-mundusform-base)  
**Active goalpost focus:** **GP-1.1** Vendor Mundusform · **GP-1.2** Documented build · **GP-1.3** Inventory

## Snapshot

| Field | Value |
| --- | --- |
| Product | Fully procedural tile dungeons for Skyrim SE (Mundusform-based) |
| Repo state | Offline generator + pytest + CK Data packaging; **no SKSE plugin vendored yet** |
| Version | `0.0.0-scaffold` ([VERSION](../../VERSION)) |
| Upstream | [hefftv/Mundusform](https://github.com/hefftv/Mundusform) |
| Blockers | None hard-blocking; OQ-3 provisionally bake-first ([ADR 0003](../decisions/0003-offline-generator-and-ck-packaging.md)) |

## Progress by phase

| Phase | Name | Status | Goalposts |
| --- | --- | --- | --- |
| 0 | Scaffold | **Done** | GP-0.* incl. GP-0.6 |
| 1 | Ingest Mundusform | **In progress** | GP-1.6 done; GP-1.1–1.5 open |
| 2 | Generator core | Partial offline preview | Port `dungeonform_gen` → SKSE later |
| 3 | Navmesh hardening | Not started | GP-3.* |
| 4 | Runtime / SkyMP readiness | Not started | GP-4.* |
| 5 | Author tooling | Partial (pytest schema) | GP-5.1 early slice |

## What just landed

- Offline seeded layout generator (`tools/dungeonform_gen`) with example entrance→exit pack.
- Pytest suite (schemas, determinism, CK manifest install/uninstall).
- Creation Kit Data packaging + dependency docs + `check-deps.ps1`.
- ADR 0003 (offline CI truth + manifest install).
- **CKPE elevated to required toolbench dependency**; companion-tools survey (xEdit scripts, Undaunted, Engine Fixes, Champollion, etc.).

## What is next (pull from TODO)

1. Add Mundusform as submodule or subtree under `vendor/` (GP-1.1).
2. Record a verified Windows/VS/SKSE build recipe (GP-1.2).
3. Inventory natives, JSON paths, and toolbench flows (GP-1.3).
4. Golden offline Mundusform pipeline once vendored (GP-1.4).

## Risks to watch

See [RISKS.md](RISKS.md). Top: build-environment fragility (R1), navmesh quality (R2), offline↔SKSE parity drift (new).

## How to refresh this file

On each meaningful session end: update **Last updated**, **Active goalpost focus**, **What just landed**, and checkboxes in [TODO.md](TODO.md) / [GOALPOSTS.md](GOALPOSTS.md).
