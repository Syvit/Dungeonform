# tools/

Development tooling for Dungeonform.

| Tool | Purpose |
| --- | --- |
| [`dungeonform_gen/`](dungeonform_gen/) | Offline seeded layout generator (`python -m dungeonform_gen`) |
| [`ck-install.ps1`](ck-install.ps1) | Install `packaging/ck-data` into Skyrim Data / MO2 mod folder |
| [`ck-uninstall.ps1`](ck-uninstall.ps1) | Stamp-based uninstall (safe) |
| [`build-nexus-release.ps1`](build-nexus-release.ps1) | Build FOMOD zip for Nexus / MO2 (`dist/nexus/`) |
| [`check-deps.ps1`](check-deps.ps1) | Probe SE / CK / CKPE / SSEEdit / Python |
| [`validate-examples.md`](validate-examples.md) | How to validate examples (`pytest tests/test_schemas.py`) |

## Conventions

- Prefer portable scripts; non-interactive; clear exit codes; runnable from repo root.
- Python package imports via `PYTHONPATH=tools` or `pytest.ini` `pythonpath = tools`.

See [`docs/guides/testing.md`](../docs/guides/testing.md).
