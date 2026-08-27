# Prior art: Skyrim dungeon tooling landscape

Practical map of tools adjacent to Dungeonform. Mark unknowns clearly; do not assume feature parity without a check.

---

## Creation Kit (CK)

**Role:** Authoritative editor for cells, refs, lighting, navmesh finalization, quests.

| Topic | Notes |
|-------|--------|
| Dungeon authoring | Manual kit-bashed interiors from kit pieces (Dwemer, Nordic, Cave, etc.) |
| Navmesh | CK navmesh tools are the “gold” bake Mundusform still relies on (post-import touch-save) |
| Procedural | No built-in tile WFC/BSP. `[FACT]` for stock CK |
| Limits | Large interiors / dense refs become painful to edit and load; exact ceilings vary — see `constraints/skyrim-engine.md` |
| Fit for Dungeonform | **Downstream consumer** of generated ESP content, not the generator |

`[UNKNOWN]` Best CK version/workflow for AE vs SE for generated navmeshes (version skew with SKSE plugins).

---

## SSEEdit / xEdit

**Role:** Scriptable ESP surgery; Mundusform’s export target.

| Topic | Notes |
|-------|--------|
| Mundusform path | Apply generated `.pas` Edit Script to a cell in a target mod |
| Strengths | Deterministic record writing; good for CI-ish bake once script is solid |
| Risks | Script fragility across xEdit versions; FormID / load-order assumptions in block JSON (`plugin` + decimal FormID without LO) |
| Fit | Keep as **primary bake path** for parity with Mundusform unless a better ESP writer is proven |

Links: [SSEEdit (Nexus)](https://www.nexusmods.com/skyrimspecialedition/mods/164)

`[UNKNOWN]` Whether modern xEdit JS/Pascal APIs change how navmesh records must be written vs Mundusform-era scripts.

---

## Mundusform

Deep dive: [`mundusform.md`](mundusform.md).

Summary: SKSE in-game block stitcher + nav quad tool + cell snapshot → SSEEdit. Closest prior art.

Nexus: [Mundusform](https://www.nexusmods.com/skyrimspecialedition/mods/37348) — “proves block-based dungeon generation is possible”; not a playable dungeon mod by itself.

---

## Undaunted

**Role:** Gameplay mod (bounties / rifts) that Mundusform tooling was split from.

| Topic | Notes |
|-------|--------|
| Relation | Mundusform README: navmesh/dungeon tools were too useful to keep only in Undaunted |
| Rifts | Runtime modular instances; inspiration for “rift” naming in `RiftManager` |
| Bounties JSON | Form spawn format shared conceptually with Mundusform form lists ([Undaunted bounty wiki](https://github.com/kaosnyrb/Undaunted/wiki/Creating-new-bounties)) |
| Fit | Study for **runtime instance UX** and content tagging; Dungeonform may stay author-time bake-first |

`[UNKNOWN]` How much Undaunted still depends on Mundusform-generated cells vs fully runtime placement today.  
`[UNKNOWN]` Current Nexus/GitHub canonical Undaunted repo state relative to Mundusform APIs.

---

## SKSE

**Role:** Native plugin host for generation, PlaceAtMe-scale placement, export hooks.

| Topic | Notes |
|-------|--------|
| Mundusform | Built as SKSE64 plugin under `Undaunted/` sources |
| Papyrus | Capture / export scripts call natives |
| Fit | Likely required for in-engine prototype; optional if Dungeonform goes fully offline ESP writer |

Link: [skse.silverlock.org](https://skse.silverlock.org/)

`[UNKNOWN]` AE Address Library / CommonLibSSE-NG porting cost for forking Mundusform vs rewrite.

---

## SkyMP / multiplayer stacks

**Role:** Constraint and distribution target for hefftv Mundusform (“Attempting to fit to SkyMP”).

| Topic | Notes |
|-------|--------|
| Concern | Dynamic PlaceAtMe / cell mutation / form sync may not match SkyMP replication model |
| Safer path | Bake static cells to ESP and load as normal world data — closer to “vanilla” sync assumptions `[SPECULATION]` |
| Detail track | [`../constraints/skymp.md`](../constraints/skymp.md) |

`[UNKNOWN]` Which SkyMP fork/protocol is in scope (legacy SkyMP vs other multiplayer projects).  
`[UNKNOWN]` Whether generated interiors need special cell ownership / streaming rules.

---

## Other related / inspirational tools

| Tool / idea | Relevance | Confidence |
|-------------|-----------|------------|
| Kitbash / tile kits in CK | Source geometry for blocks | High |
| NifSkope / Outfit Studio | Mesh inspection for socket alignment | Medium |
| Recast/Detour (external) | Offline nav ideas — **not** Skyrim-native format `[SPECULATION]` | Low until format mapped |
| Other proc-dungeon Skyrim mods | Possible runtime competitors; inventory needed | `[UNKNOWN]` — survey later |
| Diablo/Warframe tile systems | Design reference for sockets & mission graphs | Conceptual |

---

## Landscape fit matrix (draft)

| Approach | Authoring | Runtime | CK editable | SkyMP-friendly (guess) |
|----------|-----------|---------|-------------|------------------------|
| Manual CK | High | None | Yes | Yes |
| Mundusform bake | Medium (JSON blocks) | Gen then bake | Yes after import | Likely if static ESP `[SPECULATION]` |
| Fully runtime PlaceAtMe every run | Medium | High | No (ephemeral) | Risky `[SPECULATION]` |
| Offline gen → ESP (Dungeonform target?) | Medium | None | Yes | Likely `[SPECULATION]` |

---

## Next research actions

1. Inventory Undaunted ↔ Mundusform coupling from current public sources.
2. Record xEdit version used successfully with Mundusform `.pas` output.
3. Clarify SkyMP target product before designing sync constraints.
4. Survey Nexus for other procedural interior tools to avoid duplicate work.
