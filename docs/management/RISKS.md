# Risk register

Track threats to the plan. Update when a risk triggers or is retired.

| ID | Risk | Likelihood | Impact | Phase | Mitigation | Status |
| --- | --- | --- | --- | --- | --- | --- |
| R1 | SKSE/VS build environment unreproducible | H | H | 1 | Pin versions in getting-started; record machine notes; prefer community-known SKSE pin | open |
| R2 | Navmesh seams soft-lock players/NPCs | H | H | 2–3 | Early seam checks; fuzz seeds; honest CK refine docs; don’t claim perfect nav | open |
| R3 | Scope creep into quests/loot/AI | M | H | all | Vision non-goals; reject PRs that own gameplay loops; hooks only | open |
| R4 | Socket model too weak → generator dead-ends | M | H | 2 | EXP-001 before locking GP-2.3; richer tags/sizeClass | open |
| R5 | Non-determinism breaks SkyMP / tests | M | H | 2–4 | Seeded PRNG; stable iteration; golden hashes (GP-2.5, GP-4.2) | open |
| R6 | Mundusform upstream drift / fork delta unknown | M | M | 1 | OQ-17 diff; pin vendor commit; document patches | open |
| R7 | FormID / master dependency breakage in packs | M | M | 2–5 | Validate masters; lint form IDs; fail early | open |
| R8 | Runtime PlaceAtMe too slow / unstable for large dungeons | M | H | 4 | Perf budget GP-4.5; bake-first fallback (OQ-3) | open |
| R9 | License/attribution mistakes on ingest | L | H | 1 | Keep MIT notice; THIRD_PARTY; no stripping copyright | open |
| R10 | Docs rot vs code | H | M | all | DoD requires doc updates; agents update STATUS/TODO | open |
| R11 | WFC complexity delays MVP | M | M | 2 | ADR 0002: graph-first; WFC is GP-S.4 only | open |
| R12 | Empty tile library → “procedural” demos meaningless | M | M | 2–5 | Prefer vanilla-kitbash sample pack; BL-32 | open |

## Likelihood / impact

- **H/M/L** = high / medium / low (qualitative).
- **Status:** `open` · `mitigating` · `triggered` · `retired`

## Triggered risks

_None yet._

## Retired risks

_None yet._
