# Goalposts

Explicit pass/fail targets for Dungeonform. **This is the source of truth for progress.**

- ID format: `GP-<phase>.<n>` (e.g. `GP-2.3`).
- Status: `open` · `in_progress` · `done` · `blocked` · `deferred`.
- Close a goalpost only when **Acceptance** is met and **Evidence** is filled.
- Phases align with [PLAN.md](PLAN.md) and [../roadmap.md](../roadmap.md).

---

## Phase 0 — Scaffold

### GP-0.1 — Repository orientation

| | |
| --- | --- |
| **Status** | done |
| **Acceptance** | Root README, AGENTS, LICENSE, CONTRIBUTING, VERSION exist and describe scaffold-only status. |
| **Evidence** | Commits `cf9ae0b`, `2a20c77` |

### GP-0.2 — Docs & ADRs

| | |
| --- | --- |
| **Status** | done |
| **Acceptance** | Vision, architecture, guides, API stubs, ADR 0001/0002, docs roadmap present. |
| **Evidence** | Commit `ff775ee` · [`docs/`](../) |

### GP-0.3 — Research baseline

| | |
| --- | --- |
| **Status** | done |
| **Acceptance** | Prior-art Mundusform notes, layout/navmesh briefs, constraints, open questions, EXP templates exist. |
| **Evidence** | Commit `24e426c` · [`research/`](../../research/) |

### GP-0.4 — Schemas & examples

| | |
| --- | --- |
| **Status** | done |
| **Acceptance** | `tile.schema.json` + `dungeon-request.schema.json` + sample corridor/chamber/request committed. |
| **Evidence** | Commit `e00983b` · [`schemas/`](../../schemas/) · [`examples/`](../../examples/) |

### GP-0.5 — Management system

| | |
| --- | --- |
| **Status** | done |
| **Acceptance** | `docs/management/` has STATUS, PLAN, GOALPOSTS, TODO, BACKLOG, MILESTONES, RISKS, DoD, checklists, cadence. |
| **Evidence** | [`docs/management/`](./) · management suite landed 2026-08-27 |

### GP-0.6 — Offline generator + pytest green

| | |
| --- | --- |
| **Status** | done |
| **Acceptance** | `tools/dungeonform_gen` produces seeded layouts; `pytest` schema/generator/manifest tests pass without Skyrim; example pack includes entrance/exit/cap. |
| **Evidence** | [`tools/dungeonform_gen/`](../../tools/dungeonform_gen/) · [`tests/`](../../tests/) · ADR 0003 |

**Phase 0 exit:** All GP-0.* `done` — **met**.

---

## Phase 1 — Ingest Mundusform

### GP-1.1 — Vendor upstream source

| | |
| --- | --- |
| **Status** | done |
| **Owner** | — |
| **Acceptance** | Mundusform sources available under `vendor/mundusform` (submodule or subtree) per [`vendor/README.md`](../../vendor/README.md); MIT © Bryn Stringer preserved; THIRD_PARTY updated if needed. |
| **Evidence** | Submodule [`vendor/Mundusform`](../../vendor/Mundusform) @ `4f7b2fbd555ad16b93c3e751b1b811cecce5e8d7`; [`THIRD_PARTY.md`](../../THIRD_PARTY.md); ADR 0004/0005 |

### GP-1.2 — Reproducible build

| | |
| --- | --- |
| **Status** | done |
| **Depends on** | GP-1.1 |
| **Acceptance** | [`docs/guides/getting-started.md`](../guides/getting-started.md) lists exact VS version, SKSE version, solution to open, and build configs that produce a DLL on a clean machine (or documents known gaps honestly). |
| **Evidence** | [`mundusform-build.md`](../guides/mundusform-build.md): VS2019/`v142`, `Mundusform.sln` Release\|x64, prebuilt 1.5.97 DLL; MSBuild 18 without C++ recorded as gap |

### GP-1.3 — Capability inventory

| | |
| --- | --- |
| **Status** | done |
| **Depends on** | GP-1.1 |
| **Acceptance** | Written inventory of Papyrus natives, JSON block load paths, rift/build entrypoints, navmesh tool, snapshot tool, SSEEdit export path — with file paths into vendored tree. |
| **Evidence** | [`mundusform-capability-inventory.md`](../architecture/mundusform-capability-inventory.md) |

