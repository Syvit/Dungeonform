# Status

**Last updated:** 2026-12-12  
**Current phase:** **Phase 1** — GP-1.1–1.3 + 1.5–1.6 done; **GP-1.4 blocked** (no SE)  
**Current milestone:** [M1 Buildable Mundusform base](MILESTONES.md#m1--buildable-mundusform-base)  
**Active goalpost focus:** Unblock GP-1.4 when SE returns · batch ESP design · offline tooling

## Snapshot

| Field | Value |
| --- | --- |
| Product | Seeded CK authoring helper → baked variety ([ADR 0005](../decisions/0005-ck-authoring-helper-baked-variety.md)) |
| Repo state | Submodule + build/inventory docs; offline batch + socket lint; rename ADR done |
| Version | `0.0.0-scaffold` |
| Upstream | Mundusform @ `4f7b2fb` |
| Blockers | **GP-1.4** needs one in-game Capture → SSEEdit → CKPE run |

## Progress by phase

| Phase | Name | Status | Goalposts |
| --- | --- | --- | --- |
| 0 | Scaffold | **Done** | GP-0.* |
| 1 | Ingest Mundusform | **In progress** | 1.1–1.3, 1.5, 1.6 done; **1.4 blocked** |
| 2+ | Generator / nav / runtime | Partial offline | See GOALPOSTS |

## What just landed

- ADR 0006 — keep Mundusform/Undaunted names through bake MVP  
- Batch bake + runtime variance design docs  
- `analyze_mundusform_sockets.py` — EXP-001 R0 **100%** on 53 blocks  
- EXP-002 offline hashes for seeds 1,2,42,1337  
- `tools/xedit/README.md` stub (BL-44)  

## What is next

1. When SE is available: Path A bake + experiment log → close GP-1.4.  
2. Implement `tools/xedit` apply helper (BL-44) using captured `.pas` fixtures.  
3. R1 socket analysis (quadsize) offline.  

## How to refresh this file

Update on session end: focus, landed, blockers, GOALPOSTS/TODO ticks.
