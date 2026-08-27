# ADR 0003: Offline generator as CI truth + Data-manifest CK packaging

- **Status:** Accepted
- **Date:** 2026-08-27
- **Tags:** testing, generator, creation-kit, packaging

## Context

Dungeonform needs a way to **prove generation** before Mundusform is vendored and an SKSE DLL builds. Creation Kit cannot run the procedural generator; the Mundusform wiki path is SE (SKSE) → `.pas` → SSEEdit → CK nav polish.

Contributors also need **seamless install/uninstall** of plugin Data so CK/SE can load content without manually hunting files—and without wiping unrelated mods.

## Decision

1. **Offline seeded layout generator** (`tools/dungeonform_gen`) + **pytest** are the CI source of truth for layout determinism and reachability until an SKSE implementation matches hashes/behavior (Phase 2–4).
2. **CK integration** is **Data-manifest based**: `packaging/manifest.json` + `ck-install.ps1` / `ck-uninstall.ps1` with a `.dungeonform-install.json` stamp. No invented binary ESP/DLL; optional entries skip until vendor/build.
3. **OQ-3 provisional:** bake-first (SSEEdit→CK) for v1 authoring; runtime PlaceAtMe stays Phase 4.

## Consequences

### Positive

- `pytest` runs on a clean machine with Python only.
- Goalposts GP-0.6 / GP-1.6 can close without a game install.
- Uninstall is safe (stamp-scoped).

### Negative / risks

- Offline generator may diverge from future SKSE `BuildDungeon` — track parity tests later.
- CK still cannot “generate”; docs must keep that clear to avoid false expectations.

### Follow-ups

- GP-1.1 vendor Mundusform; flip ESP/DLL manifest `required` when present.
- GP-2.5 align SKSE hashes with offline hashes or document intentional differences.