### GP-1.4 — Golden offline pipeline

| | |
| --- | --- |
| **Status** | blocked |
| **Depends on** | GP-1.2 |
| **Acceptance** | Documented steps: generate rift-style layout → capture/export `.pas` (or equivalent) → apply in SSEEdit → load in SE. At least one successful run recorded (notes + screenshots optional). |
| **Evidence** | Docs + offline batch done. **Blocked:** no SE available for Path A capture (2026-12-12). Unblock by logging one bake under `research/experiments/`. |
| **Blocker** | Local Skyrim SE / SKSE session required |

### GP-1.5 — Dungeonform rename / packaging decision

| | |
| --- | --- |
| **Status** | done |
| **Depends on** | GP-1.3 |
| **Acceptance** | ADR (0004+) deciding: keep `Undaunted` project name temporarily vs rename plugin/namespace now; recorded in `docs/decisions/`. |
| **Evidence** | [ADR 0006](../decisions/0006-keep-mundusform-undaunted-names.md) — keep Mundusform/Undaunted through bake MVP |

### GP-1.6 — CK Data install / uninstall

| | |
| --- | --- |
| **Status** | done |
| **Acceptance** | `packaging/manifest.json` + `ck-install.ps1` / `ck-uninstall.ps1` with stamp-based uninstall; dry-run and roundtrip covered by pytest; CK dependency stack documented. |
| **Evidence** | [`packaging/`](../../packaging/) · [`tools/ck-install.ps1`](../../tools/ck-install.ps1) · [`docs/guides/creation-kit-integration.md`](../guides/creation-kit-integration.md) · ADR 0003 |

**Phase 1 exit:** GP-1.1–1.4 `done`; GP-1.5 may be `deferred` with written rationale. GP-1.6 is independent packaging readiness.

---

## Phase 2 — Generator core

### GP-2.1 — Seeded PRNG API

| | |
| --- | --- |
| **Status** | open |
| **Acceptance** | Seed settable from Papyrus and/or offline tool; same seed + same library version ⇒ bit-identical placement list (or documented hash equality). Closes critical path for OQ-2. |
| **Evidence** | |

### GP-2.2 — Layout graph sampler

| | |
| --- | --- |
| **Status** | open |
| **Depends on** | GP-2.1 |
| **Acceptance** | Generates room/corridor graphs with configurable size; enforces entrance↔exit reachability; supports at least one non-linear topology (branch or loop per profile). Aligns with ADR 0002. |
| **Evidence** | |

### GP-2.3 — Tile binding + backtracking

| | |
| --- | --- |
| **Status** | open |
| **Depends on** | GP-2.2, GP-1.3 |
| **Acceptance** | Concrete tiles bound to graph nodes using socket rules; overlaps rejected; failure returns actionable diagnostics (not silent empty dungeon). |
| **Evidence** | |

### GP-2.4 — `BuildDungeon` surface

| | |
| --- | --- |
| **Status** | open |
| **Depends on** | GP-2.3 |
| **Acceptance** | Public API (Papyrus and/or CLI) builds a dungeon from seed + profile; `BuildRift` retained as compat path. Docs updated in [`api/papyrus.md`](../api/papyrus.md). |
| **Evidence** | |

### GP-2.5 — Determinism tests

| | |
| --- | --- |
| **Status** | open |
| **Depends on** | GP-2.4 |
| **Acceptance** | Automated test or scripted check: fixed seed × sample pack → golden placement hash; second seed differs; both pass reachability. |
| **Evidence** | |

### GP-2.6 — Schema v1 lock

| | |
| --- | --- |
| **Status** | open |
| **Acceptance** | Tile + request schemas versioned; examples validate; migrator plan for Mundusform array JSON documented or implemented. |
| **Evidence** | |

**Phase 2 exit:** GP-2.1–2.5 `done`; sample library produces two clearly different valid layouts.

---

## Phase 3 — Navmesh hardening

### GP-3.1 — Tile nav validation

| | |
| --- | --- |
| **Status** | open |
| **Acceptance** | Tool or build step warns on missing nav, mismatched doorway sizes, empty exit lists. |
| **Evidence** | |

### GP-3.2 — Seam gap detection

