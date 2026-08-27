# Third-party attributions

Dungeonform depends on or is inspired by third-party projects. Exact versions, licenses, and vendored trees will be filled in as dependencies are adopted. Until then, treat entries below as **placeholders**.

## Upstream inspiration / base

| Project | Role | Link | License (TBD) |
|---------|------|------|----------------|
| **Mundusform** | Upstream inspiration and intended technical base | https://github.com/hefftv/Mundusform | See upstream repo |

Mundusform source is **not** vendored in this repository yet. See [`vendor/README.md`](vendor/README.md).

## Skyrim / tooling ecosystem (expected)

| Project | Role | Notes |
|---------|------|--------|
| **SKSE** (Skyrim Script Extender) | Runtime extension platform for Skyrim SE plugins | Do not invent APIs; cite official/docs sources |
| **SSEEdit / xEdit** | Plugin inspection and ESP/ESM workflows | Export/interop design may target xEdit-friendly data |
| **xbyak** | JIT assembler often used in SKSE-related C++ projects | Attribution required if/when linked |

## Other

Additional libraries (JSON schema validators, build tooling, etc.) will be listed here when added, with license text or SPDX identifiers and links to original sources.

---

When vendoring or linking a dependency, update this file in the same change and note it under **Unreleased** in `CHANGELOG.md`.
