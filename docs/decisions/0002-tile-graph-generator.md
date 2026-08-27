# ADR 0002: Tile graph / WFC-style procedural layout

- **Status:** Accepted  
- **Date:** 2026-08-27  
- **Tags:** generator, proc-gen, determinism  

## Context

Mundusform’s dungeon build (documented as entrance → hall → room → hall → exit, then `end` caps) proves placement, rotation, overlap rejection, and nav stitching. It does **not** deliver the product vision of **fully procedural** dungeons: varied topologies, seed-stable exploration of a large layout space, and author constraints via tags/budgets.

Alternatives considered at the design level:

| Approach | Pros | Cons |
| --- | --- | --- |
| Keep / lightly randomize rift walk | Small change, stable | Low variety; not “full” proc-gen |
| Manual CK placement only | Max quality | Not procedural; abandons project goal |
| Room-and-corridor graph + tile binding | Controllable, seedable, readable | Needs backtracking; author socket discipline |
| Pure WFC on tiles | Strong local consistency | Harder global goals (entrance↔exit, quest path) |
| Hybrid graph skeleton + local WFC | Best of both | More implementation complexity |

SkyMP / multiplayer needs **determinism**: same seed and library ⇒ same layout.

## Decision

Dungeonform will implement a **seedable procedural layout engine** based primarily on a **room-and-corridor (tile connection) graph**, with optional **WFC- or constraint-style local solvers** for binding concrete blocks to graph nodes/edges.

The inherited `BuildRift` walk remains available as a **compatibility / regression** path during migration, not as the long-term default for `BuildDungeon`.

Authors continue to supply Mundusform-style tiles; the new engine consumes the same sockets, bounding boxes, and nav data ([tile-model.md](../architecture/tile-model.md)).

## Consequences

### Positive

- Aligns with [vision.md](../vision.md): meaningful seed variety.  
- Graph stage makes global constraints (reachability, room count, required tags) tractable.  
- Deterministic PRNG + stable iteration order supports SkyMP verification hashes.  
- Tile authors keep the existing authoring mental model (exits + types).

### Negative / risks

- More complex failure modes (unsatisfiable graphs) — need good errors and backtracking limits.  
- May demand richer metadata (`tags`, `weight`, `id`) beyond array JSON.  
- Risk of diverging from Mundusform libraries if socket rules are enforced more strictly.  
- WFC layer, if added early, can delay a working MVP — prefer graph-first in Phase 2.

### Follow-ups

- Specify PRNG and profile schema in a future ADR when implementing.  
- Implement reachability repair and `end` capping as mandatory stage-4 behavior.  
- Benchmark generation time for large room counts before runtime/SkyMP defaults.  
- Document author-facing behavior in [procedural-generation.md](../guides/procedural-generation.md).  
