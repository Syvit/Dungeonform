# EXP-001 — Tile socket compatibility rules

**Status:** planned  
**Date:** 2026-08-27 (scaffold)  
**Owner:** TBD  
**Related:** `algorithms/layout-generation.md`, `prior-art/mundusform.md`, open-questions OQ-1

---

## Hypothesis

A small, explicit **compatibility predicate** on sockets (beyond Mundusform’s string equality on entrance/exit type) will reduce illegal joins and make backtracking search tractable, without requiring a full WFC implementation.

Draft predicate fields:

| Field | Purpose |
|-------|---------|
| `type` / `connectorId` | Mutual match (Mundusform `exittype`) |
| `bearing` | Relative yaw; expect 0/90/180/270 for kits |
| `size` / `quadsize` | Nav + aperture agreement |
| `heightDelta` | Allowed Z change across join |
| `tags` | Optional allow/deny (`dwemer`, `narrow`, `ramp`) |
| `mirror` | Whether left/right flip is allowed `[SPECULATION]` |

---

## Setup

- **Tileset:** Start with Mundusform `DweFacadeHallSm*` + endcaps/rooms (subset ≤ 15 blocks).
- **Implementation options (pick one and record):**
  - A. Offline script reading Mundusform JSON, simulating joins only (no SE).
  - B. Instrument Mundusform / fork to log accept/reject reasons.
- **Environment:** document tool versions + commit hashes.

---

## Method

1. Define socket schema JSON (even if converted from Mundusform arrays).
2. Enumerate all ordered pairs `(exitSocket, entranceSocket)` in the subset.
3. Classify each pair: `compatible` / `incompatible` / `ambiguous` under:
   - Rule R0: string type equality only (Mundusform).
   - Rule R1: R0 + matching `quadsize`.
   - Rule R2: R1 + `|heightDelta| ≤ threshold`.
   - Rule R3: R2 + tag allow-list.
4. Spot-check 10 borderline pairs in-engine (visual gap, nav walk).
5. Optionally run graph growth with R0 vs R2 for N seeds; compare failure rate / average retries.

---

## Metrics

| Metric | Definition |
|--------|------------|
| Pair coverage | % of pairs classified non-ambiguous |
| False accept rate | Joins allowed by rules but fail visual/nav check |
| False reject rate | Joins rejected but look fine in-engine |
| Gen success rate | % of seeds that complete without breaker abort |
| Mean retries | Attempts until success |

---

## Results

_Pending._

| Rule | False accept | False reject | Gen success | Notes |
|------|--------------|--------------|-------------|-------|
| R0 | | | | |
| R1 | | | | |
| R2 | | | | |
| R3 | | | | |

---

## Artifacts

- Compatibility matrix CSV/MD (path TBD)
- Example failing screenshots (path TBD)
- Schema draft path TBD

---

## Decision / next

_Pending._ Possible outcomes:

- Adopt R2 as library validation at load time.
- Extend Mundusform JSON with explicit socket objects.
- Feed matrix into WFC adjacency (phase 2).

---

## Notes / speculation

- `[SPECULATION]` Bearing should be normalized mod 360; float noise will need an ε or discrete snap.
- `[UNKNOWN]` Whether different connector *names* that are geometrically identical exist in the sample set (aliases).
