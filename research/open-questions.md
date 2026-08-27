# Open questions

Prioritized unknowns for Dungeonform. Update status in place; move resolved items to the bottom with a one-line answer + link.

Priority: **P0** blocks architecture · **P1** blocks v1 quality · **P2** polish / stretch

Tags: `[UNKNOWN]` `[MEASURE]` `[SPECULATION]` · link `EXP-NNN` when an experiment owns the answer.

---

## P0 — Architecture

| ID | Question | Notes | Owner / EXP |
|----|----------|-------|-------------|
| OQ-1 | What is the socket compatibility model? | String equality only (Mundusform) vs typed sockets + tags + height | EXP-001 |
| OQ-2 | Is generation deterministic from seed? | Offline pytest proves hash stability; SKSE parity TBD | EXP-002 / offline gen |
| OQ-4 | Must CK navmesh touch-save remain mandatory? | If yes, “fully procedural” bake is incomplete | RQ-N4 in navmesh doc |
| OQ-5 | Single interior cell vs multi-cell with load doors? | Bounds layout + nav portal complexity | engine constraints |

---

## P1 — Quality / engine fit

| ID | Question | Notes | Owner / EXP |
|----|----------|-------|-------------|
| OQ-6 | Soft caps: refs, lights, nav tris, blocks? | Need measured budgets before large libraries | `[MEASURE]` |
| OQ-7 | How to stitch nav across exits reliably (incl. ramps)? | Portal weld vs denser quads | `algorithms/navmesh-stitching.md` |
| OQ-8 | Overlap / deadlock: backtracking vs retry-from-scratch? | Mundusform uses breakers + full restart | layout algo |
| OQ-9 | Are dungeon loops (cycles) required in v1? | Changes growth vs grammar priority | design |
| OQ-10 | Form X/Y rotation: any reliable subset? | Wiki says flakey; confirm with tests | `[MEASURE]` |
| OQ-11 | Master/FormID validation strategy for block libraries? | Broken IDs fail late at PlaceAtMe | tooling |
| OQ-12 | Which xEdit version is supported for `.pas` export? | API drift risk | prior-art tools |

---

## P2 — Stretch / ecosystem

| ID | Question | Notes | Owner / EXP |
|----|----------|-------|-------------|
| OQ-13 | Exact SkyMP product + sync rules? | Placeholder track only today | `constraints/skymp.md` |
| OQ-14 | Offline headless generator without launching SE? | Speed / CI | `[SPECULATION]` value |
| OQ-15 | WFC worth it on coarse lattice after growth works? | Phase 2 candidate | layout doc |
| OQ-16 | Auto-extract sockets from NIF/collision? | Authoring multiplier | stretch |
| OQ-17 | hefftv vs kaosnyrb Mundusform delta? | Trees looked identical at scaffold time — re-diff before relying on fork-only fixes | prior art |
| OQ-18 | Other Nexus procedural interior tools to learn from? | Avoid duplicate work | survey |

---

## Decision log (short)

| Date | Decision | Related |
|------|----------|---------|
| 2026-08-27 | Research scaffold created; Mundusform graph-growth treated as Phase 0 baseline | `algorithms/layout-generation.md` |
| 2026-08-27 | Yaw-only tile placement assumed until proven otherwise | `constraints/skyrim-engine.md` |
| 2026-08-27 | OQ-3 provisional bake-first for v1; offline gen is CI truth | ADR 0003 |

---

## Resolved

| ID | Answer | Link | Date |
|----|--------|------|------|
| OQ-3 | Provisional bake-first (SSEEdit→CK) for v1 authoring; runtime PlaceAtMe deferred to Phase 4. Revisit if SkyMP requires seed-only runtime earlier. | [ADR 0003](../docs/decisions/0003-offline-generator-and-ck-packaging.md) | 2026-08-27 |