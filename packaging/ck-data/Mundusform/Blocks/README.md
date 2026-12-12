# Mundusform / Blocks

Drop **one Mundusform array JSON file per tile** here (flat folder — no subdirs for active tiles).

At runtime / authoring init, the SKSE plugin loads `Data/Mundusform/Blocks/*.json` (see [ADR 0004](../../../docs/decisions/0004-mundusform-block-format-and-upload.md)).

## Where to get starter tiles

After cloning this repo with submodules:

```text
vendor/Mundusform/datafiles/Mundusform/Blocks/
```

Copy active `*.json` files into this folder (or into your MO2 mod’s `Mundusform/Blocks/`) when building an authoring or Nexus tile pack. Skip `disabled/` and `old/` unless you intentionally revive them.

Author guide: [block-authoring.md](../../../docs/guides/block-authoring.md).
