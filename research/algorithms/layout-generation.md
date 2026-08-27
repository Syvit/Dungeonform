# Algorithms: layout generation

Compare candidates for **socketed Skyrim tiles** (Mundusform-style blocks with typed entrances/exits and XY bounds). Goal: produce a placed graph of tiles that respects sockets, overlap, and engine budgets.

Legend: suitability is for *Skyrim kit tiles with discrete sockets*, not freeform caves.

---

## Candidates

### 1. BSP (Binary Space Partition)

**Idea:** Recursively split a rectangle; put rooms in leaves; connect with corridors.

| Pros | Cons |
|------|------|
| Simple; good room/corridor language | Corridors are usually carved, not selected from socketed kits |
| Controllable size/density | Awkward mapping to fixed-size authored tiles |
| Easy seeded RNG | Organic “kitbash” look needs extra decoration pass |

**Skyrim-socket fit:** Weak as primary placer unless BSP only decides a **room graph** and a second pass picks tiles. `[SPECULATION]` useful as high-level planner.

---

### 2. Drunkard walk / random walk carve

**Idea:** Agent walks grid, marks floor; optionally place rooms at pauses.

| Pros | Cons |
|------|------|
| Fast; organic caves | Grid cells ≠ kit piece sockets |
| Easy to seed | Connectivity accidental; hard aesthetic control |
| | Overlap/exit typing not native |

**Skyrim-socket fit:** Poor alone. Maybe for **ruin scatter** inside a large room tile. Not recommended as main dungeon graph.

---

### 3. Graph growth / queue expansion (Mundusform-style)

**Idea:** Start at Entrance; maintain frontier of open exits; attach compatible blocks; designate main path vs branches; seal with endcaps.

| Pros | Cons |
|------|------|
| Matches authored sockets 1:1 | Can deadlock / self-collide (Mundusform breakers) |
| Natural Diablo/Warframe feel | Topology limited without extra rules |
| Incremental AABB checks | Branch quality depends on library richness |
| Already proven in SE pipeline | Loops/keys need extensions |

**Skyrim-socket fit:** **Strong.** This is the baseline Dungeonform should beat, not abandon.

Mundusform specifics: deck shuffle + `FindBlockWithJoin(exittype, hall|room)` + bearing rotate + translate; side exits closed with `end`. See `prior-art/mundusform.md`.

---

### 4. Wave Function Collapse (WFC)

**Idea:** Local adjacency constraints; propagate possibilities on a grid (or graph); sample until collapsed.

| Pros | Cons |
|------|------|
| Excellent local visual consistency | Classic grid WFC ≠ irregular kit bounding boxes |
| Soft constraints / weights | Contradiction → restart; tuning heavy |
| Good literature + refs | Socket bearings + multi-cell footprints need “overlapped tile” or graph-WFC variants |
| | Harder to enforce global quest topology |

**Skyrim-socket fit:** Medium–strong if reformulated as **socket/graph WFC** or “tile modules on a coarse lattice” where each module is a Mundusform block. `[SPECULATION]` high payoff after a solid socket schema (`EXP-001`).

Refs: Maxim Gumin’s WFC repo; academic WFC/constraint papers — see `bibliography.md`.

---

### 5. Grammar-based / graph grammars

**Idea:** Rewrite rules on a graph (e.g. `Room --Hall--> Room` → expand, insert lock/key, replace subgraph).

| Pros | Cons |
|------|------|
| Explicit mission design (keys, loops, arenas) | Authoring rules is a skill |
| Separates **mission graph** from **geometry** | Still needs a geometry realizers (tile chooser) |
| Good for Undaunted-like encounters | Over-engineering risk early |

**Skyrim-socket fit:** Strong as **front-end planner**: grammar builds abstract graph → socket growth or WFC realizes it with blocks.

---

## Comparison (socketed Skyrim tiles)

| Algorithm | Socket-native | Global control | Impl. cost | Seed reproducibility | Recommend phase |
|-----------|---------------|----------------|------------|----------------------|-----------------|
| BSP | Low | Medium | Low | Easy | Optional planner |
| Drunkard | Low | Low | Low | Easy | Avoid as primary |
| Graph growth | High | Medium | Low–Med | Easy if RNG gated | **Phase 0–1** |
| WFC (grid) | Medium* | Low–Med | High | Medium | Phase 2 |
| Graph grammar + growth | High | High | Med–High | Easy | Phase 1–2 |

\*Grid WFC needs adaptation; graph/module WFC is the interesting variant.

---

## Recommendation (Dungeonform)

**Phase 0 — Compatible growth engine (near-Mundusform):**

1. Formalize sockets: `{id, type, position, bearing, height, tags}` + compatibility rules (`EXP-001`).
2. Deterministic RNG from seed (`EXP-002`).
3. Improve fit search: backtracking / beam search instead of only breaker+retry.
4. Emit same IR: placed blocks + nav quads + form transforms.

**Phase 1 — Mission graph layer:**

- Optional grammar or hand rules: entrance → combat → branch → boss → exit.
- Growth engine realizes edges with halls/rooms from the library.

**Phase 2 — Constraint solver (selective):**

- Use WFC or CSP **only where local kit adjacency is hard** (e.g. decorative fillers, facade consistency), not necessarily for the whole dungeon.

**Do not** start with pure BSP/drunkard carving into Skyrim kit space — remapping costs dominate.

---

## Design constraints the algorithm must respect

- Z-primary rotation (see `constraints/skyrim-engine.md`).
- 2D (or 2.5D) overlap on XY; ramps as first-class height-changing tiles.
- Library may be sparse — algorithm must fail loudly or backtrack, not hang.
- Budgets: max blocks, max refs, max nav quads — soft constraints in scoring.

---

## Open questions

- Prefer lattice-snapped exits (every 256/512) vs free float? Mundusform uses authored offsets (often 512).
- Are loops (cycles) required for v1? Affects growth vs grammar priority.
- Multi-cell interiors vs single interior cell sprawl — layout bounds differ.
