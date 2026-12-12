# EXP-001 — Tile socket compatibility rules

**Status:** running (offline R0+R1 done; in-engine spot-check blocked)  
**Date:** 2026-08-27 (scaffold) · **Updated:** 2026-12-12  
**Owner:** TBD  
**Related:** `algorithms/layout-generation.md`, `prior-art/mundusform.md`, open-questions OQ-1, ADR 0004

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

- **Tileset:** Vendored `vendor/Mundusform/datafiles/Mundusform/Blocks/*.json` (top-level only; 53 files @ `4f7b2fb`).
- **Implementation:** Offline script `tools/analyze_mundusform_sockets.py` (option A — no SE).
- **Environment:** Windows; Dungeonform main; Mundusform submodule `4f7b2fb`.

---

## Method

1. Parse Mundusform array JSON; collect `type`, entrance id, exit types.  
2. **R0:** each exit type string must equal some block’s entrance id.  
3. (Later) R1–R3 + in-engine spot checks when SE is available.

Offline analyzer also records type histogram and orphan entrance ids.

Dungeonform offline generator uses a **different** predicate (`sockets.sockets_compatible`: sizeClass + tag intersection) on object-schema tiles — not comparable 1:1 until a converter exists.

---

## Metrics

| Metric | Definition |
|--------|------------|
| Pair coverage | % of pairs classified non-ambiguous |
| R0 match rate | exits whose type has ≥1 entrance provider |
| False accept / reject | Needs SE spot-check |
| Gen success rate | Needs SE / Mundusform BuildRift |

---

## Results

### Offline R0 + R1 (2026-12-12)

| Metric | Value |
|--------|--------|
| Parsed blocks | 53/53 |
| By type | hall 32, end 10, room 5, Entrance 3, exit 3 |
| Total exits | 47 |
| R0 matched | **47/47 (100%)** |
| R1 quadsize match (among R0) | **47/47 (100%)** |
| R1 mismatches / missing size | 0 / 0 |
| Exit types with no provider | _none_ |

Artifacts:

- [`artifacts/exp-001-socket-summary.md`](artifacts/exp-001-socket-summary.md)
- [`artifacts/exp-001-socket-analysis.json`](artifacts/exp-001-socket-analysis.json)

**Note:** Block `type` strings are inconsistently capitalized (`Entrance` vs `hall`). Matching for generation roles should normalize case; R0 connector ids are separate strings (mesh/tileset names).

| Rule | False accept | False reject | Gen success | Notes |
|------|--------------|--------------|-------------|-------|
| R0 | TBD (SE) | TBD | TBD | Library closed under string equality |
| R1 | TBD (SE) | TBD | TBD | Offline: 100% quadsize agreement on R0 edges |
| R2 | | | | Not run |
| R3 | | | | Not run |

---

## Artifacts

- Compatibility summary + full JSON under `artifacts/`
- In-engine screenshots: pending SE

---

## Decision / next

- **R0 + R1 both pass at 100%** on the shipped Dwemer/SE sample set.  
- Next offline: R2 heightDelta (needs Z on exits systematically).  
- Next with SE: false accept/reject spot-checks; do not add heavy tag rules until R0/R1 fail in practice.  
- Converter BL-01 landed (`tools/mundusform_convert.py`) for offline object-schema experiments.

---

## Notes / speculation

- `[SPECULATION]` Bearing should be normalized mod 360; float noise will need an ε or discrete snap.
- `[FACT]` Active `Blocks/` folder alone is R0-complete; `disabled/` / `old/` are not loaded by Mundusform.
