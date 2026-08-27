# Tile examples

Sample tile JSON aligned with [`schemas/tile.schema.json`](../../schemas/tile.schema.json). These are **illustrative** only — not shipped pack content and not tied to real Skyrim form IDs.

## Files

| File | Type | Notes |
|------|------|--------|
| [sample-corridor.json](sample-corridor.json) | `corridor` | Straight piece, N/S exits, size class `M` |
| [sample-chamber.json](sample-chamber.json) | `chamber` | Small room with three exits and placeholder refs/navmesh |

## Related

- Generation request example: [`../requests/sample-dungeon-request.json`](../requests/sample-dungeon-request.json)
- Pack packaging notes: [`../../design/data/tile-pack-format.md`](../../design/data/tile-pack-format.md)
- Socket matching: [`../../design/generator/socket-system.md`](../../design/generator/socket-system.md)

When you add examples, keep `id` values unique within this folder and update this table.
