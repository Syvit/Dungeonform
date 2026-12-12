# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- SSEEdit bake helpers: `tools/xedit/patch_pas_use_selected_cell.py` + `DungeonformApplyBake.pas` (BL-44).
- Mundusform array → object-schema converter `tools/mundusform_convert.py` (BL-01); artifacts under `research/experiments/artifacts/converted-tiles/`.
- EXP-001 R1 quadsize analysis (100% match on vendored Blocks).
- ADR 0006: keep Mundusform/Undaunted names through bake MVP (GP-1.5).
- Offline Mundusform socket analyzer (`tools/analyze_mundusform_sockets.py`); EXP-001 R0 closed at 100% on vendored Blocks.
- EXP-002 offline seed hashes + `research/experiments/artifacts/`.
- Batch bake + limited runtime variance design (`design/authoring/batch-bake-pipeline.md`, `design/ux/runtime-variance.md`); `tools/xedit/README.md` stub.
- GP-1.2 build recipe ([`docs/guides/mundusform-build.md`](docs/guides/mundusform-build.md)): VS2019/`v142`, prebuilt 1.5.97 DLL, MSBuild gap notes.
- GP-1.3 capability inventory ([`docs/architecture/mundusform-capability-inventory.md`](docs/architecture/mundusform-capability-inventory.md)).
- Golden bake guide + offline batch layouts (`docs/guides/golden-bake-pipeline.md`, `tools/batch_generate_layouts.py`) for ADR 0005 authoring helper.
- ADR 0005: CK authoring helper + baked variety (seeded batch bake; limited runtime enemy/loot variance).
- ADR 0004: Mundusform `Blocks/` as runtime tile install path; draft object schema stays offline-only until converter.
- Vendored [Mundusform](https://github.com/hefftv/Mundusform) as submodule `vendor/Mundusform` @ `4f7b2fb` (GP-1.1); packaging `Mundusform/Blocks/README.md`.
- Install guide ([`docs/guides/installation.md`](docs/guides/installation.md)): Nexus FOMOD, CKPE, `ck-install.ps1`, verify, uninstall, troubleshooting.
- Treat [CKPE (Nexus 71371)](https://www.nexusmods.com/skyrimspecialedition/mods/71371) as a **required** Creation Kit toolbench dependency; expand `check-deps.ps1` REQ/REC tiers and `DUNGEONFORM_CKPE_LOADER`.
- Companion-tools survey (`docs/dependencies/companion-tools.md`): xEdit Edit Scripts, Mundusform/Undaunted Nexus, Engine Fixes, Champollion, FonixData, MO2 AppID notes.
- Nexus/FOMOD packaging: `packaging/fomod`, `packaging/nexus`, `tools/build-nexus-release.ps1`, and `docs/guides/nexus-publishing.md` for MO2/Vortex zip uploads.

- Pytest suite: schema validation, generation determinism/reachability, CK manifest install/uninstall roundtrip; gated SKSE/CK integration stubs.
- Creation Kit Data packaging (`packaging/`) with `ck-install.ps1` / `ck-uninstall.ps1` stamp-based uninstall.
- Dependency stack docs + `tools/check-deps.ps1`; guides for testing and CK integration.
- ADR 0003: offline generator as CI truth; bake-first provisional for OQ-3.
- Goalposts GP-0.6 (offline tests) and GP-1.6 (CK packaging).

### Planned

- Port / adapt Mundusform core concepts for Skyrim Special Edition tile placement.
- Vendor Mundusform and verify SKSE build (GP-1.1–1.4).
- ESP/plugin export path via SSEEdit with real ESP in packaging manifest.
- Encounter, loot, and lighting density hooks (see `design/generator/difficulty-and-content.md`).

## [0.0.0-scaffold] - 2026-08-27

### Added

- Initial scaffold version marker (`VERSION` = `0.0.0-scaffold`).
- No runtime plugin or working generator yet — documentation and schemas only.

[Unreleased]: https://github.com/Syvit/Dungeonform/compare/v0.0.0-scaffold...HEAD
[0.0.0-scaffold]: https://github.com/Syvit/Dungeonform/releases/tag/v0.0.0-scaffold
