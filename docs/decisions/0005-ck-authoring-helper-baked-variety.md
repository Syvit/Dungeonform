# ADR 0005: CK authoring helper + baked variety (not runtime proc-gen)

- **Status:** Accepted  
- **Date:** 2026-12-12  
- **Tags:** creation-kit, packaging, product, generator  

## Context

Earlier docs mixed three product ideas: Mundusform-style **runtime** `SpawnRift` / PlaceAtMe, **offline** seeded layout JSON, and SSEEdit→CK **bake**. Maintainers clarified the ship target:

1. **Creation Kit authoring helper** — generate many (100s of) dungeons with little manual labor. Seeded generation, not per-playthrough runtime regen.
2. **Baked variety** for players — packaging mods ship many pre-generated cells/layouts. Limited runtime dynamicism only (e.g. enemy type rolls within engine-safe bounds). Do not exceed what SE can sustainably do.

This aligns with provisional OQ-3 bake-first ([ADR 0003](0003-offline-generator-and-ck-packaging.md)) and narrows the UX: authors want a **Generate dungeon** action in the toolbench, not an endless-dungeon SKSE gameplay mod as the primary product.

## Decision

### Product shape

| Layer | Role |
| --- | --- |
| **Author toolbench** | Seeded generator produces layouts; bake path writes ESP cell content; CK (with CKPE) polishes navmesh and saves. Goal: batch-create many unique baked dungeons. |
| **Player packaging** | FOMOD/Data mods ship **baked** cells / world data (variety at mod build or author batch time). Optional light runtime: enemy/loot variants, markers — not full tile re-stitch every load. |
| **Mundusform SKSE** | Vendored as the **engine** for generate/capture/nav during authoring (and regression). Runtime PlaceAtMe remains available as a **dev/preview** path, not the default player delivery mode for v1. |

### “Generate dungeon” in Creation Kit

v1 does **not** invent unsupported CK scripting APIs. Practical authoring helper:

1. **Seeded generate** (offline CLI and/or SKSE capture in SE) → layout IR.  
2. **Bake** via SSEEdit `.pas` (Mundusform path) into a target ESP/cell.  
3. **Open in CK + CKPE** → navmesh touch-save / optimize.  
4. Batch scripts wrap steps 1–2 so authors can produce **N** seeded cells with one command profile.

A future **CKPE-hosted UI** (“Generate dungeon” button) may wrap the same pipeline; it is an UX shell over bake, not a second generator. Until CKPE extension work lands, the CLI/PowerShell batch is the supported helper.

### Limited runtime dynamicism

Allowed in packaging mods:

- Encounter tables / leveled lists / enemy type swaps  
- Optional clutter / loot rolls that vanilla systems already support  
- Enabling one of many **pre-baked** cells by quest/seed index  

Not in v1 player path:

- Full procedural tile placement every cell load  
- Unbounded PlaceAtMe dungeon growth as the shipped experience  

## Consequences

### Positive

- Matches “100s of dungeons” authoring without CK hand-layout.  
- Player load stays engine-safe (static cells + light variance).  
- Clear priority: GP-1.1 vendor → golden bake pipeline → batch authoring → packaging profiles for many cells.

### Negative / follow-ups

- “Generate in CK” marketing must mean **toolbench → CK polish**, not a magic CK-internal WFC until a CKPE plugin exists.  
- Need batch bake tooling (seeds × profiles → many cells) as a first-class goalpost after GP-1.4.  
- Update vision/roadmap language that implied primary runtime proc-gen for players.  
- Enemy/loot runtime hooks stay thin and Papyrus/vanilla-friendly.

## References

- [ADR 0003](0003-offline-generator-and-ck-packaging.md) — offline CI + bake-first  
- [ADR 0004](0004-mundusform-block-format-and-upload.md) — Blocks/ tile install  
- [creation-kit-integration.md](../guides/creation-kit-integration.md)  
- [Mundusform Undaunted sources](https://github.com/hefftv/Mundusform/tree/master/Undaunted)  
