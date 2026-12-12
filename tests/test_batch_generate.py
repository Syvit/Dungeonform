"""Batch layout helper smoke tests."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


def test_batch_generate_script(repo_root: Path, tmp_path: Path):
    out_dir = tmp_path / "layouts"
    cmd = [
        sys.executable,
        str(repo_root / "tools" / "batch_generate_layouts.py"),
        "--request",
        str(repo_root / "examples" / "requests" / "sample-dungeon-request.json"),
        "--pack",
        str(repo_root / "examples" / "tiles"),
        "--seeds",
        "1,2",
        "--out-dir",
        str(out_dir),
    ]
    proc = subprocess.run(cmd, cwd=repo_root, capture_output=True, text=True)
    assert proc.returncode == 0, proc.stderr
    assert (out_dir / "layout-seed-1.json").is_file()
    assert (out_dir / "layout-seed-2.json").is_file()
    index = json.loads((out_dir / "index.json").read_text(encoding="utf-8"))
    assert len(index) == 2
    assert all(row["ok"] for row in index)
    assert index[0]["hash"] != index[1]["hash"]
