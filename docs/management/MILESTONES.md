# Milestones

Milestones are **demoable bundles** of goalposts. Ship or show a milestone; don’t wait for an entire phase if a slice is valuable.

Version targets are intentional (semver); dates are not fixed — advance when acceptance is met.

---

## M0 — Scaffold complete

| | |
| --- | --- |
| **Version** | `0.0.0-scaffold` |
| **Status** | **done** (2026-08-27) |
| **Goalposts** | GP-0.1 … GP-0.5 |
| **Demo** | Clone repo; read vision + goalposts; validate example JSON by eye / future tool |
| **Changelog** | Initial scaffold commits |

---

## M1 — Buildable Mundusform base

| | |
| --- | --- |
| **Version** | `0.1.0-dev` (suggested when GP-1.2+1.4 land) |
| **Status** | open |
| **Goalposts** | GP-1.1, GP-1.2, GP-1.3, GP-1.4 |
| **Optional** | GP-1.5 |
| **Demo** | Fresh clone → follow getting-started → build DLL → run golden offline pipeline once |
| **Fails if** | Build instructions are speculative or pipeline never run |

---

## M2 — Seeded procedural MVP

| | |
| --- | --- |
| **Version** | `0.2.0` |
| **Status** | open |
| **Goalposts** | GP-2.1 … GP-2.5 |
| **Strongly include** | GP-2.6 (schema lock) or explicit waiver |
| **Demo** | Same pack+profile: seed A vs seed B produce different valid layouts; hash(A) stable across two runs |
| **Fails if** | Still only linear rift walk with no seed API |

---

## M3 — Nav-trustworthy builds

| | |
| --- | --- |
| **Version** | `0.3.0` |
| **Status** | open |
| **Goalposts** | GP-3.1 … GP-3.4 |
| **Demo** | Fuzz report + playtest notes; docs list residual CK steps |
| **Fails if** | Soft-locks common on random seeds with no detection |

---

## M4 — Host-ready runtime

| | |
| --- | --- |
| **Version** | `0.4.0` |
| **Status** | open |
| **Goalposts** | GP-4.1, GP-4.2, GP-4.3 |
| **Include** | GP-4.4 decision (even if no-go); GP-4.5 measurement |
| **Demo** | Sample quest: set seed → build → clear → rebuild; hash matches offline |
| **Fails if** | Hosts cannot clear/rebuild or hashes drift |

---

## M5 — Author-ready packs

| | |
| --- | --- |
| **Version** | `0.5.0` |
| **Status** | open |
| **Goalposts** | GP-5.1 … GP-5.4 |
| **Demo** | New contributor adds hall+room using docs; linter + validator pass |
| **Fails if** | Authors must read C++ to participate |

---

## M6 — v1 public preview (optional bundle)

| | |
| --- | --- |
| **Version** | `1.0.0-preview` |
| **Status** | open |
| **Requires** | M2 + M3 + M4 minimum; M5 preferred |
| **Demo** | Tagged release, CHANGELOG, known-limitations section, example pack |
| **Non-goals still OK** | Full SkyMP production, multi-level Z, headless CI generator |

---

## Milestone hygiene

- Update **Status** when the last required goalpost closes.
- Cut a CHANGELOG section when declaring a milestone “done”.
- Prefer shipping M2 before boiling the ocean on M5 polish.
- Root [`ROADMAP.md`](../../ROADMAP.md) should mirror the **current** and **next** milestone only.
