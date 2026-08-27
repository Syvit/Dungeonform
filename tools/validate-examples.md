# Validate examples against schemas

## Command (preferred)

From repo root, after `pip install -r requirements-dev.txt`:

```powershell
pytest tests/test_schemas.py -q
```

This uses `jsonschema` Draft 2020-12 against:

- `schemas/tile.schema.json` ← `examples/tiles/*.json`
- `schemas/dungeon-request.schema.json` ← `examples/requests/sample-dungeon-request.json`

## Offline generate smoke

```powershell
$env:PYTHONPATH = "tools"
python -m dungeonform_gen --request examples/requests/sample-dungeon-request.json --pack examples/tiles --out out/layout.json --pretty
```

## Future

A dedicated `tools/validate_examples.py` CLI may wrap the same checks for authors without pytest; the test module is the source of truth today.
