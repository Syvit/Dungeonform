# ADR 0006: Keep Mundusform / Undaunted names through bake MVP

- **Status:** Accepted  
- **Date:** 2026-12-12  
- **Tags:** packaging, naming, ingest  

## Context

Vendored sources live under `vendor/Mundusform/Undaunted/` with C++ namespace `Undaunted`, Papyrus script `Mundusform_SystemScript`, plugin files `Mundusform.dll` / `Mundusform.esp`, and export `UndauntedRift.pas`. Dungeonform is the product name for docs, offline tools, and Nexus packaging.

Renaming now (namespace, DLL, ESP, Papyrus, `.pas`) would touch every authoring script, Nexus dependency, and wiki muscle memory before we have a verified bake loop on a developer machine. GP-1.5 asked for an explicit keep-vs-rename decision.

## Decision

**Keep Mundusform / Undaunted identifiers for the SKSE toolbench through the bake MVP** (through GP-1.4 close and first batch ESP tooling).

| Layer | Name now | Change when |
| --- | --- | --- |
| C++ namespace / folder `Undaunted/` | Keep | After bake MVP; optional typedef/`namespace Dungeonform = Undaunted` bridge |
| `Mundusform.dll` / `Mundusform.esp` | Keep | Only if a clean break + migration guide is funded |
| Papyrus `Mundusform_*` | Keep | Same |
| `UndauntedRift.pas` export filename | Keep | May add alias `DungeonformBake.pas` later without removing old name |
| Dungeonform repo / FOMOD / docs | **Dungeonform** | Already |
| Offline Python (`dungeonform_gen`) | **Dungeonform** | Already |
| Player packaging mods | Prefer **Dungeonform-*** ESP names for *baked* content | From first shippable bake packs |

`BlockLibary` / `enterance` spellings stay until a dedicated compat migration (BACKLOG BL-33) — not part of this ADR’s rename.

## Consequences

### Positive

- Authors can use Nexus Mundusform knowledge and vendored `datafiles` unchanged.  
- Avoids dual-DLL confusion during Phase 1–2.  
- Dungeonform branding still clear for product and baked packs.

### Negative / follow-ups

- Newcomers see three names (Dungeonform / Mundusform / Undaunted) — document in install + inventory guides (done via ADR 0004/0005 + capability inventory).  
- Future rename needs a migration ADR and one release note.  
- Do not invent a second Papyrus API named `Dungeonform` until it wraps or replaces Mundusform natives deliberately ([papyrus.md](../api/papyrus.md)).

## References

- [ADR 0001](0001-fork-mundusform.md)  
- [mundusform-capability-inventory.md](../architecture/mundusform-capability-inventory.md)  
- GP-1.5 in [GOALPOSTS.md](../management/GOALPOSTS.md)  
