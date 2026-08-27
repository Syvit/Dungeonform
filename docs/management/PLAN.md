# Master plan

Narrative plan for building Dungeonform. **Progress is measured by [GOALPOSTS.md](GOALPOSTS.md), not by this prose alone.**

## North star

Ship a Mundusform-based system where **seed + tile pack + profile** produces a **reproducible, navigable, tile-based Skyrim dungeon** — exportable to ESP/SSEEdit and callable at runtime for host mods / SkyMP.

See [vision.md](../vision.md).

## Strategy in one page

```text
Phase 0  Scaffold vocabulary & contracts          ✅
Phase 1  Get Mundusform building in this repo     ← next
Phase 2  Replace linear rift walk with seedable graph generator
Phase 3  Make navmesh stitching trustworthy
Phase 4  Harden runtime API + MP determinism
Phase 5  Make authors fast and safe
```

**Principle:** Prefer a thin vertical slice (seed → place tiles → nav check → export/spawn) over horizontal feature sprawl (loot, AI, quests belong to host mods).

## Phase plans

### Phase 0 — Scaffold (complete)

**Intent:** Shared language before code.

**Delivered:** docs, research, design, schemas, examples, management system.

**Exit:** GP-0.* — met.

---

### Phase 1 — Ingest Mundusform

**Intent:** Stop theorizing on an empty tree; stand on working upstream code.

**Workstreams:**

1. **Vendor** — submodule/subtree into `vendor/mundusform` (GP-1.1).
2. **Build** — write a boring, accurate getting-started build (GP-1.2).
3. **Map** — inventory APIs and data paths (GP-1.3).
4. **Prove** — one golden offline pipeline run (GP-1.4).
5. **Decide** — naming/packaging ADR (GP-1.5).

**Dependency notes:** Do not start large generator refactors until GP-1.2 and GP-1.3 are done (you need a build and a map).

**Parallel OK:** Schema polish (GP-2.6 early draft), research spikes on OQ-1/OQ-3 without code.

**Exit:** GP-1.1–1.4 done.

---

### Phase 2 — Generator core

**Intent:** Deliver “fully procedural” beyond Mundusform’s fixed rift walk (ADR 0002).

**Workstreams:**

1. PRNG + seed API (GP-2.1) — unblocks determinism story.
2. Graph sampler with reachability (GP-2.2).
3. Tile bind + backtrack + diagnostics (GP-2.3).
4. `BuildDungeon` public surface; keep `BuildRift` (GP-2.4).
5. Golden determinism tests (GP-2.5).
6. Lock schema v1 / migration story (GP-2.6).

**Suggested vertical slice order:**

1. Seed + log “would place” list offline (even if still linear).
2. Graph-only (no meshes) dump to JSON for inspection.
3. Bind real tiles with bbox reject.
4. Wire Papyrus/`BuildDungeon`.
5. Freeze tests.

**Exit:** Two seeds → two valid different layouts; reachability holds.

---

### Phase 3 — Navmesh hardening

**Intent:** Procedural is useless if NPCs/players soft-lock.

**Workstreams:** validate tile nav (GP-3.1) → seam gaps (GP-3.2) → fuzz seeds (GP-3.3) → document residual CK steps (GP-3.4).

**Exit:** Automated checks catch broken nav; playtest budget met.

---

### Phase 4 — Runtime & SkyMP readiness

**Intent:** Hosts can trust rebuilds; MP can agree on layouts.

**Workstreams:** stable Papyrus (GP-4.1) → hash/blob (GP-4.2) → cell lifecycle (GP-4.3) → SkyMP spike decision (GP-4.4) → perf budget (GP-4.5).

**Exit:** Sample host quest builds from seed; hash matches offline regen.

---

### Phase 5 — Author tooling

**Intent:** Library growth without C++ spelunking.

**Workstreams:** validate CLI (GP-5.1) → pack linter (GP-5.2) → profiles (GP-5.3) → onboarding proof (GP-5.4).

**Exit:** Author adds hall+room via docs only.

---

## Cross-cutting work (any phase)

| Track | Where it lives | Rule |
| --- | --- | --- |
| Open questions | [`research/open-questions.md`](../../research/open-questions.md) | P0 must be answered or explicitly deferred before Phase 2 exit |
| Experiments | [`research/experiments/`](../../research/experiments/) | EXP-001 (sockets), EXP-002 (seed) before locking GP-2.3/2.5 |
| ADRs | [`docs/decisions/`](../decisions/) | Architecture changes get an ADR |
| Changelog | [`CHANGELOG.md`](../../CHANGELOG.md) | User-visible / structural changes under Unreleased |

## Out of scope until called in

- Full encounter/loot/quest frameworks (hosts own these; Dungeonform may expose hooks only — see design/difficulty doc).
- New art/tileset pipelines replacing CK.
- Guaranteeing CK-perfect nav with zero manual refine (document residual work instead).

## Decision gates

Before entering a phase, confirm:

| Into phase | Gate |
| --- | --- |
| 1 | Phase 0 exit (done) |
| 2 | GP-1.2 + GP-1.3; OQ-3 provisional answer |
| 3 | GP-2.4 + GP-2.5 |
| 4 | GP-3.3 or accepted risk waiver in RISKS |
| 5 | GP-2.6 schema lock (can overlap late Phase 2) |

## Success metrics (product)

| Metric | Target (v1) |
| --- | --- |
| Seed reproducibility | 100% hash match for frozen pack+profile |
| Layout variety | Qualitative: two seeds distinguishable topology |
| Soft-locks | 0 on agreed playtest seed set after Phase 3 |
| Author time to first custom tile pair | ≤ 1 focused day using docs only (Phase 5) |
