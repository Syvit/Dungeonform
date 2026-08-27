# Constraints: SkyMP / multiplayer compatibility

**Status:** placeholder track. hefftv Mundusform README states *“Attempting to fit to SkyMP”*; concrete requirements are largely **`[UNKNOWN]`**. Do not block layout prototypes on this file — do gate any *runtime mutation* design on answers below.

---

## Why this matters

Dungeonform may:

1. **Bake** static interiors into ESP/ESM (closest to single-player Mundusform export), or  
2. **Generate at runtime** (PlaceAtMe / dynamic refs / dynamic nav), closer to Undaunted-style rifts.

Multiplayer stacks typically sync a subset of world mutations. Dynamic dungeon gen is a common failure point if clients disagree on seed, form IDs, or nav.

---

## Working hypotheses

| ID | Hypothesis | Confidence |
|----|------------|------------|
| H1 | Baked ESP cells behave like normal interiors for SkyMP and are the safest ship path | `[SPECULATION]` |
| H2 | Per-client `BuildRift` without a shared seed + deterministic placer will desync | High concept |
| H3 | Navmesh created only on one client will break remote pathing unless baked or replicated | `[SPECULATION]` |
| H4 | Temporary PlaceAtMe refs may not replicate the same way as ESP-placed statics | `[SPECULATION]` |

---

## Unknowns to resolve

### Product / protocol

- `[UNKNOWN]` Exact SkyMP (or fork) version/repo in scope for Dungeonform.
- `[UNKNOWN]` What world objects are authoritative server-side vs client-predicted.
- `[UNKNOWN]` Cell streaming / interior enter rules for custom cells.
- `[UNKNOWN]` Whether custom ESP masters must be identical byte-for-byte on all peers.

### Generation mode

- `[UNKNOWN]` Is runtime rift generation a v1 requirement or bake-only?
- `[UNKNOWN]` If runtime: is seed server-authoritative? Who runs the placer?
- `[UNKNOWN]` FormID allocation for newly created refs — collision risk across clients.

### Navmesh & AI

- `[UNKNOWN]` Can custom navmeshes in ESP be used as-is in SkyMP sessions?
- `[UNKNOWN]` Do followers/NPC packages path correctly in generated cells under MP?
- `[UNKNOWN]` Combat AI / spawn points needing sync.

### Saves / persistence

- `[UNKNOWN]` Should a generated dungeon persist in the shared world or be instance-scoped?
- `[UNKNOWN]` Instance teardown: ref cleanup, nav cleanup, memory.

### Tooling overlap

- `[UNKNOWN]` Diff hefftv Mundusform vs kaosnyrb for any SkyMP-specific commits/branches.
- `[UNKNOWN]` Existing SkyMP mods that ship procedural interiors — precedents?

---

## Design options (when we know more)

| Option | Summary | MP risk |
|--------|---------|---------|
| A. Offline/bake only | Gen → xEdit → ship ESP | Lowest `[SPECULATION]` |
| B. Server-authoritative seed | Server rolls seed; all clients deterministically place | Medium — needs bit-identical placer |
| C. Server spawns refs | Only server creates refs; clients receive sync | Depends on SkyMP spawn APIs `[UNKNOWN]` |
| D. Pre-baked pool | Generate N cells offline; runtime picks an ID | Low–medium |

**Interim recommendation:** Implement deterministic bake-first IR (seed → layout → ESP). Keep runtime placement as an optional backend behind the same IR so SkyMP can choose A/B later without a second layout engine.

---

## Checklist before claiming “SkyMP compatible”

- [ ] Target multiplayer product named + version pinned  
- [ ] ESP-only smoke test: enter generated cell with 2+ clients  
- [ ] Pathing test: NPC follows player through stitches  
- [ ] If runtime gen: desync test under intentional lag  
- [ ] Persistence/instance policy documented  

---

## Log

| Date | Note |
|------|------|
| 2026-08-27 | Scaffold created; no live SkyMP validation yet |
