# Tile pack format

How Dungeonform expects tile packs to be packaged. Format is a **design target**; loaders are not implemented in this scaffold.

## Pack layout (proposed)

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
