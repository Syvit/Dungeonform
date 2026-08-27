# Bibliography

Annotated links for Dungeonform research. Prefer primary sources. Dates accessed approximate to scaffold creation (2026-08).

---

## Mundusform / Undaunted

| Link | Annotation |
|------|------------|
| [hefftv/Mundusform](https://github.com/hefftv/Mundusform) | Working fork baseline for Dungeonform; README notes SkyMP fit attempt |
| [kaosnyrb/Mundusform](https://github.com/kaosnyrb/Mundusform) | Original SKSE worldbuilding tool: block JSON, rift gen, nav tools, snapshot |
| [Wiki: Generating a Dungeon](https://github.com/kaosnyrb/Mundusform/wiki/Generating-a-Dungeon) | End-to-end: pillar spawn → Capture Area → `.pas` → SSEEdit → CK navmesh save |
| [Wiki: Adding new blocks](https://github.com/kaosnyrb/Mundusform/wiki/Adding-new-blocks) | JSON schema: type, AABB, entrance, forms, nav quads, exits; Z rotation notes |
| [Nexus: Mundusform](https://www.nexusmods.com/skyrimspecialedition/mods/37348) | Release blurb; Dwemer/Snow Elf tiles; “tool not gameplay mod” |
| [Demo video](https://www.youtube.com/watch?v=y7NLm0njdG4) | Walkthrough of gen + SSEEdit import; mentions overlap WIP |
| [kaosnyrb/Undaunted](https://github.com/kaosnyrb/Undaunted) | Parent gameplay project; bounty form format related to block form lists |
| [Undaunted: Creating new bounties](https://github.com/kaosnyrb/Undaunted/wiki/Creating-new-bounties) | FormID decimal / plugin spawn conventions |

---

## Skyrim tooling

| Link | Annotation |
|------|------------|
| [SKSE](https://skse.silverlock.org/) | Script Extender required for Mundusform-style plugins |
| [SSEEdit / xEdit](https://www.nexusmods.com/skyrimspecialedition/mods/164) | Target for Mundusform Pascal export scripts |
| [xEdit GitHub](https://github.com/TES5Edit/TES5Edit) | Upstream editor/scripting evolution — watch for API drift |
| [xEdit scripting functions](https://tes5edit.github.io/docs/13-Scripting-Functions.html) | API for future JSON→ESP bake scripts |
| [CKPE Nexus 71371](https://www.nexusmods.com/skyrimspecialedition/mods/71371) | **Required** CK patch platform (navmesh/stability); successor to SSE CK Fixes |
| [CKPE GitHub + FAQ](https://github.com/Perchik71/Creation-Kit-Platform-Extended) | Install next to CreationKit.exe; MO2 AppID 1946180 |
| [SSE CK Fixes (archived)](https://www.nexusmods.com/skyrimspecialedition/mods/20061) | Historical predecessor; prefer CKPE |
| [Miscellaneous xEdit scripts](https://www.nexusmods.com/skyrimspecialedition/mods/56052) | FormID / worldspace helpers |
| [FonixData lip-sync](https://www.nexusmods.com/skyrimspecialedition/mods/40971) | Situational CK voice authoring |
| [Undaunted Nexus](https://www.nexusmods.com/skyrimspecialedition/mods/35532) | Host/consumer reference for rift-style cells |
| Creation Kit (Steam AppID 1946180) | Final navmesh/lighting authoring; post-import finalize |
| [Dungeonform companion survey](../docs/dependencies/companion-tools.md) | Curated unblock list for this project |

---

## Multiplayer

| Link | Annotation |
|------|------------|
| SkyMP (pin exact repo when chosen) | `[UNKNOWN]` — hefftv README references fit; add canonical link after scope lock |
| Related MP projects | Inventory later; do not assume protocol compatibility |

---

## Procedural generation — algorithms

| Link | Annotation |
|------|------------|
| [mxgmn/WaveFunctionCollapse](https://github.com/mxgmn/WaveFunctionCollapse) | Canonical WFC implementation + examples; starting point for constraint tiling |
| [Gumin, “Wave Function Collapse Algorithm”](https://github.com/mxgmn/WaveFunctionCollapse/blob/master/README.md) | Practical README; adjacency/overlap models |
| [Karth & Smith, “WaveFunctionCollapse is Constraint Solving…” (2021ish papers / FDG)](https://scholar.google.com/scholar?q=WaveFunctionCollapse+constraint+solving) | Academic framing of WFC as CSP — useful when justifying solver choice `[verify best PDF]` |
| BSP dungeon primers (e.g. Roguebasin “Basic BSP Dungeon generation”) | Simple room/corridor partition; weak alone for kit sockets |
| Graph grammar / mission graph literature (Dormans, etc.) | Mission→space separation; good phase-1 planner inspiration |
| Drunkard walk / cellular automata caves | Organic carve methods; poor direct fit to Skyrim kits |

---

## Design references (games)

| Link | Annotation |
|------|------------|
| Diablo-style tile dungeons | Socketed modular rooms; main path + branches — closest UX metaphor |
| Warframe tilesets / mission layers | Large authored tiles + extraction graph; scale inspiration not SE-realistic |
| ESO Undaunted / “rift” naming | Cultural parallel to Undaunted mod rifts; not a tech reference |

---

## Engine / format references

| Link | Annotation |
|------|------------|
| Community docs on NAVM / pathing records | Needed to interpret Mundusform export; pin specific uesp/nexus threads when verified `[UNKNOWN]` best doc |
| UESP / CK wiki — Interior cells, navmesh | Baseline editor behavior |
| Address Library / CommonLibSSE-NG | Likely port stack if rewriting SKSE plugin for AE |

---

## Internal cross-links

- Prior art writeup: [`prior-art/mundusform.md`](prior-art/mundusform.md)
- Algorithm choices: [`algorithms/layout-generation.md`](algorithms/layout-generation.md)
- Open questions: [`open-questions.md`](open-questions.md)

---

## How to add entries

One row: **URL + one sentence on why it matters to Dungeonform**. Mark dead links; prefer archive.org if upstream vanishes.
