# Experiment artifacts

Generated offline (no Skyrim). Regenerate with:

```powershell
python tools/analyze_mundusform_sockets.py `
  --out research/experiments/artifacts/exp-001-socket-analysis.json `
  --summary-md research/experiments/artifacts/exp-001-socket-summary.md

python tools/batch_generate_layouts.py `
  --request examples/requests/sample-dungeon-request.json `
  --pack examples/tiles `
  --seeds 1,2,42,1337 `
  --out-dir research/experiments/artifacts/exp-002-layouts

python tools/mundusform_convert.py `
  --out-dir research/experiments/artifacts/converted-tiles `
  --theme mundusform
```
