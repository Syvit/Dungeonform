# ADR 0001: Base Dungeonform on Mundusform

- **Status:** Accepted  
- **Date:** 2026-08-27  
- **Tags:** foundation, licensing, ingest  

## Context

We want fully procedural tile-based dungeons in Skyrim SE with working navmesh and an export path to editable ESP data. Building that stack from scratch would repeat hard problems Mundusform already solved:

- JSON-defined blocks with forms, exits, bounding boxes, and nav quads  
- Z-rotation of whole blocks around exit bearings  
- Navmesh tile stitching across placed pieces  
- Player navmesh + cell snapshot authoring tools  
- SSEEdit Pascal script export for offline pipelines  
- Proven relationship to Undaunted-style runtime hosts and a SkyMP-oriented fork ([hefftv/Mundusform](https://github.com/hefftv/Mundusform))

Mundusform is MIT-licensed (© 2020 Bryn Stringer). Plugin logic lives under `Undaunted/` for historical reasons.

## Decision

**Dungeonform will base its implementation on Mundusform** (preferentially the hefftv fork, with kaosnyrb/Mundusform as upstream reference): ingest sources, preserve license/attribution, and evolve the generator and public API in-tree rather than reimplementing placement/nav/export from zero.

Phase 0 of Dungeonform may contain documentation only; Phase 1 performs the code ingest.

## Consequences

### Positive

- Immediate access to a working tile model (`Block`, `BlockLibary`, `BuildRift`, etc.).  
- Authoring guides and wiki knowledge transfer cleanly into `docs/`.  
- Offline SSEEdit workflow remains available for content shippers.  
- Clear MIT compliance path.

### Negative / risks

- Historical naming (`Undaunted`, `BlockLibary` typo, `enterance`) may confuse newcomers until cleaned up carefully.  
- SKSE/runtime age may require porting effort for modern AE builds.  
- Inherited generator is a short rift walk — must be replaced/extended (see [ADR 0002](0002-tile-graph-generator.md)) without breaking export.  
- Coupling to Undaunted-era APIs needs a compatibility layer during migration.

### Follow-ups

- Record an exact ingest method (subtree, vendored copy, or history-preserving import).  
- Inventory Papyrus natives and datafiles during Phase 1.  
- Keep docs marking **inherited** vs **planned** until parity is real.  
