# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Project bootstrap: empty repository initialized as **Dungeonform**, a Mundusform-based tool for fully procedural Skyrim tile dungeons.
- Root orientation: `README.md`, `AGENTS.md`, `ROADMAP.md`, `THIRD_PARTY.md`, GitHub issue/PR templates.
- Docs scaffold: vision, architecture, guides, planned Papyrus/JSON APIs, ADRs, phased roadmap (`docs/`).
- Research scaffold: Mundusform prior art, layout/navmesh algorithms, Skyrim/SkyMP constraints, EXP-001/002 templates (`research/`).
- Design drafts for the procedural generator (seed, grammar, sockets, constraints, backtracking).
- Tile pack format outline and author workflow (snapshot → sockets → pack → generate → SSEEdit/ESP).
- Placeholder schemas for tile definitions and dungeon generation requests (`schemas/`).
- Sample corridor/chamber tiles and a sample dungeon request under `examples/`.
- Contributing guide, MIT license (Mundusform attribution retained), `.gitignore`, `VERSION` = `0.0.0-scaffold`.
- Project management suite under `docs/management/`: STATUS, PLAN, GOALPOSTS (GP-0…GP-5 + stretch), TODO, BACKLOG, MILESTONES (M0–M6), RISKS, definition of done, checklists, and cadence.

### Planned

- Port / adapt Mundusform core concepts for Skyrim Special Edition tile placement.
- Tile pack loader and validation against `schemas/tile.schema.json`.
- Seeded generation pipeline producing placeable cell layout data.
- ESP/plugin export path via SSEEdit or equivalent tooling (not yet implemented).
- Encounter, loot, and lighting density hooks (see `design/generator/difficulty-and-content.md`).

## [0.0.0-scaffold] - 2026-08-27

### Added

- Initial scaffold version marker (`VERSION` = `0.0.0-scaffold`).
- No runtime plugin or working generator yet — documentation and schemas only.

[Unreleased]: https://github.com/Syvit/Dungeonform/compare/v0.0.0-scaffold...HEAD
[0.0.0-scaffold]: https://github.com/Syvit/Dungeonform/releases/tag/v0.0.0-scaffold
