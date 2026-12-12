# Papyrus API (planned)

Status: **planned Dungeonform surface**. Inherited Mundusform natives (what ships today in the submodule) are inventoried in [mundusform-capability-inventory.md](../architecture/mundusform-capability-inventory.md) — script `Mundusform_SystemScript` with `InitSystem`, `SpawnRift`, `CaptureArea`, etc.

Names below are the **Dungeonform design target** for a future dedicated API (seed/profile/`BuildDungeon`), not a second parallel toolbench.

## Design goals

- Seedable, profile-driven builds for hosts and SkyMP.  
- Thin Papyrus; heavy work in SKSE.  
- Clear success/failure to scripts (bool + error string or result enum).  
- Non-breaking path: keep a compatibility wrapper around inherited rift build during migration.

## Script namespace (planned)

Illustrative:

```papyrus
ScriptName Dungeonform Hidden
{Native API for procedural tile dungeons. PLANNED — not shipped in this repo yet.}
```

Exact packaging (`Dungeonform.psc` vs extending an Undaunted-named script) will be decided at ingest; prefer a dedicated `Dungeonform` script to avoid clashing with bounty mods.

---

## Seed & profile

### `SetSeed`

```papyrus
; PLANNED
Bool Function SetSeed(Int seed) Global Native
```

- Sets the RNG seed for the next build.  
- Same seed + same profile + same library ⇒ same layout (determinism contract).  
- `Int` may be extended with a paired `SetSeed64` later if 32-bit proves insufficient.

### `SetProfile` / `LoadProfile`

```papyrus
; PLANNED — one of these shapes
Bool Function SetProfile(String profileId) Global Native
Bool Function LoadProfileFromFile(String path) Global Native
```

Profiles select tileset filters, room budgets, tags, etc. File format TBD (JSON alongside block libraries).

### `GetSeed`

```papyrus
; PLANNED
Int Function GetSeed() Global Native
```

---

## Build

### `BuildDungeon`

```papyrus
; PLANNED
Bool Function BuildDungeon(ObjectReference anchor) Global Native
```

- Generates into the anchor’s cell (or a configured staging cell), origin at `anchor`.  
- Uses current seed + profile + loaded library.  
- Returns `false` on validation/generation failure (see `GetLastError`).

### `BuildDungeonWithSeed`

```papyrus
; PLANNED convenience
Bool Function BuildDungeonWithSeed(ObjectReference anchor, Int seed) Global Native
```

Equivalent to `SetSeed` + `BuildDungeon`.

### Compatibility: `BuildRift` (inherited)

Mundusform C++:

```text
void BuildRift(VMClassRegistry* registry, TESObjectREFR* Target,
               TESObjectCELL* cell, TESWorldSpace* worldspace);
```

Papyrus binding name may differ in datafiles; **document the real signature after Phase 1 ingest**. Dungeonform should retain a compatibility native that delegates to the legacy walk until hosts migrate.

---

## Library control

```papyrus
; PLANNED
Bool Function LoadBlockLibrary(String pathOrId) Global Native
Bool Function ReloadBlockLibraries() Global Native
Int  Function GetBlockCount() Global Native
```

Inherited startup currently loads configured JSON via plugin startup managers; Papyrus may only need reload hooks for authoring sessions.

---

## Queries (planned)

Useful for hosts after a successful build:

```papyrus
; PLANNED
Int Function GetPlacedBlockCount() Global Native
Float[] Function GetEntrancePosition() Global Native
Float[] Function GetExitPosition() Global Native
String Function GetLayoutHash() Global Native
String Function GetLastError() Global Native
```

`GetLayoutHash` supports SkyMP verification without shipping full geometry.

---

## Export (optional)

```papyrus
; PLANNED — may remain a separate capture power as in Mundusform
Bool Function ExportLastDungeonToPas(String filename) Global Native
```

Inherited workflow writes `UndauntedRift.pas` via the Capture Area power; a native export keeps automation possible.

---

## Usage sketch (planned)

```papyrus
; PLANNED example — do not compile against this repo yet
Function StartProcDungeon(ObjectReference anchor)
    If !Dungeonform.SetProfile("dwemer_medium")
        Debug.Trace(Dungeonform.GetLastError())
        Return
    EndIf
    If !Dungeonform.BuildDungeonWithSeed(anchor, Utility.RandomInt(1, 0x7FFFFFFF))
        Debug.Trace(Dungeonform.GetLastError())
        Return
    EndIf
    ; Host: move player, spawn enemies near GetEntrancePosition()
EndFunction
```

---

## Error handling

| Code / message (illustrative) | Meaning |
| --- | --- |
| `E_LIBRARY_EMPTY` | No blocks loaded |
| `E_PROFILE` | Unknown or invalid profile |
| `E_GENERATION` | Backtrack exhausted / unsatisfiable |
| `E_ANCHOR` | Missing cell/worldspace |
| `E_NAVMESH` | Stitch produced critical gaps (policy TBD: soft vs hard fail) |

## Open questions

- AE vs SE Papyrus `Int` seed width  
- Whether builds are synchronous only or need a latent/`Wait` friendly job queue for large dungeons  
- Multi-cell / multi-level support  

Capture decisions in new ADRs; update this file when natives land.  
