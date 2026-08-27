# Procedural generator overview

High-level design for Dungeonform’s dungeon layout generator. Nothing here implies a shipping plugin yet.

## Goals

- Produce a **connected** tile graph that fits a requested size and theme.
- Be **deterministic** for a given seed + pack + request.
- Prefer valid layouts via **constraint-aware selection** and **backtracking**, not post-hoc repair alone.
- Stay pack-driven: authors supply tiles; the generator does not hard-code Skyrim geometry.

## Inputs

| Input | Role |
|-------|------|
| **Seed** | Initializes the PRNG; same seed ⇒ same layout (given fixed packs/request). |
| **Dungeon request** | Size budget, theme, required rooms, constraints (see `schemas/dungeon-request.schema.json`). |
| **Tile pack(s)** | Candidate tiles with sockets, tags, and refs (see tile pack format). |

## Core loop (conceptual)

1. **Initialize** — Create an empty layout; place a start / entrance tile (or a seed cell from the request).
2. **Open sockets** — Maintain a frontier of unmatched exits (direction + socket profile).
3. **Select** — For a chosen open socket, filter pack tiles by:
   - Compatible opposing socket (see [socket-system.md](socket-system.md))
   - Theme / tags
   - Size remaining and placement bounds
   - Soft weights (rarity, corridor vs chamber bias)
4. **Place or reject** — Try placement; update occupancy and frontier.
5. **Backtrack** — If no candidate works, undo recent placements up to a search budget.
6. **Satisfy requirements** — Ensure required rooms appear (force placement windows or reserved slots).
7. **Close** — Prefer dead-end tiles or socket closures so the graph is finished within size limits.
8. **Emit** — Layout graph + instance transforms + pack refs for later ESP export.

## Grammar (soft)

Tiles are not a formal CFG yet, but packs can encode grammar-like rules via:

- **Tags** — e.g. `corridor`, `chamber`, `boss`, `entrance`
- **Socket tags / size classes** — control which pieces may abut
- **Request constraints** — max dead ends, min chambers, banned tags

Future work may add explicit production rules (`corridor → corridor | junction | chamber-entrance`).

## Tile selection

Selection should be weighted and filtered, not purely random among all tiles:

1. Hard filters (socket match, bounds, uniqueness caps).
2. Soft weights (theme affinity, repetition penalty, progress toward required rooms).
3. Deterministic pick from the filtered weighted set using the seeded PRNG.

## Backtracking

- Depth-limited or node-budgeted search so generation fails loudly instead of hanging.
- Prefer undoing the most constrained recent choice (or the socket with fewest remaining candidates).
- On exhaustion: report failure reason (size too small, missing boss socket, incompatible pack).

## Constraints (examples)

- Bounding box / cell count max–min
- Required room types and counts
- Max branch depth or dead-end count
- Vertical travel budget (Up/Down sockets)
- No overlapping footprints
- Connectivity: all places reachable from entrance (and optionally to exit)

## Outputs

- Instance list: `{ tileId, transform, instanceId }`
- Socket graph edges for debugging
- Diagnostics: seed, attempts, backtrack count, unmet constraints

Export to Skyrim forms is a **downstream** step (SSEEdit / ESP tooling), not part of the pure layout solver.
