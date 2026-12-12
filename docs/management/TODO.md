# TODO

**Active and near-next work only.** Cap: keep unchecked items ≤ ~15. Move overflow to [BACKLOG.md](BACKLOG.md).

**Last groomed:** 2026-12-12  
**Focus goalposts:** GP-1.4 (blocked on SE) · converter polish · xEdit e2e when Capture exists

Legend: `[P0]` critical path · `[P1]` important · `[P2]` nice · link goalposts as `GP-x.y`

---

## Now (do next)

- [ ] `[P0]` **GP-1.4** When SE available: Capture → patch `.pas` → SSEEdit → CKPE; log under `research/experiments/`
- [ ] `[P1]` Feed converted tiles into `batch_generate_layouts` / graph experiments (may need socket tag alignment)
- [ ] `[P1]` EXP-001 R2: heightDelta offline analysis
- [ ] `[P2]` Sample bake-index.json fixture (no real `.pas`) for docs

---

## Next (queued)

- [ ] `[P1]` Limited runtime variance Papyrus sketch (after first bake pack)
- [ ] `[P2]` VS 2019 C++ (v142) for AE DLL rebuild
- [ ] `[P2]` Diff `hefftv/Mundusform` vs `kaosnyrb/Mundusform` (OQ-17)

---

## Waiting / blocked

- [ ] `[P0]` GP-1.4 + xEdit e2e — **no SE** for Capture Area

---

## Done recently (trim monthly)

- [x] BL-44 started: `patch_pas_use_selected_cell.py` + `DungeonformApplyBake.pas`
- [x] BL-01 started: `mundusform_convert.py` (53 blocks → object schema)
- [x] EXP-001 R1 quadsize 100%
- [x] GP-1.5 ADR 0006; batch bake + runtime variance design
- [x] GP-1.1–1.3; offline batch layouts

---

## Grooming checklist

1. Move finished items to **Done recently**.  
2. Pull from [BACKLOG.md](BACKLOG.md) under the cap.  
3. Update [STATUS.md](STATUS.md) + [GOALPOSTS.md](GOALPOSTS.md).  
