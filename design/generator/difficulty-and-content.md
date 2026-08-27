# Difficulty and content hooks (planned)

High-level placeholders for post-layout (or during-layout) content. **Not implemented** in the scaffold; these are extension points so packs and requests can grow without redesigning the core solver.

## Separation of concerns

| Layer | Responsibility |
|-------|----------------|
| **Layout** | Tiles, sockets, connectivity, bounds |
| **Content hooks** | Encounters, loot, lighting, traps density |
| **Export** | Form IDs, references, ESP/SSEEdit |

Layout can succeed with all content densities at zero. Content systems should degrade gracefully when a pack has no markers.

## Encounter density

- Request fields (planned): `encounterDensity` (`none` \| `low` \| `medium` \| `high`), optional `bossRequired`.
- Tile tags / markers: `spawn-ambush`, `spawn-patrol`, `boss-arena`.
- Generator (or a pass after layout) assigns spawn points from pack-defined anchors, scaled by density and dungeon length.

## Loot density

- Request: `lootDensity` with the same coarse enum.
- Anchors: chests, urns, display cases as pack refs — not invented by the solver.
- Bias: more loot deeper / in dead ends / in required treasure rooms when tags allow.

## Lighting density

- Request: `lightingDensity`.
- Pack provides light fixture refs and preferred spacing.
- Pass places fixtures along corridors and in chambers; dark themes may intentionally undershoot.

## Other planned hooks

- **Traps** — density + `trap-capable` sockets/tiles
- **Locked doors / keys** — graph annotation after layout (key before lock on path from entrance)
- **Faction / creature theme** — filter encounter tables, not geometry
- **Quest nodes** — required room tags already in the dungeon request; content pass fills them

## Non-goals (for now)

- Full Radiant quest generation
- Balancing DPS or leveled lists in-engine
- Claiming SKSE runtime spawning in this scaffold

When schemas gain these fields, document them in `CHANGELOG.md` and keep examples minimal.
