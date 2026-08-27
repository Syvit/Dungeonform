# Socket / exit matching system

Sockets (also called exits) are the join points between tiles. Matching sockets is the primary hard constraint for placement.

## Directions

Canonical absolute directions on the dungeon grid:

| Id | Meaning |
|----|---------|
| `N` | North (−Y or +Y depending on engine convention; document pack convention once fixed) |
| `E` | East |
| `S` | South |
| `W` | West |
| `Up` | Vertical ascent (z+) |
| `Down` | Vertical descent (z−) |

Opposite pairs: `N↔S`, `E↔W`, `Up↔Down`.

When a tile is **rotated** in the horizontal plane, `N/E/S/W` sockets rotate with it. `Up`/`Down` do not rotate.

## Socket record (conceptual)

Each exit on a tile should eventually carry:

| Field | Purpose |
|-------|---------|
| `dir` | One of `N` \| `E` \| `S` \| `W` \| `Up` \| `Down` |
| `tags` | Compatibility labels (e.g. `stone-arch`, `cave-mouth`, `door-narrow`) |
| `sizeClass` | Coarse opening size (see below) |
| `offset` | Optional local position on the tile footprint for precise alignment |
| `required` | If true, this exit must eventually connect (no silent dead-end) |

Schema drafts may start simpler; this doc is the design target.

## Matching rules

Two sockets **A** (open frontier) and **B** (candidate tile exit) match when:

1. **Direction** — `B.dir` is the opposite of `A.dir` after candidate rotation is applied.
2. **Size class** — equal, or both in an allowed compatibility table (e.g. `M` may accept `M` only by default).
3. **Tags** — intersection non-empty, or both empty (treat empty as “generic”), or one side lists a wildcard tag if packs define one.
4. **Vertical** — `Up`/`Down` may impose extra rules (same shaft class, no horizontal tag reuse).

Non-matching candidates are hard-rejected before weighting.

## Size classes

Suggested starter set:

| Class | Intent |
|-------|--------|
| `S` | Narrow passage / single-file |
| `M` | Standard corridor / doorway |
| `L` | Wide hall / chamber mouth |
| `XL` | Grand / multi-tile opening (use sparingly) |

Packs may define a compatibility matrix; default is **exact match only**.

## Tags

Tags are pack-defined strings. Conventions to prefer:

- Material / kit: `nordic`, `dwemer`, `cave`
- Opening style: `arch`, `door`, `open`
- Gameplay: `locked-capable`, `trap-capable` (informational for content hooks)

Avoid overloading tags as a full grammar; use request constraints for global rules.

## Open frontier

The generator keeps a set of unmatched sockets. Placement:

1. Pick a frontier socket (heuristic: fewest candidates, or oldest).
2. Enumerate rotations + tiles that match.
3. On success, remove both sockets from the frontier and add any new unmatched exits from the placed tile.
4. Optional **cap** tiles can close a socket without placing a full room (dead-end piece).

## Failure modes

- Orphan required sockets when size budget is exhausted
- Size-class deadlocks (only `L` frontier left but pack has only `S` caps)
- Vertical shafts with no matching `Up`/`Down` partners

Diagnostics should name the stuck socket and remaining candidate count.
