# Vision: Fully procedural tile dungeons in Skyrim

## Problem

Skyrim dungeon content is almost entirely hand-authored. Modders can place tiles in the Creation Kit, but they cannot ask the engine for a **new, complete, navigable dungeon** from a seed and a tile library. Mundusform proved that JSON-defined blocks plus navmesh stitching and SSEEdit export can lay out Diablo-/Warframe-style dungeons offline. That proof-of-concept still leaves gaps:

- Generation is a short fixed walk (entrance → hall → room → hall → exit, then `end` caps), not a rich procedural layout.
- Authoring and runtime are oriented around a toolbench / Undaunted “rift” workflow, not a first-class dungeon API.
- Multiplayer / SkyMP needs deterministic, seedable layouts that clients and servers can agree on.

## Goal

**Dungeonform** extends Mundusform’s tile/block foundation so that a seed + tile library + generation profile can produce a **fully procedural, tile-based dungeon** with:

1. Coherent room-and-corridor (or graph/WFC-constrained) topology  
2. Correct Z-only rotations and exit matching  
3. Merged walkable navmesh  
4. Export to editable SSEEdit / ESP **and/or** runtime spawn for mods and SkyMP  

“Fully procedural” means: given the same seed and library version, the same layout is reproducible; changing the seed yields meaningfully different topologies within author constraints (tags, budgets, tileset), not a single canned path with random decoration.

## Non-goals (near term)

- Replacing the Creation Kit for mesh/collision authoring  
- Guaranteeing CK-perfect navmesh without a light refine step (Mundusform already notes a CK touch-up after import)  
- Shipping a full gameplay loop (quests, loot tables, enemy AI packages) — those consume Dungeonform output via Papyrus / host mods  
- Inventing a new tileset art pipeline independent of vanilla / mod meshes  

## Relationship to Mundusform

| Area | Mundusform (inherited) | Dungeonform (planned) |
| --- | --- | --- |
| Block JSON + types | Hall / room / entrance / exit / end | Same core model; richer tags & constraints |
| `Block`, `BlockLibary`, `BuildRift` | Place and stitch blocks | Generalize to `BuildDungeon` + seed API |
| Player navmesh tool | Rough block navmeshes | Keep as authoring aid |
| Cell snapshot | Capture refs → blocks | Keep; feed procedural libraries |
| SSEEdit `.pas` export | Offline editable cells | Keep; add runtime path |
| Generator | Linear rift-style walk | Graph / room-corridor / WFC-style layout |

Plugin sources live under `Undaunted/` in Mundusform historically (shared lineage with the Undaunted bounty mod). Dungeonform will ingest and rename/repackage carefully; see [ADR 0001](decisions/0001-fork-mundusform.md).

## Relationship to Undaunted

[Undaunted](https://github.com/kaosnyrb/Undaunted) is a dynamic bounty / content mod. Mundusform was split out because dungeon/navmesh tools were useful beyond Undaunted rifts. Dungeonform should remain **usable by Undaunted-style hosts** (spawn a rift dungeon into a cell) without requiring Undaunted. Host mods call the Papyrus/SKSE surface; Dungeonform owns layout, tiles, and navmesh merge.

## Relationship to SkyMP

The [hefftv/Mundusform](https://github.com/hefftv/Mundusform) fork explores fitting this stack to **SkyMP**. Dungeonform’s vision for multiplayer:

- **Deterministic generation** from a shared seed so all peers reconstruct the same layout.  
- Prefer shipping a **layout description** (placements + navmesh graph) rather than only opaque ESP blobs when syncing.  
- Defer networking protocol details to SkyMP / host; Dungeonform provides the pure generation core and a clear “layout result” model.

Exact SkyMP integration is **Phase 4** on the [roadmap](roadmap.md).

## Success criteria

- Authors can add tiles following [block-authoring](guides/block-authoring.md) and see them used in varied layouts.  
- Developers can call a documented seedable API ([papyrus.md](api/papyrus.md)) and get a walkable dungeon.  
- Offline export remains editable in SSEEdit / CK.  
- License and attribution for Bryn Stringer’s Mundusform (MIT) remain intact.  

## Audience

- **Tile authors** — Creation Kit / in-game snapshot workflow  
- **Mod developers** — Papyrus + SKSE consumers  
- **Engine / plugin contributors** — C++ generator, navmesh stitcher, export  
- **SkyMP integrators** — deterministic layout consumers  
