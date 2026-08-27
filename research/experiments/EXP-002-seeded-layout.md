# EXP-002 — Seeded layout reproducibility

**Status:** planned  
**Date:** 2026-08-27 (scaffold)  
**Owner:** TBD  
**Related:** `prior-art/mundusform.md` (`srand(time(NULL))`), `algorithms/layout-generation.md`, open-questions OQ-2, SkyMP H2

---

## Hypothesis

Given a fixed **seed**, fixed **block library**, and fixed **generation parameters** (room count, hall length, breakers), the placer can emit a **bit-identical IR** across runs: block IDs + transforms + nav quad list (+ optionally form instance list).

Mundusform today seeds from time and shuffles a deck with `rand()` — reproducibility is not guaranteed without changes. `[FACT]`

---

## Setup

- Control library: freeze a directory of JSON blocks (hash the folder).
- Parameters: record exact `RiftGeneration*` (or Dungeonform equivalents).
- RNG: document PRNG type (e.g. `std::mt19937`) and seed width (u32/u64).
- Platform matrix (minimum):
  - Same OS, same binary, two consecutive runs
  - Optional: different OS — expect failure if `rand()` is CRT-dependent

---

## Method

1. **Baseline Mundusform:** force `srand(SEED)` (e.g. 1337); run `BuildRift` twice; export capture scripts or dump formlist + rotations; compare.
2. If baseline differs: isolate sources — `time`, shuffle, deck position, hash iteration order of filesystem JSON load, PlaceAtMe side effects.
3. **Target behavior:** implement / wrap placer with:
   - Explicit seed input
   - Deterministic library order (sort by filename)
   - No wall-clock in RNG path
4. Re-run 20 seeds × 2 repetitions; require IR equality on repetition.
5. Cross-check gameplay: same seed → same walkable topology (nav BFS), not only float dumps.

### IR fields to hash

```
seed, params,
for each placed block:
  blockId, yaw, translation, chosenExitIndex
navQuad[] {x,y,z,size}
formRef[] {plugin, formId, pos, rot, scale}  # optional if float noise
```

Use quantized floats (e.g. 0.01 unit) if needed for hash stability. `[SPECULATION]`

---

## Metrics

| Metric | Pass criterion |
|--------|----------------|
| Repeat hash match | 100% of pairs for fixed seed |
| Seed diversity | Distinct seeds → distinct hashes (warn if collapse) |
| Gen success | Document failure seeds; determinism still required on failure path if retrying — **retries must use derived seeds** |

---

## Results

_Pending._

| Case | Seed | Run A hash | Run B hash | Match? |
|------|------|------------|------------|--------|
| Mundusform baseline | 1337 | | | |
| Deterministic placer | 1337 | | | |
| … | | | | |

---

## Artifacts

- Hash dumps / IR JSON (path TBD)
- Patch notes if Mundusform fork changes RNG
- List of non-deterministic call sites found

---

## Decision / next

_Pending._ Expected decision: **seed is a public API** of Dungeonform gen; CI golden-file tests for a few seeds.

SkyMP implication: only claim multiplayer-safe runtime gen after this passes on all peer platforms (or use bake-only). See `constraints/skymp.md`.

---

## Notes

- Filesystem directory iteration order is a common hidden RNG. Sort always.
- Parallelism later must not reorder draws; prefer single-threaded gen for v1.
- `[UNKNOWN]` Whether Papyrus/PlaceAtMe introduces non-determinism even if IR is fixed (bake path may still be fine).