| | |
| --- | --- |
| **Status** | open |
| **Depends on** | GP-3.1 |
| **Acceptance** | Generator logs/fails on doorway nav discontinuities beyond configured tolerance. |
| **Evidence** | |

### GP-3.3 — Connectivity fuzz

| | |
| --- | --- |
| **Status** | open |
| **Depends on** | GP-2.5, GP-3.2 |
| **Acceptance** | N random seeds (documented N ≥ 50 for CI or N ≥ 10 for manual milestone) produce layouts with entrance→exit nav-proxy connectivity; failures triaged. |
| **Evidence** | |

### GP-3.4 — Honest CK refine docs

| | |
| --- | --- |
| **Status** | open |
| **Acceptance** | Author docs state exactly what still requires CK optimize/touch-save vs what Dungeonform guarantees. |
| **Evidence** | |

**Phase 3 exit:** GP-3.1–3.4 `done`; playtest soft-lock rate within agreed budget (record in evidence).

---

## Phase 4 — Runtime & SkyMP readiness

### GP-4.1 — Stable Papyrus API

| | |
| --- | --- |
| **Status** | open |
| **Acceptance** | Versioned natives for seed, profile, build, clear, query layout hash; breaking changes require ADR. |
| **Evidence** | |

### GP-4.2 — Serializable layout / hash

| | |
| --- | --- |
| **Status** | open |
| **Depends on** | GP-4.1 |
| **Acceptance** | Layout hash (and optionally placement blob) available to hosts; offline regen matches in-game for same inputs. |
| **Evidence** | |

### GP-4.3 — Staging cell lifecycle

| | |
| --- | --- |
| **Status** | open |
| **Acceptance** | Clear previous build + rebuild documented and tested; no ref leaks in repeated runs (measured). |
| **Evidence** | |

### GP-4.4 — SkyMP spike decision

| | |
| --- | --- |
| **Status** | open |
| **Acceptance** | Written spike outcome in `research/constraints/skymp.md` or ADR: sync model (seed-only vs full blob), go/no-go for MP v1. Closes OQ-13 enough to plan. |
| **Evidence** | |

### GP-4.5 — Performance budget

| | |
| --- | --- |
| **Status** | open |
| **Acceptance** | Documented time/memory budget for mid-size dungeon (define tile count) at runtime; measured once on reference hardware. |
| **Evidence** | |

**Phase 4 exit:** GP-4.1–4.3 `done`; GP-4.4 decided; sample host quest builds from seed in-game.

---

## Phase 5 — Author tooling

### GP-5.1 — Schema validation CLI

| | |
| --- | --- |
| **Status** | open |
| **Acceptance** | `tools/` script validates `examples/` and user packs against schemas; documented in `tools/validate-examples.md`. |
| **Evidence** | |

### GP-5.2 — Pack linter

| | |
| --- | --- |
| **Status** | open |
| **Acceptance** | Lint catches: exits without mates, mixed nav sizes, empty nav, unknown required tags in profiles. |
| **Evidence** | |

### GP-5.3 — Example profiles

| | |
| --- | --- |
| **Status** | open |
| **Acceptance** | At least two shipped profiles (e.g. `small`, `medium`) with documented expected tile counts and themes. |
| **Evidence** | |

### GP-5.4 — Author onboarding path

| | |
| --- | --- |
| **Status** | open |
| **Acceptance** | New author can add one hall + one room pair and see them used under a profile using only docs (no C++ reading). Verified by checklist walkthrough. |
| **Evidence** | |

**Phase 5 exit:** GP-5.1–5.4 `done`.

---

## Stretch goalposts (not on critical path)

| ID | Goal | Status |
| --- | --- | --- |
| GP-S.1 | Multi-level (Z) sockets in generator | deferred |
| GP-S.2 | Multi-cell streaming interiors | deferred |
| GP-S.3 | Headless offline generator (no SE launch) | deferred |
| GP-S.4 | Selective WFC local solver after graph MVP | deferred |
| GP-S.5 | In-game preview HUD (seed, open exits) | deferred |

---

## Tracking tips

- When starting work: set status `in_progress` and add yourself as Owner.
- When blocked: set `blocked` and link [RISKS.md](RISKS.md) or an OQ id.
- Never delete goalposts — mark `deferred` with reason.
