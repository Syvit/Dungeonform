# Cadence

How often to touch management docs so goalposts stay real.

## Lightweight (every working session)

| Action | Doc |
| --- | --- |
| Check off finished tasks | [TODO.md](TODO.md) |
| Refresh “landed / next” | [STATUS.md](STATUS.md) |
| Close goalposts with evidence when acceptance met | [GOALPOSTS.md](GOALPOSTS.md) |
| Promote scratch that mattered | `notes/` → research/docs/ADR |

Use the **Session end checklist** in [CHECKLISTS.md](CHECKLISTS.md).

## Weekly (or after each milestone-sized chunk)

| Action | Doc |
| --- | --- |
| Re-groom TODO (cap ~15); promote from backlog | TODO · BACKLOG |
| Review top risks; adjust mitigations | [RISKS.md](RISKS.md) |
| Skim P0 open questions | [`research/open-questions.md`](../../research/open-questions.md) |
| Confirm still chasing the right milestone | [MILESTONES.md](MILESTONES.md) |

## Phase boundary

| Action | Doc |
| --- | --- |
| Run phase exit checklist | [CHECKLISTS.md](CHECKLISTS.md) |
| Verify decision gate for next phase | [PLAN.md](PLAN.md) |
| Point public roadmap at new focus | [`ROADMAP.md`](../../ROADMAP.md) · [`docs/roadmap.md`](../roadmap.md) |

## Release / tag

| Action | Doc |
| --- | --- |
| Release checklist | [CHECKLISTS.md](CHECKLISTS.md) |
| CHANGELOG + VERSION | root |
| Milestone status → done | [MILESTONES.md](MILESTONES.md) |

## Agent expectations

AI agents working in this repo should:

1. Read [STATUS.md](STATUS.md) and active items in [TODO.md](TODO.md) before large work.
2. Prefer tasks that close an open **goalpost**.
3. Update STATUS/TODO/GOALPOSTS when finishing a goalpost-sized chunk (see [AGENTS.md](../../AGENTS.md)).
4. Not invent new phases without an ADR + PLAN update.

## Anti-patterns

- Updating ROADMAP checkboxes without goalpost evidence
- Infinite backlog growth with empty TODO
- Marking phases complete because “docs feel done”
- Dating the plan with fake deadlines that aren’t managed
