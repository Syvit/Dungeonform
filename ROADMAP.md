# Roadmap

Dungeonform is past **scaffold** and entering **Mundusform ingest**.

**Source of truth for progress:** [`docs/management/GOALPOSTS.md`](docs/management/GOALPOSTS.md)  
**Living status:** [`docs/management/STATUS.md`](docs/management/STATUS.md)  
**Full plan:** [`docs/management/PLAN.md`](docs/management/PLAN.md)

## Current → next

| | Milestone | Version target | Key goalposts |
| --- | --- | --- | --- |
| ✅ | [M0 Scaffold](docs/management/MILESTONES.md#m0--scaffold-complete) | `0.0.0-scaffold` | GP-0.* |
| ▶ | [M1 Buildable Mundusform base](docs/management/MILESTONES.md#m1--buildable-mundusform-base) | `0.1.0-dev` | GP-1.1–1.4 |
| ○ | [M2 Seeded procedural MVP](docs/management/MILESTONES.md#m2--seeded-procedural-mvp) | `0.2.0` | GP-2.1–2.5 |

## Near-term checklist

- [x] Stabilize repo scaffold (docs, schemas, examples, contribution templates)
- [x] Management system with explicit goalposts
- [x] Offline generator + pytest (**GP-0.6**)
- [x] CK Data install/uninstall + deps docs (**GP-1.6**)
- [x] Nexus/FOMOD release builder (`build-nexus-release.ps1`)
- [ ] Vendor Mundusform under `vendor/` (**GP-1.1**)
- [ ] Reproducible SKSE/VS build recipe (**GP-1.2**)
- [ ] Capability inventory (**GP-1.3**)
- [ ] Golden Mundusform offline pipeline once (**GP-1.4**)

## Later milestones

- **M3** Nav-trustworthy builds (`0.3.0`) — GP-3.*
- **M4** Host-ready runtime (`0.4.0`) — GP-4.*
- **M5** Author-ready packs (`0.5.0`) — GP-5.*
- **M6** `1.0.0-preview` optional bundle

Detail: [`docs/roadmap.md`](docs/roadmap.md) · active work: [`docs/management/TODO.md`](docs/management/TODO.md)
