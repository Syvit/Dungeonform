"""Offline Mundusform Blocks socket analyzer."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


def test_analyze_vendor_blocks(repo_root: Path, tmp_path: Path):
    blocks = (
        repo_root / "vendor" / "Mundusform" / "datafiles" / "Mundusform" / "Blocks"
    )
    if not blocks.is_dir():
        import pytest

        pytest.skip("Mundusform submodule Blocks not present")

    out = tmp_path / "socket-analysis.json"
    cmd = [
        sys.executable,
        str(repo_root / "tools" / "analyze_mundusform_sockets.py"),
        "--blocks",
        str(blocks),
        "--out",
        str(out),
    ]
    proc = subprocess.run(cmd, cwd=repo_root, capture_output=True, text=True)
    assert proc.returncode == 0, proc.stderr
    report = json.loads(out.read_text(encoding="utf-8"))
    assert report["parsedOk"] >= 10
    assert report["r0"]["totalExits"] >= 1
    assert "matchRate" in report["r0"]
    assert "r1" in report
    assert report["r1"]["checked"] >= 1
    assert report["r1"]["quadsizeMatch"] >= 1
