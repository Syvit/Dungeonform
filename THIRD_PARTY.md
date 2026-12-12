# Third-party attributions

Dungeonform depends on or is inspired by third-party projects. Exact versions and licenses are filled as dependencies are adopted.

## Upstream inspiration / base

| Project | Role | Link | License |
|---------|------|------|---------|
| **Mundusform** | Upstream technical base (submodule) | https://github.com/hefftv/Mundusform · [Nexus 37348](https://www.nexusmods.com/skyrimspecialedition/mods/37348) | MIT © Bryn Stringer |
| **Undaunted** | Reference host / rift consumer | https://github.com/kaosnyrb/Undaunted · [Nexus 35532](https://www.nexusmods.com/skyrimspecialedition/mods/35532) | See upstream |

**Vendored pin:** [`vendor/Mundusform`](vendor/Mundusform) @ `4f7b2fbd555ad16b93c3e751b1b811cecce5e8d7` (`v1 release`). See [`vendor/README.md`](vendor/README.md).

## Required toolbench

| Project | Role | Link | Notes |
|---------|------|------|--------|
| **Creation Kit Platform Extended (CKPE)** | Creation Kit stability / navmesh UX | [Nexus 71371](https://www.nexusmods.com/skyrimspecialedition/mods/71371) · [GitHub](https://github.com/Perchik71/Creation-Kit-Platform-Extended) | LGPL-3.0 (v0.6+); install beside `CreationKit.exe` |
| **SSEEdit / xEdit** | Apply bake `.pas` scripts | [Nexus 164](https://www.nexusmods.com/skyrimspecialedition/mods/164) · https://github.com/TES5Edit/TES5Edit | |
| **SKSE** | Runtime extension (in-game gen) | https://skse.silverlock.org/ | |
| **xbyak** | JIT assembler (when linking SKSE C++) | https://github.com/herumi/xbyak | Attribution when vendored |

## Recommended / companion

See [`docs/dependencies/companion-tools.md`](docs/dependencies/companion-tools.md) for the full survey (Engine Fixes, Champollion, bundled xEdit scripts, FonixData, etc.).

## Other

Python packages used for offline generation/tests (`pytest`, `jsonschema`) are declared in [`requirements-dev.txt`](requirements-dev.txt).

---

When vendoring or linking a dependency, update this file in the same change and note it under **Unreleased** in `CHANGELOG.md`.
