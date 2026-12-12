# Tile pack format

How Dungeonform expects tile packs to be packaged.

> **Status (2026-08-27):** Runtime loading follows **Mundusform** today. See [ADR 0004](../docs/decisions/0004-mundusform-block-format-and-upload.md).

## Runtime layout (what the SKSE plugin loads)

```text
Data/Mundusform/
  Settings.json          # [key, value, description] tuples
  Blocks/
    MyHall01.json        # one Mundusform array block per file (top-level only)
    MyRoom01.json
  Rifts/                 # optional preauthored ref lists (legacy)
    SomeRift.json
```

- **No `pack.json` manifest** at runtime — the plugin scans `Blocks/*.json` on `InitSystem`.  
- **Tile “upload”** = install JSON files under `Blocks/` via MO2 or manual copy.  
- Sample block: [DweFacadeHallSm1way01.json](https://github.com/hefftv/Mundusform/blob/master/datafiles/Mundusform/Blocks/DweFacadeHallSm1way01.json).

Authoring guide: [block-authoring.md](../docs/guides/block-authoring.md).

## Planned pack layout (offline / tooling — not runtime yet)

For future tooling, CI, and the offline graph generator, we may also use a richer pack folder:

```text
my-nordic-pack/
  pack.json           # manifest: id, version, theme, tile list
  tiles/
    corridor-01.json  # tile definitions (see schemas/tile.schema.json)
    chamber-01.json
  refs/
    forms.json        # placeholder map: logical ref → Skyrim form ID / editor ID
  navmesh/
    corridor-01.json  # placeholder navmesh / portal data per tile
  assets/             # optional: previews, notes (not required at runtime)
```

## Manifest (`pack.json`) — conceptual fields

| Field | Purpose |
|-------|---------|
| `id` | Stable pack id (`nordic-crypts-v1`) |
| `version` | Semver for the pack |
| `theme` | Default theme tag(s) |
| `tiles` | List of relative paths or tile ids |
| `socketDefaults` | Optional default size class / tag conventions |
| `compatibility` | Engine / Skyrim edition notes |

## Tile JSON

Each tile file conforms (eventually) to `schemas/tile.schema.json`:

- **id** — unique within pack
- **type** — e.g. `corridor`, `chamber`, `junction`, `stair`, `cap`
- **size** — footprint in grid units
- **exits[]** — sockets (direction, tags, size class)
- **tags[]** — gameplay / theme filters
- **refs** — placeholder object for form / mesh / furniture anchors
- **navmesh** — placeholder for navigation / portal linkage

## Form IDs (`refs`)

Packs should not bury raw load-order-dependent form IDs in scattered files without a map.

Recommended approach:

1. Tile JSON uses **logical keys** (`refs.staticMesh`, `refs.doorMarkers[]`).
2. `refs/forms.json` maps those keys to editor IDs or namespaced form IDs for a given master/plugin.
3. Export tooling resolves logical → concrete at ESP build time.

Until tooling exists, examples may use empty objects or string placeholders.

## Navmesh

Per-tile navmesh data is pack-local and **placeholder** in early schemas:

- Portal locations corresponding to sockets
- Optional cover / preferred path hints
- Link records produced at assemble time when tiles are instanced

Exact binary navmesh format for Skyrim is out of scope for scaffold docs; store JSON-friendly placeholders authors can fill later.

## Versioning & validation

- Validate tiles against `schemas/tile.schema.json` in CI once a validator exists.
- Bump pack `version` when sockets or footprints change incompatibly.
- Generator should record pack id + version in layout diagnostics for reproducibility.

## Distribution

Packs may ship as folders or zip archives. Do not commit large binary assets or `.esp` outputs to the core repo by default (see `.gitignore`).
