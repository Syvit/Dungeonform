# Testing guide

Dungeonform’s **always-on** suite proves offline generation and packaging without Skyrim installed. SKSE / Creation Kit checks are opt-in via environment variables.

## Setup

```powershell
cd G:\Dev\hefftv\Dungeonform
python -m pip install -r requirements-dev.txt
```

`pytest.ini` sets `pythonpath = tools` so `import dungeonform_gen` works.

## Run

```powershell
pytest -q
```

Expected: schema, generator, and CK manifest tests **pass**; integration tests **skip** unless env vars are set.

### Offline generate (manual)

```powershell
$env:PYTHONPATH = "tools"
python -m dungeonform_gen --request examples/requests/sample-dungeon-request.json --pack examples/tiles --out out/layout.json --pretty
```

### What “green” means

| Layer | Passes when |
| --- | --- |
| `tests/test_schemas.py` | Example tiles + request validate against `schemas/` |
| `tests/test_generator.py` | Same seed → same hash; different seeds differ; reachability + exit present |
| `tests/test_ck_manifest.py` | Manifest sources exist; install dry-run + install/uninstall roundtrip |
| `tests/integration/*` | Skipped by default; see below |

## Opt-in integration

| Variable | Effect |
| --- | --- |
| `DUNGEONFORM_SKYRIM_DATA` | Enable `test_ck_data_present` against an installed Data folder |
| `DUNGEONFORM_RUN_SKSE=1` | Enable SKSE golden stub (`DUNGEONFORM_SKYRIM_ROOT` required) |

See [`tests/integration/skse_golden_path.md`](../../tests/integration/skse_golden_path.md).

## Validate examples only

```powershell
pytest tests/test_schemas.py -q
```

Also documented in [`tools/validate-examples.md`](../../tools/validate-examples.md).
