# Roadmap

Phased plan for Dungeonform. **Dates are intentionally absent** — advance when [goalpost](management/GOALPOSTS.md) exit criteria are met.

> **Progress source of truth:** [`management/GOALPOSTS.md`](management/GOALPOSTS.md)  
> **Status dashboard:** [`management/STATUS.md`](management/STATUS.md)  
> **Narrative plan:** [`management/PLAN.md`](management/PLAN.md)  
> **Public summary:** [`../ROADMAP.md`](../ROADMAP.md)

## Phase overview

| Phase | Name | Status | Exit (summary) |
| --- | --- | --- | --- |
| 0 | Docs & project scaffold | **Done** | GP-0.* — vocabulary, contracts, management system |
| 1 | Ingest Mundusform | **Next** | GP-1.1–1.4 — vendor, build, inventory, golden pipeline |
| 2 | Generator core | Not started | GP-2.1–2.5 — seedable graph dungeon API |
| 3 | Navmesh hardening | Not started | GP-3.* — validation, fuzz, honest CK docs |
| 4 | Runtime & SkyMP readiness | Not started | GP-4.* — stable API, hash, lifecycle, MP decision |
| 5 | Author tooling | Not started | GP-5.* — validate, lint, profiles, onboarding |

---

## Phase 0 — Docs & project scaffold

**Goal:** Shared vocabulary and decisions before code lands.

- [x] `docs/` map, vision, architecture, guides, API sketches, ADRs
- [x] Research, design, schemas, examples
- [x] Root README / LICENSE / CONTRIBUTING / changelog
- [x] Management system with explicit goalposts (`docs/management/`)

**Exit criteria:** Contributors can explain inherited Mundusform pieces vs planned generator — **met** (GP-0.*).

---

## Phase 1 — Ingest Mundusform

**Goal:** Buildable plugin tree in Dungeonform (or clearly submodule-linked) with license preserved.

- [ ] **GP-1.1** Import / subtree [hefftv/Mundusform](https://github.com/hefftv/Mundusform) under `vendor/`
- [ ] Preserve MIT © 2020 Bryn Stringer; update THIRD_PARTY as needed
- [ ] **GP-1.2** Verified VS/SKSE build recipe in [getting-started.md](guides/getting-started.md)
- [ ] **GP-1.3** Inventory natives, JSON load paths, and toolbench flows
- [ ] **GP-1.4** Smoke: rift-style dungeon → `.pas` → SSEEdit → SE
- [ ] **GP-1.5** Naming/packaging ADR (may defer with rationale)

**Exit criteria:** Clean checkout builds a DLL; golden offline pipeline works from this repo’s instructions.

---

## Phase 2 — Generator core

**Goal:** Seedable graph-based layout behind a dungeon API; rift walk retained for compat (ADR 0002).

- [ ] **GP-2.1** PRNG + seed plumbing
- [ ] **GP-2.2** Layout graph sampler (rooms, corridors, optional loops)
- [ ] **GP-2.3** Tile binding with backtracking + bounding-box checks
- [ ] **GP-2.4** `BuildDungeon` calling shared placement/nav code; keep `BuildRift`
- [ ] **GP-2.5** Determinism tests (same seed ⇒ same placement list / hash)
- [ ] **GP-2.6** Schema v1 lock + Mundusform JSON migration story

**Exit criteria:** Two seeds produce clearly different valid layouts; reachability entrance→exit holds.

---

## Phase 3 — Navmesh hardening

**Goal:** Reliable stitch quality suitable for play without heroic CK fixes (CK polish may remain recommended).

- [ ] **GP-3.1** Uniform tile-size / missing-nav validation
- [ ] **GP-3.2** Gap detection at doorway seams
- [ ] **GP-3.3** Fuzz tests: random seeds, nav connectivity proxy
- [ ] **GP-3.4** Document residual CK optimize step honestly

**Exit criteria:** Automated checks catch broken nav; manual playtest on agreed seeds finds no soft-locks.

---

## Phase 4 — Runtime API & SkyMP readiness

**Goal:** Hosts and multiplayer can consume deterministic dungeons.

- [ ] **GP-4.1** Stabilize Papyrus surface per [papyrus.md](api/papyrus.md)
- [ ] **GP-4.2** Layout hash / serializable placement blob
- [ ] **GP-4.3** Staging-cell lifecycle (clear previous build, rebuild)
- [ ] **GP-4.4** SkyMP spike decision documented
- [ ] **GP-4.5** Performance budget for mid-size dungeons at runtime

**Exit criteria:** A sample host quest builds from seed in-game; hash matches offline regen for the same inputs.

---

## Phase 5 — Tooling & author experience

**Goal:** Faster libraries and safer content.

- [ ] **GP-5.1** Schema validation CLI under `tools/`
- [ ] **GP-5.2** Pack linter (exits, nav sizes, empty nav, tags)
- [ ] **GP-5.3** Example profiles (`small` / `medium`, etc.)
- [ ] **GP-5.4** Author onboarding path without reading C++

**Exit criteria:** A new author can add a hall/room pair and see it used under a documented profile.

---

## Parking lot (unordered)

Tracked as stretch goalposts **GP-S.*** and backlog rows in [`management/BACKLOG.md`](management/BACKLOG.md):

- Multi-level (Z) dungeons and vertical sockets
- Streaming across multiple interior cells
- Enemy/loot volume helpers vs host-owned spawning
- AE/VR runtime matrix
- Renaming `Undaunted` / fixing `BlockLibary` spelling with compat typedefs
- Headless offline generator; selective WFC

## Related

- [vision.md](vision.md)
- [management/](management/README.md)
- [decisions/0001-fork-mundusform.md](decisions/0001-fork-mundusform.md)
- [decisions/0002-tile-graph-generator.md](decisions/0002-tile-graph-generator.md)
- [`research/open-questions.md`](../research/open-questions.md)
