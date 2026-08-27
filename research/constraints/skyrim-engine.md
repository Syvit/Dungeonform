# Constraints: Skyrim engine

Hard and soft limits that shape Dungeonform’s tile generator. Numbers without citations are **`[UNKNOWN]` / `[SPECULATION]`** — replace with measured values when available.

---

## Cells and world layout

| Constraint | Notes | Confidence |
|------------|-------|------------|
| Interior cells | Procedural dungeons typically land in **interior** cells (Mundusform user-cell via SSEEdit) | High |
| Exterior grid | 4096×4096 unit cells; less relevant for classic interiors | High |
| Cell sprawl | A “dungeon” can be one large interior or linked cells via load doors | High |
| Multi-cell gen | Load doors need paired teleports + navmesh portals — harder than single-cell stitch | Med |

`[UNKNOWN]` Practical max XY extent of an interior before CK/pathing/editor pain for kitbashed content.  
`[SPECULATION]` Prefer single interior with bounded AABB for v1; multi-cell later.

Mundusform collision checks are **2D AABB** only — stacked floors need explicit policy.

---

## References / forms

| Constraint | Notes | Confidence |
|------------|-------|------------|
| Form lists in blocks | `plugin` + decimal FormID (load-order stripped) + pos/rot/scale% | High (Mundusform wiki) |
| PlaceAtMe gen cost | Runtime spawn of every ref during `BuildRift` — scales poorly with huge dungeons | Med |
| Duplicate statics | Many kit pieces repeated — ESP size and save/load cost grow | Med |
| Persistent vs temporary | Baked ESP refs are persistent world data; runtime PlaceAtMe differs for saves/MP | High concept |

`[MEASURE]` Ref count vs load time for Mundusform-sized rifts.  
`[UNKNOWN]` Soft/hard engine caps that cause instability (community lore varies; verify).

---

## Navmesh / pathing

| Constraint | Notes | Confidence |
|------------|-------|------------|
| Complexity | Dense/poor nav → CPU and AI issues | High concept |
| Quad size consistency | Mundusform may fail connecting different sizes | High (wiki) |
| Post-import CK save | Required in Mundusform workflow — unknown root cause | High that it’s required; cause `[UNKNOWN]` |
| Cover / preferred paths | Advanced nav features likely absent from simple quad export | `[SPECULATION]` |
| Actors | Followers, combat pathing, cascading doors — test with real AI | Open |

See `algorithms/navmesh-stitching.md`.

---

## Lighting and FX

| Constraint | Notes | Confidence |
|------------|-------|------------|
| Light refs | Each light is a ref; excess lights hurt performance | High concept |
| Shadow lights | Especially expensive; kits often use many torches | Med |
| Portal-based interiors | Lighting seams at tile joins if not authored coherently | Med |
| Cubemaps / room bounds | `[UNKNOWN]` how often kit tiles rely on room markers / RB that break when relocated |

**Guidance:** Treat lights as first-class block budget; consider “light LOD” variants of tiles for large gens. `[SPECULATION]`

---

## Collision / physics

| Constraint | Notes | Confidence |
|------------|-------|------------|
| Mesh collision | Comes with placed NIFs; stitch gaps cause stuck spots | High |
| Havok complexity | Very dense collision can hitch | Med |
| Water / hazards | Special cases; out of scope until layout stable | — |

---

## Rotation quirks (critical)

| Constraint | Notes | Confidence |
|------------|-------|------------|
| Z rotation | Reliable axis for block bearing in Mundusform | High |
| X/Y rotation | Wiki: “flakey and may not produce the desired results” on forms | High |
| Authoring convention | Build blocks entrance at origin facing **+Y**; engine rotates by exit bearing | High |
| Nav + exits + forms | Must share the same rotation transform (`RotateAroundPivot`) | High |

**Dungeonform rule:** Design the socket system around **yaw-only** placement unless a measured exception is proven for specific form types.

---

## ESP / ESM workflow

| Constraint | Notes | Confidence |
|------------|-------|------------|
| Master files | Block FormIDs depend on declared masters (`Skyrim.esm`, DLCs, …) | High |
| Generated ESP | Should remain CK-editable (Mundusform goal) | High |
| Overwrite risk | Regenerating same cell EditorID needs a clear versioning policy | Med |
| Compression / ESL | `[UNKNOWN]` whether generated records play nice with light plugins / ESL flags |

---

## SKSE / Papyrus

| Constraint | Notes | Confidence |
|------------|-------|------------|
| SKSE required for in-game gen/tools | Mundusform model | High |
| Papyrus latency | Fine for tools; poor for huge synchronous builds | Med |
| Version coupling | SE vs AE runtime / Address Library | High risk area |

---

## Soft budgets (placeholders — fill via EXP)

| Budget | Draft target | Status |
|--------|--------------|--------|
| Max blocks / dungeon | TBD | `[MEASURE]` |
| Max refs | TBD | `[MEASURE]` |
| Max nav quads | TBD | `[MEASURE]` |
| Max shadow lights | TBD | `[MEASURE]` |
| Max generation retries | Mirror Mundusform breakers initially | — |

---

## Design implications

1. Prefer **bake-to-ESP** over perpetual runtime spawn for shipping content.
2. Enforce yaw-only tile placement + lattice-friendly socket offsets.
3. Fail generation on nav disconnect / AABB explosion rather than exporting broken cells.
4. Keep masters explicit in block assets; validate FormIDs at library load.
