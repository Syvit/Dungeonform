# Roadmap

Phased plan for Dungeonform. Dates are intentionally absent; advance a phase when its exit criteria are met. This repository begins at **Phase 0**.

## Phase 0 — Docs & project scaffold

**Goal:** Shared vocabulary and decisions before code lands.

- [x] `docs/` map, vision, architecture, guides, API sketches, ADRs, roadmap  
- [ ] Root `README.md` / `LICENSE` mirroring MIT attribution (when project bootstrap continues)  
- [ ] Issue labels / contribution pointers (optional)

**Exit criteria:** Contributors can explain inherited Mundusform pieces vs planned generator without reading upstream wikis alone.

---

## Phase 1 — Ingest Mundusform

**Goal:** Buildable plugin tree in Dungeonform (or clearly submodule-linked) with license preserved.

- [ ] Import / subtree [hefftv/Mundusform](https://github.com/hefftv/Mundusform) sources (`Undaunted/`, `datafiles/`, SKSE scaffolding as needed)  
- [ ] Preserve MIT © 2020 Bryn Stringer  
- [ ] Record a **verified** VS/SKSE build recipe in [getting-started.md](guides/getting-started.md)  
- [ ] Inventory natives, JSON load paths, and toolbench quests  
- [ ] Smoke: spawn rift-style dungeon, capture `.pas`, apply in SSEEdit  

**Exit criteria:** Clean checkout builds a DLL; golden offline pipeline works from this repo’s instructions.

---

## Phase 2 — Generator core

**Goal:** Seedable graph-based (or hybrid) layout behind a dungeon API; rift walk retained for compat.

- [ ] PRNG + `SetSeed` / profile plumbing  
- [ ] Layout graph sampler (rooms, corridors, optional loops)  
- [ ] Tile binding with backtracking + bounding-box checks  
- [ ] `BuildDungeon` (or equivalent) calling shared placement/nav code with `BuildRift`  
- [ ] Library indexing by type/socket; start `tags` / `weight` if schema allows  
- [ ] Determinism tests (same seed ⇒ same placement list)

**Exit criteria:** Two seeds produce clearly different valid layouts on a sample Dwemer-like library; reachability entrance→exit holds.

---

## Phase 3 — Navmesh hardening

**Goal:** Reliable stitch quality suitable for play without heroic CK fixes (CK polish may remain recommended).

- [ ] Uniform tile-size validation / warnings  
- [ ] Gap detection and logging at doorway seams  
- [ ] Fuzz tests: random seeds, assert nav graph connectivity proxy  
- [ ] Document residual CK optimize step honestly  
- [ ] Stretch: micro-tile subdivision for mixed sizes (backlog in upstream spirit)

**Exit criteria:** Automated checks catch broken nav; manual playtest on N seeds finds no soft-locks.

---

## Phase 4 — Runtime API & SkyMP readiness

**Goal:** Hosts and multiplayer can consume deterministic dungeons.

- [ ] Stabilize Papyrus surface per [papyrus.md](api/papyrus.md)  
- [ ] Layout hash / serializable placement blob  
- [ ] Staging-cell lifecycle (clear previous build, rebuild)  
- [ ] Coordinate with SkyMP integration experiments from hefftv Mundusform fork  
- [ ] Performance budget for mid-size dungeons at runtime  

**Exit criteria:** A sample host quest builds from seed in-game; hash matches offline regen for the same inputs.

---

## Phase 5 — Tooling & author experience

**Goal:** Faster libraries and safer content.

- [ ] Array→object JSON migrator; ship `.schema.json` for the object form  
- [ ] Lint tool: exits without matching entrances, mixed nav sizes, empty nav  
- [ ] Improve snapshot/navmesh authoring docs with screenshots (binary assets outside `docs/` policy as needed)  
- [ ] Profile editor or example profiles (`dwemer_small`, `dwemer_medium`)  
- [ ] Optional in-game preview HUD (open exits, seed, reject counts)

**Exit criteria:** A new author can add a hall/room pair and see it used under a documented profile without reading C++.

---

## Parking lot (unordered)

- Multi-level (Z) dungeons and vertical sockets  
- Streaming across multiple interior cells  
- Enemy/loot volume helpers vs host-owned spawning  
- AE/VR runtime matrix  
- Renaming `Undaunted` / fixing `BlockLibary` spelling with compat typedefs  

## Related

- [vision.md](vision.md)  
- [decisions/0001-fork-mundusform.md](decisions/0001-fork-mundusform.md)  
- [decisions/0002-tile-graph-generator.md](decisions/0002-tile-graph-generator.md)  
