# Project management

How Dungeonform tracks **what to build**, **in what order**, and **when a goal is done**.

Use these docs instead of scattering plans across chat or scratch notes. Ephemeral ideas go in [`notes/`](../../notes/); lasting decisions go in [`docs/decisions/`](../decisions/).

## Start here

| Doc | When to use it |
| --- | --- |
| [STATUS.md](STATUS.md) | “Where are we right now?” |
| [GOALPOSTS.md](GOALPOSTS.md) | Explicit pass/fail targets (source of truth for progress) |
| [PLAN.md](PLAN.md) | Sequencing, dependencies, and phase narrative |
| [TODO.md](TODO.md) | Work that is **active or next** (checkboxes you can close this week) |
| [BACKLOG.md](BACKLOG.md) | Prioritized ideas not yet pulled into TODO |
| [MILESTONES.md](MILESTONES.md) | Release / demo bundles of goalposts |
| [RISKS.md](RISKS.md) | Threats to the plan and mitigations |
| [DEFINITION-OF-DONE.md](DEFINITION-OF-DONE.md) | Quality bar per work type |
| [CHECKLISTS.md](CHECKLISTS.md) | Phase exit, PR, and release checklists |
| [CADENCE.md](CADENCE.md) | How often to update these docs |

## Related (outside this folder)

| Doc | Role |
| --- | --- |
| [`../../ROADMAP.md`](../../ROADMAP.md) | Short public checklist |
| [`../roadmap.md`](../roadmap.md) | Phase overview (synced to goalposts) |
| [`../../research/open-questions.md`](../../research/open-questions.md) | Unresolved P0–P2 questions |
| [`../vision.md`](../vision.md) | Product north star |
| [`../../CHANGELOG.md`](../../CHANGELOG.md) | What landed |

## Rules

1. **Goalposts beat vibes.** A phase is not “done” until its goalposts in [GOALPOSTS.md](GOALPOSTS.md) are checked with evidence.
2. **TODO is finite.** Cap active TODO items; overflow goes to [BACKLOG.md](BACKLOG.md).
3. **One owner field.** Prefer `Owner:` (person or `@Syvit`) on active goalposts and TODO items.
4. **Link evidence.** When closing a goalpost, add a commit, PR, doc path, or experiment ID.
5. **Agents update STATUS + TODO** when they finish a milestone-sized chunk of work.
