# TODO

**Active and near-next work only.** Cap: keep unchecked items ≤ ~15. Move overflow to [BACKLOG.md](BACKLOG.md).

**Last groomed:** 2026-12-12  
**Focus goalposts:** GP-1.2 · GP-1.3 · GP-1.4

Legend: `[P0]` critical path · `[P1]` important · `[P2]` nice · link goalposts as `GP-x.y`

---

## Now (do next)

- [ ] `[P0]` **GP-1.2** Draft/verify Mundusform SKSE build recipe against `vendor/Mundusform` in [`docs/guides/getting-started.md`](../guides/getting-started.md)
- [ ] `[P0]` **GP-1.3** Capability inventory (natives, JSON paths, tools) with paths into `vendor/Mundusform`
- [ ] `[P0]` **GP-1.4** Golden bake pipeline doc + one successful generate → `.pas` → SSEEdit → CKPE polish
- [ ] `[P1]` Batch authoring helper design (N seeds → N baked cells) per [ADR 0005](../decisions/0005-ck-authoring-helper-baked-variety.md)
- [ ] `[P1]` Install/verify **CKPE** (Nexus 71371) on toolbench; confirm `check-deps.ps1` shows REQ OK

---

## Next (queued)

- [ ] `[P1]` **GP-1.5** ADR: keep `Undaunted` namespace vs rename to Dungeonform
- [ ] `[P1]` Kick **EXP-001** / **EXP-002** socket + seed parity notes
- [ ] `[P2]` Diff `hefftv/Mundusform` vs `kaosnyrb/Mundusform` (OQ-17)
- [ ] `[P1]` Limited runtime enemy/loot variance design for packaging mods (engine-safe)

---

## Waiting / blocked

_None._

---

## Done recently (trim monthly)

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
