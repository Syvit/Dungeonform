# TODO

**Active and near-next work only.** Cap: keep unchecked items ≤ ~15. Move overflow to [BACKLOG.md](BACKLOG.md).

**Last groomed:** 2026-08-27  
**Focus goalposts:** GP-1.1 · GP-1.2 · GP-1.3

Legend: `[P0]` critical path · `[P1]` important · `[P2]` nice · link goalposts as `GP-x.y`

---

## Now (do next)

- [ ] `[P0]` **GP-1.1** Add Mundusform via submodule or subtree under `vendor/mundusform` — follow [`vendor/README.md`](../../vendor/README.md)
- [ ] `[P0]` Update [`THIRD_PARTY.md`](../../THIRD_PARTY.md) with exact vendored ref/commit once added
- [ ] `[P0]` **GP-1.2** Draft/verify build recipe in [`docs/guides/getting-started.md`](../guides/getting-started.md)
- [ ] `[P0]` **GP-1.3** Create capability inventory doc (natives, JSON paths, tools) with paths into vendored tree
- [ ] `[P1]` Install/verify **CKPE** (Nexus 71371) on toolbench; confirm `check-deps.ps1` shows REQ OK
- [ ] `[P1]` Kick **EXP-001** socket compatibility notes (align with offline `sockets.py`)

---

## Next (queued)

- [ ] `[P0]` **GP-1.4** Run and document one golden Mundusform offline pipeline (generate → `.pas` → SSEEdit → SE/CK)
- [ ] `[P1]` **GP-1.5** Write ADR for keep `Undaunted` name vs rename to Dungeonform now
- [ ] `[P1]` Kick **EXP-002** seeded layout — compare offline hashes to future SKSE
- [ ] `[P2]` Diff `hefftv/Mundusform` vs `kaosnyrb/Mundusform` (OQ-17)

---

## Waiting / blocked

_None._

---

## Done recently (trim monthly)

- [x] Phase 0 scaffold + management system
- [x] **GP-0.6** Offline generator + pytest green
- [x] **GP-1.6** CK install/uninstall + dependency stack
- [x] ADR 0003; OQ-3 provisional bake-first
- [x] Granular initial git commits on `main`

---

## Grooming checklist

When grooming this file:

1. Move finished items to **Done recently** (or delete if already in CHANGELOG).
2. Pull next items from [BACKLOG.md](BACKLOG.md) only if under the cap.
3. Update [STATUS.md](STATUS.md) active goalpost focus.
4. Tick matching boxes in [GOALPOSTS.md](GOALPOSTS.md) when acceptance is truly met.
