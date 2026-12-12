# Backlog

Prioritized ideas **not** on the active [TODO.md](TODO.md) list. Promote deliberately.

Priority: **P0** critical path later · **P1** quality · **P2** stretch  
Size: **S** ≤1 day · **M** ~2–5 days · **L** week+ · **XL** multi-week

---

## Generator & data

| ID | Item | Pri | Size | Goalpost / notes |
| --- | --- | --- | --- | --- |
| BL-01 | Object-form JSON migrator from Mundusform array blocks | P1 | M | GP-2.6 · started: `tools/mundusform_convert.py` |
| BL-02 | Profile schema (`dwemer_small`, budgets, weights) | P1 | M | GP-5.3 |
| BL-03 | Graph dump JSON for debugging layouts (no PlaceAtMe) | P1 | S | Supports GP-2.2 |
| BL-04 | Backtracking limit + structured reject reasons API | P1 | M | GP-2.3 |
| BL-05 | Loop/cycle support toggle in profiles | P2 | M | OQ-9 |
| BL-06 | Selective WFC local binding after graph MVP | P2 | L | GP-S.4 · ADR 0002 |
| BL-07 | Multi-level Z sockets | P2 | L | GP-S.1 |
| BL-08 | Weight/tag filtering in tile picker | P1 | M | Schema tags already drafted |

## Navmesh & validation

| ID | Item | Pri | Size | Goalpost / notes |
| --- | --- | --- | --- | --- |
| BL-10 | Doorway seam gap metric + tolerance config | P0 | M | GP-3.2 |
| BL-11 | Pack linter CLI | P1 | M | GP-5.2 |
| BL-12 | Fuzz harness (N seeds, connectivity proxy) | P0 | M | GP-3.3 |
| BL-13 | Document residual CK optimize steps with screenshots | P1 | S | GP-3.4 |
| BL-14 | Micro-tile subdivision for mixed sizes | P2 | XL | Upstream stretch |

## Runtime / export / MP

| ID | Item | Pri | Size | Goalpost / notes |
| --- | --- | --- | --- | --- |
| BL-20 | Layout hash algorithm ADR | P0 | S | GP-4.2 |
| BL-21 | Staging cell clear/rebuild stress test | P1 | M | GP-4.3 |
| BL-22 | SkyMP sync spike (seed-only vs blob) | P1 | L | GP-4.4 · OQ-13 |
| BL-23 | Headless offline generator | P2 | L | GP-S.3 · OQ-14 |
| BL-24 | SSEEdit script polish / version matrix | P1 | M | OQ-12 · GP-1.4 |
| BL-25 | Sample host quest (Papyrus) demonstrating BuildDungeon | P1 | M | Phase 4 exit |

## Authoring UX

| ID | Item | Pri | Size | Goalpost / notes |
| --- | --- | --- | --- | --- |
| BL-30 | Snapshot → socket wizard checklist (docs) | P1 | S | GP-5.4 |
| BL-31 | In-game preview HUD | P2 | L | GP-S.5 |
| BL-32 | Example nordic pack beyond schema stubs | P1 | L | Needs assets/forms |
| BL-33 | Rename `BlockLibary` with compat typedef | P2 | S | Parking lot |

## Process / repo

| ID | Item | Pri | Size | Goalpost / notes |
| --- | --- | --- | --- | --- |
| BL-40 | CI: schema validate examples on PR | P1 | S | GP-5.1 |
| BL-41 | Issue labels (`goalpost`, `phase-N`, `research`) | P2 | S | |
| BL-42 | Release checklist dry-run for `0.1.0` | P2 | S | [CHECKLISTS.md](CHECKLISTS.md) |
| BL-43 | CODEOWNERS expand when collaborators join | P2 | S | |
| BL-44 | Author `tools/xedit/` bake script from Mundusform `.pas` patterns | P1 | L | companion-tools · GP-1.4 · started: patch + stub `.pas` |
| BL-45 | Document Champollion pass over Mundusform `.pex` in GP-1.3 inventory | P1 | S | companion-tools |
| BL-46 | MO2 executable presets snippet (CKPE + AppID 1946180) in getting-started | P2 | S | CKPE required |
| BL-47 | Nexus page soft-requirements + first scaffold upload dry-run | P1 | S | packaging/nexus |
| BL-48 | Optional FOMOD header.png asset for installer UI | P2 | S | packaging/fomod/images |

---

## Icebox (explicitly not soon)

- Full loot/encounter simulation inside Dungeonform
- Replacing Creation Kit mesh authoring
- AE/VR matrix certification
- Multi-cell streaming interiors (GP-S.2)

---

## Intake

New ideas: add a row with ID `BL-xx`, priority, size, and a goalpost or OQ link.  
Promote: move to [TODO.md](TODO.md) and delete or mark `→ TODO` here.
