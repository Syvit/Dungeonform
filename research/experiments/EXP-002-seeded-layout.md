# EXP-002 — Seeded layout reproducibility

**Status:** running (offline Dungeonform gen done; Mundusform SE baseline blocked)  
**Date:** 2026-08-27 (scaffold) · **Updated:** 2026-12-12  
**Owner:** TBD  
**Related:** `prior-art/mundusform.md` (`srand(time(NULL))`), ADR 0003/0005, OQ-2

---

## Hypothesis

Given a fixed **seed**, fixed **block library**, and fixed **generation parameters**, the placer can emit a **bit-identical IR** across runs.

Mundusform today seeds from time and shuffles with `rand()` — reproducibility is not guaranteed without changes. `[FACT]`

Dungeonform offline `dungeonform_gen` uses `random.Random(seed)` and sorted pack load — **should** be deterministic. `[FACT]`

---

## Setup

### Offline (done)

- Pack: `examples/tiles`
- Request: `examples/requests/sample-dungeon-request.json`
- Tool: `tools/batch_generate_layouts.py` + pytest `test_same_seed_same_hash`

### Mundusform in-SE (blocked)

- Needs SKSE + Capture; deferred until SE available.

---

## Method

1. Offline: generate seeds `{1,2,42,1337}` twice conceptually via pytest + batch script; compare hashes.  
2. (Later) Mundusform: force `srand(SEED)`; compare captures.

---

## Metrics

| Metric | Pass criterion |
|--------|----------------|
| Repeat hash match | 100% for fixed seed |
| Seed diversity | Distinct seeds → distinct hashes |
| Gen success | Document failures |

---

## Results

### Offline Dungeonform (2026-12-12)

| Seed | Hash (prefix) | Tiles | Notes |
|------|---------------|-------|-------|
| 1 | `6c26cce0…` | 16 | ok |
| 2 | `c7e14beb…` | 16 | ok |
| 42 | `6dfa134e…` | 16 | ok |
| 1337 | `4959573b…` | 17 | ok |

- Pytest `test_same_seed_same_hash` / `test_different_seeds_differ`: **pass** (suite green).  
- Artifacts: [`artifacts/exp-002-layouts/`](artifacts/exp-002-layouts/) (`index.json` + per-seed layouts).

| Case | Seed | Run A hash | Run B hash | Match? |
|------|------|------------|------------|--------|
| Offline dungeonform_gen | 42 | (pytest) | (pytest) | **yes** |
| Mundusform baseline | 1337 | | | blocked (no SE) |

---

## Decision / next

- Treat **offline seed → hash** as CI truth (ADR 0003) until SKSE parity.  
- When SE returns: Mundusform baseline with forced `srand`; expect mismatch until patched.  
- Player path is **bake-first** (ADR 0005), so SkyMP seed-sync is lower priority than batch bake.

---

## Notes

- Filesystem directory iteration: `load_pack` sorts by filename.  
- Mundusform `LoadBlocks` uses `directory_iterator` — order may be non-deterministic across OS; sort on ingest when wrapping BuildRift.
