# TODO

**Active and near-next work only.** Cap: keep unchecked items ≤ ~15. Move overflow to [BACKLOG.md](BACKLOG.md).

**Last groomed:** 2026-12-12  
**Focus goalposts:** GP-1.4 · GP-1.5 · batch ESP bake

Legend: `[P0]` critical path · `[P1]` important · `[P2]` nice · link goalposts as `GP-x.y`

---

## Now (do next)

- [ ] `[P0]` **GP-1.4** Record one successful in-game Path A bake under `research/experiments/`
- [ ] `[P0]` Deploy `vendor/Mundusform/datafiles` via MO2; verify SKSE load on your SE build
- [ ] `[P1]` Install/verify **CKPE**; `.\tools\check-deps.ps1` REQ OK
- [ ] `[P1]` **GP-1.5** ADR: keep `Undaunted` namespace vs rename to Dungeonform
- [ ] `[P1]` Design SSEEdit batch apply for N seeds → N cells (100s of dungeons)

---

## Next (queued)

- [ ] `[P1]` Kick **EXP-001** / **EXP-002** socket + seed parity notes
- [ ] `[P2]` Diff `hefftv/Mundusform` vs `kaosnyrb/Mundusform` (OQ-17)
- [ ] `[P1]` Limited runtime enemy/loot variance design for packaging mods (engine-safe)
- [ ] `[P2]` VS 2019 C++ (v142) on build machine to rebuild DLL for AE if needed

---

## Waiting / blocked

- [ ] `[P0]` GP-1.4 full close blocked on local SE + SSEEdit + CKPE run (docs + offline batch already landed)

---

## Done recently (trim monthly)

- [x] **GP-1.2** [`mundusform-build.md`](../guides/mundusform-build.md)
- [x] **GP-1.3** [`mundusform-capability-inventory.md`](../architecture/mundusform-capability-inventory.md)
- [x] Offline batch helper `tools/batch_generate_layouts.py` + golden bake docs
- [x] **GP-1.1** Mundusform submodule `vendor/Mundusform` @ `4f7b2fb`
- [x] ADR 0004 + ADR 0005 (Blocks/ + CK authoring / baked variety)
- [x] Phase 0 scaffold + management system
- [x] **GP-0.6** Offline generator + pytest green
- [x] **GP-1.6** CK install/uninstall + dependency stack
- [x] ADR 0003; OQ-3 provisional bake-first

---

## Grooming checklist

When grooming this file:

1. Move finished items to **Done recently** (or delete if already in CHANGELOG).
2. Pull next items from [BACKLOG.md](BACKLOG.md) only if under the cap.
3. Update [STATUS.md](STATUS.md) active goalpost focus.
4. Tick matching boxes in [GOALPOSTS.md](GOALPOSTS.md) when acceptance is truly met.
