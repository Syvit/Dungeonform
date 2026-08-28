# Dungeonform

**Fully procedural tile-based dungeon generation for Skyrim SE.**

> **Status:** Scaffold / early design — not a working plugin yet.

Dungeonform aims to generate complete, navigable Skyrim Special Edition dungeons from procedural tile layouts: rooms, corridors, and connectors assembled with navmesh-aware placement, exported through SSEEdit/ESP tooling, and eventually usable at runtime (including multiplayer-oriented paths such as SkyMP).

## Relationship to Mundusform

Dungeonform is a **modification and specialization** of [Mundusform](https://github.com/hefftv/Mundusform). Mundusform provides the upstream inspiration and technical base; this repository focuses on fully procedural dungeon generation rather than general worldform tooling.

Upstream: **https://github.com/hefftv/Mundusform**

## Goals

- **Procedural layouts** — generate coherent tile-based dungeon graphs (rooms, halls, junctions) from seeds and constraints
- **Navmesh-aware tiles** — respect navigation connectivity so generated spaces are traversable
- **SSEEdit / ESP output** — emit or assist authoring of plugin data consumable by Skyrim SE tooling
- **Eventual runtime / SkyMP** — path toward in-session or multiplayer-aware generation once core generation and export mature

## Repository map

| Path | Role |
|------|------|
| [`docs/`](docs/) | Design decisions, roadmap detail, contributor-facing documentation |
| [`research/`](research/) | Experiments, findings, and investigation notes |
| [`design/`](design/) | Layout/system design artifacts |
| [`schemas/`](schemas/) | JSON (and related) schemas for tile/layout interchange |
| [`examples/`](examples/) | Sample layouts and fixtures validated against schemas |
| [`CHANGELOG.md`](CHANGELOG.md) | Release and Unreleased change log |
| [`ROADMAP.md`](ROADMAP.md) | Public roadmap summary |
| [`docs/management/`](docs/management/README.md) | **Goalposts, STATUS, PLAN, TODO, milestones** |
| [`packaging/`](packaging/ck-data/README.md) | Creation Kit / Data install payload + Nexus FOMOD |
| [`docs/guides/installation.md`](docs/guides/installation.md) | **Install guide** — MO2, CKPE, verify, uninstall |
| [`tests/`](docs/guides/testing.md) | Pytest suite (offline gen + packaging) |
| [`AGENTS.md`](AGENTS.md) | Guidance for AI coding agents |
| [`notes/`](notes/) | Ephemeral scratch notes (not lasting docs) |
| [`vendor/`](vendor/) | Future Mundusform source (submodule/subtree — not vendored yet) |
| [`tools/`](tools/) | Future validation and doc-generation scripts |

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for contribution guidelines. Use the GitHub issue and pull request templates under [`.github/`](.github/).

## License & attribution

Dungeonform is intended to be released under the **MIT License** (see [`LICENSE`](LICENSE)).

Third-party and upstream attributions (Mundusform, SKSE, xbyak, and related) are tracked in [`THIRD_PARTY.md`](THIRD_PARTY.md).

Mundusform: [hefftv/Mundusform](https://github.com/hefftv/Mundusform).
