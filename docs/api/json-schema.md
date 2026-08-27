# Tile / block JSON documentation

Status: documents the **inherited Mundusform array JSON** (from the public wiki) and a **planned** object schema for Dungeonform. No schema files are checked into this repo yet.

## Inherited format (Mundusform wiki)

A block is a JSON **array** with six slots:

```json
[
  ["hall", 0, 0, 0],
  [-256, -256, 512, 512],
  ["DweFacadeHallSm1way01", 0, 0, 0, 128],
  [
    ["Skyrim.esm", 348439, 0, 0, 0, 0, 0, 0, 100]
  ],
  [
    [0, -256, 0, 128],
    [0, 0, 0, 128],
    [0, 256, 0, 128]
  ],
  [
    ["DweFacadeHallSm1way01", 0, 512, 0, 128, 0]
  ]
]
```

### Slot 0 — Type and offset

```text
[ type:string, offsetX:number, offsetY:number, offsetZ:number ]
```

| Field | Notes |
| --- | --- |
| `type` | `entrance` \| `hall` \| `room` \| `exit` \| `end` \| … |
| offsets | Usually `0,0,0`; prefer entrance-centered authoring |

### Slot 1 — Bounding box

```text
[ x:number, y:number, width:number, height:number ]
```

XY footprint for overlap rejection.

### Slot 2 — Entrance tile

```text
[ entranceType:string, x:number, y:number, z:number, tileSize:number ]
```

Identifies which exit sockets can attach. Keep pose at origin when possible.

### Slot 3 — Form list

Array of:

```text
[ plugin:string, formId:number, x, y, z, rotX, rotY, rotZ, scalePercent ]
```

- `formId` decimal, load-order stripped.  
- Rotations in degrees; **Z preferred**.  
- `scalePercent`: `100` = 100%.

### Slot 4 — Navmesh tiles

Array of:

```text
[ x:number, y:number, z:number, tileSize:number ]
```

Centers of quads; uniform `tileSize` per tileset strongly recommended.

### Slot 5 — Exits

Array of:

```text
[ requiredEntranceType:string, x, y, z, tileSize, bearingDegrees ]
```

`bearingDegrees` yaws the **child** block (and its forms/nav/exits).

---

## Informal JSON Schema (inherited block)

Not a shipped `.schema.json` — descriptive only:

```json
{
  "$comment": "Mundusform inherited block — array form",
  "type": "array",
  "minItems": 6,
  "maxItems": 6,
  "items": [
    {
      "type": "array",
      "prefixItems": [
        { "type": "string" },
        { "type": "number" },
        { "type": "number" },
        { "type": "number" }
      ]
    },
    {
      "type": "array",
      "prefixItems": [
        { "type": "number" },
        { "type": "number" },
        { "type": "number" },
        { "type": "number" }
      ]
    },
    {
      "type": "array",
      "prefixItems": [
        { "type": "string" },
        { "type": "number" },
        { "type": "number" },
        { "type": "number" },
        { "type": "number" }
      ]
    },
    {
      "type": "array",
      "items": {
        "type": "array",
        "minItems": 9,
        "maxItems": 9
      }
    },
    {
      "type": "array",
      "items": {
        "type": "array",
        "minItems": 4,
        "maxItems": 4
      }
    },
    {
      "type": "array",
      "items": {
        "type": "array",
        "minItems": 6,
        "maxItems": 6
      }
    }
  ]
}
```

Libraries on disk are typically a JSON array of blocks or one file per block — **confirm exact on-disk layout during Phase 1 ingest** (do not invent paths here).

---

## Planned object schema (Dungeonform)

Goals: readable diffs, stable ids, tags/weights for the graph generator, explicit `schemaVersion`.

```json
{
  "schemaVersion": 1,
  "id": "dwe_hall_i_01",
  "type": "hall",
  "tags": ["dwemer", "corridor"],
  "weight": 1.0,
  "offset": [0, 0, 0],
  "boundingBox": { "x": -256, "y": -256, "width": 512, "height": 512 },
  "entrance": {
    "socket": "DweFacadeHallSm1way01",
    "x": 0, "y": 0, "z": 0,
    "tileSize": 128
  },
  "forms": [
    {
      "plugin": "Skyrim.esm",
      "formId": 348439,
      "pos": [0, 0, 0],
      "rot": [0, 0, 0],
      "scalePercent": 100
    }
  ],
  "nav": [
    { "x": 0, "y": -256, "z": 0, "tileSize": 128 },
    { "x": 0, "y": 0, "z": 0, "tileSize": 128 },
    { "x": 0, "y": 256, "z": 0, "tileSize": 128 }
  ],
  "exits": [
    {
      "socket": "DweFacadeHallSm1way01",
      "x": 0, "y": 512, "z": 0,
      "tileSize": 128,
      "bearing": 0
    }
  ]
}
```

### Planned field reference

| Field | Required | Notes |
| --- | --- | --- |
| `schemaVersion` | yes | Start at `1` |
| `id` | yes | Stable string key |
| `type` | yes | Same vocabulary as inherited |
| `tags` | no | Profile filters / placement rules |
| `weight` | no | Default `1.0` |
| `boundingBox` | yes | Footprint |
| `entrance` | yes | Socket + pose |
| `forms` | yes | May be empty only for debug stubs |
| `nav` | yes | Prefer non-empty for playable tiles |
| `exits` | yes | Empty only for true dead-end `end` pieces |

### Migration

1. Phase 1: parser accepts **inherited arrays** only.  
2. Phase 2+: accept objects; optional tool converts array → object.  
3. Do not break existing Mundusform libraries without a versioned loader.

---

## Validation rules (both eras)

- `type` non-empty.  
- `tileSize` > 0; warn on mixed sizes within one tileset.  
- Every exit `socket` should resolve to ≥1 block entrance or be capped by `end`.  
- Bounding box width/height > 0.  
- Form plugin strings non-empty; form ids ≥ 0.  

## Related docs

- [tile-model.md](../architecture/tile-model.md)  
- [block-authoring.md](../guides/block-authoring.md)  
- Upstream wiki: https://github.com/kaosnyrb/Mundusform/wiki/Adding-new-blocks  
