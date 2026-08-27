# Definition of Done

Shared quality bar. Work is not “done” when code merely exists — it meets the checklist for its type.

## All work (always)

- [ ] Linked to a **goalpost** (`GP-x.y`) and/or backlog ID (`BL-xx`) when applicable
- [ ] [`CHANGELOG.md`](../../CHANGELOG.md) **Unreleased** updated if user-visible or structural
- [ ] Speculative claims marked; no invented SKSE APIs
- [ ] [STATUS.md](STATUS.md) / [TODO.md](TODO.md) updated if the item was tracked there
- [ ] No secrets committed (`.env`, credentials, local Skyrim paths with tokens)

## Documentation

- [ ] Links resolve (relative paths checked)
- [ ] Inherited vs planned labeled where relevant
- [ ] Open questions updated if the doc answers an OQ

## Research / experiments

- [ ] Status and outcome fields filled (`research/experiments/`)
- [ ] Speculation tagged; measurements noted as `[MEASURE]` until done
- [ ] Result linked from [open-questions.md](../../research/open-questions.md) if it closes an OQ

## Schemas / examples

- [ ] Examples still match schemas (hand-check or validator)
- [ ] `$schema` pointers correct
- [ ] Breaking schema changes noted in CHANGELOG + bump plan

## Design docs

- [ ] Conflicts with ADRs called out or ADR updated
- [ ] Implementation implications listed (what code/docs must change)

## Code (once plugin exists)

- [ ] Builds on documented toolchain (GP-1.2)
- [ ] Determinism: seeded paths don’t use wall-clock entropy
- [ ] Diagnostics on failure (no silent empty dungeon)
- [ ] License headers / attribution preserved on vendored files
- [ ] Basic smoke: relevant golden path or unit/script test touched
- [ ] Papyrus/API docs updated if surface changed

## Goalpost closure

- [ ] Acceptance criteria in [GOALPOSTS.md](GOALPOSTS.md) literally met
- [ ] **Evidence** field filled (commit, PR, doc path, EXP id)
- [ ] Status set to `done`
- [ ] Dependent TODO items closed or re-queued

## Milestone closure

- [ ] All required goalposts `done`
- [ ] Demo steps in [MILESTONES.md](MILESTONES.md) executable by a second person
- [ ] CHANGELOG section prepared
- [ ] [STATUS.md](STATUS.md) points at next milestone
