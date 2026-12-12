# Limited runtime variance (packaging)

Player-facing dynamicism that stays **within Skyrim engine norms**. Not full procedural tile regen ([ADR 0005](../../docs/decisions/0005-ck-authoring-helper-baked-variety.md)).

**Status:** design draft — no Papyrus shipped in Dungeonform yet.

---

## Allowed (v1 packaging mods)

| Mechanism | What varies | Engine surface |
| --- | --- | --- |
| **Cell pick** | Which pre-baked dungeon the player enters | Quest aliases / random `ObjectReference` door teleport to `DFDungeon_Seed_*` |
| **Enemy types** | Actor base or leveled list at markers | Place actors in CK on markers, or refill LVLN / `PlaceAtMe` **once** on cell attach from a small table |
| **Loot** | Chest contents | Leveled items / `AddItem` on first visit flag |
| **Difficulty knobs** | Count multipliers | Quest stage or global → enable/disable preplaced encounter refs |

## Disallowed (v1)

- Re-running Mundusform `SpawnRift` / PlaceAtMe tile stitch on every visit  
- Unbounded ref growth  
- Custom navmesh rebuild at runtime  

Preview generate in SE remains an **author toolbench** feature, not the player delivery mode.

---

## Suggested data model

```text
Dungeonform_EncounterTable.json  (or ESP form lists)
  theme: nordic
  tiers: [easy, medium, hard]
  entries: [ { editorId or formHint, weight }, ... ]

Cell metadata (quest or JSON sidecar):
  cellEditorId, theme, encounterTier[], lootProfile
```

Keep tables small (dozens of rows, not thousands). Prefer vanilla / DLC forms for portable packs.

---

## Implementation order

1. Baked cells exist (GP-1.4+).  
2. Door/quest picks random cell EditorID from pack index.  
3. Optional: on first enter, enable one encounter package from a table.  
4. MCM only if needed — defaults should work without it.

---

## Related

- [batch-bake-pipeline.md](../authoring/batch-bake-pipeline.md)  
- [ADR 0005](../../docs/decisions/0005-ck-authoring-helper-baked-variety.md)  
