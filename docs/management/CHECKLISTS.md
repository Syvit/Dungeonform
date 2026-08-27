# Checklists

Copy/paste these at phase exits, PR time, and releases.

---

## Phase exit checklist

Phase: ______   Date: ______   Owner: ______

- [ ] All required goalposts for the phase are `done` (see [GOALPOSTS.md](GOALPOSTS.md))
- [ ] Deferred goalposts have written rationale
- [ ] [RISKS.md](RISKS.md) reviewed; new risks added
- [ ] P0 open questions for this phase answered or explicitly deferred ([open-questions](../../research/open-questions.md))
- [ ] [STATUS.md](STATUS.md) updated to next phase
- [ ] [TODO.md](TODO.md) re-groomed from [BACKLOG.md](BACKLOG.md)
- [ ] [CHANGELOG.md](../../CHANGELOG.md) reflects phase outcomes
- [ ] Decision gate for *next* phase satisfied ([PLAN.md](PLAN.md#decision-gates))

### Phase-specific extras

**Phase 1**

- [ ] Vendor commit hash recorded
- [ ] Getting-started build verified on at least one machine
- [ ] Golden pipeline notes saved (path: ______)

**Phase 2**

- [ ] Seed A / Seed B demo recorded
- [ ] Determinism hash method documented
- [ ] `BuildRift` still available or waiver ADR filed

**Phase 3**

- [ ] Fuzz N = ______ results attached
- [ ] Soft-lock playtest notes attached
- [ ] CK residual steps documented

**Phase 4**

- [ ] Sample host quest path documented
- [ ] Layout hash offline ≡ in-game for fixture
- [ ] SkyMP spike decision written

**Phase 5**

- [ ] Validator + linter documented
- [ ] Author walkthrough completed by someone other than the implementer (ideal)

---

## Pull request checklist

- [ ] Purpose stated (goalpost / BL / bug)
- [ ] Scope minimal; no drive-by refactors
- [ ] Docs/schemas updated if behavior or contracts change
- [ ] CHANGELOG Unreleased touched if needed
- [ ] No secrets / absolute machine-specific paths
- [ ] Test plan listed (even if manual)
- [ ] Milestone/goalpost progress noted if closing one

---

## Release checklist (tag)

Version: ______   Milestone: ______

- [ ] Milestone acceptance met ([MILESTONES.md](MILESTONES.md))
- [ ] `VERSION` file updated
- [ ] CHANGELOG: Unreleased → dated section; links updated
- [ ] Known limitations section accurate (nav, CK, MP)
- [ ] Tag annotated with milestone id (e.g. `M2`)
- [ ] THIRD_PARTY / LICENSE intact
- [ ] Smoke: clone tag → follow getting-started for that version

---

## Session end checklist (dev / agent)

- [ ] TODO boxes updated
- [ ] Goalpost statuses/evidence updated if work closed acceptance
- [ ] STATUS “what just landed / what’s next” refreshed
- [ ] New risks or OQs filed
- [ ] Scratch in `notes/` promoted or deleted
