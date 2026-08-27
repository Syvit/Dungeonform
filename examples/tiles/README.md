# Example tiles

Minimal **nordic example pack** for the offline generator and schema tests. Not real Creation Kit assets.

| File | Type | Role |
| --- | --- | --- |
| `sample-entrance.json` | entrance | Start tile |
| `sample-corridor.json` | corridor | Straight connector |
| `sample-chamber.json` | chamber | Room (`treasure-capable`) |
| `sample-junction.json` | junction | Branching |
| `sample-exit.json` | exit | End / boss (`boss` tag) |
| `sample-cap.json` | cap | Dead-end closer |

Generate:

```bash
python -m dungeonform_gen --request examples/requests/sample-dungeon-request.json --pack examples/tiles --out out/layout.json --pretty
```

Run from repo root with `PYTHONPATH=tools` (see `docs/guides/testing.md`).
