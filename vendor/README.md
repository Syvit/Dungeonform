# vendor/

Home for **Mundusform** (and related) source used by Dungeonform.

## Current status

**Mundusform is vendored** as a git submodule:

| Path | Remote | Pinned commit |
| --- | --- | --- |
| [`vendor/Mundusform`](Mundusform/) | https://github.com/hefftv/Mundusform.git | `4f7b2fbd555ad16b93c3e751b1b811cecce5e8d7` (`v1 release`) |

```powershell
git submodule update --init --recursive
```

Attribution: MIT © Bryn Stringer — see [`THIRD_PARTY.md`](../THIRD_PARTY.md).

## Product note

Dungeonform v1 ships **baked variety** via a CK authoring helper (seeded generate → bake → CKPE polish), not runtime endless PlaceAtMe as the player default. See [ADR 0005](../docs/decisions/0005-ck-authoring-helper-baked-variety.md). Mundusform SKSE remains the generate/capture engine for that toolbench.

## Guidelines

- Prefer extending Mundusform patterns over inventing parallel architectures.
- Record pin changes in `THIRD_PARTY.md` and `CHANGELOG.md` (Unreleased).
- Do not commit large binary build outputs from the Mundusform tree into Dungeonform.
