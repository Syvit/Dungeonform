"""Mundusform array → object-schema converter."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import jsonschema


def test_convert_vendor_blocks_validate(repo_root: Path, tmp_path: Path):
    blocks = (
        repo_root / "vendor" / "Mundusform" / "datafiles" / "Mundusform" / "Blocks"
    )
    if not blocks.is_dir():
        import pytest

        pytest.skip("Mundusform submodule Blocks not present")

    out_dir = tmp_path / "converted"
    cmd = [
        sys.executable,
        str(repo_root / "tools" / "mundusform_convert.py"),
        "--blocks",
        str(blocks),
        "--out-dir",
        str(out_dir),
        "--theme",
        "dwemer",
    ]
    proc = subprocess.run(cmd, cwd=repo_root, capture_output=True, text=True)
    assert proc.returncode == 0, proc.stderr
    index = json.loads((out_dir / "convert-index.json").read_text(encoding="utf-8"))
    assert len(index["ok"]) >= 10
    assert not index["errors"]

    schema = json.loads(
        (repo_root / "schemas" / "tile.schema.json").read_text(encoding="utf-8")
    )
    # Spot-check a handful against schema (drop $schema for validator)
    for row in index["ok"][:8]:
        tile = json.loads((out_dir / row["out"]).read_text(encoding="utf-8"))
        tile.pop("$schema", None)
        jsonschema.validate(instance=tile, schema=schema)


def test_convert_sample_hall_dirs(repo_root: Path, tmp_path: Path):
    sample = (
        repo_root
        / "vendor"
        / "Mundusform"
        / "datafiles"
        / "Mundusform"
        / "Blocks"
        / "DweFacadeHallSm1way01.json"
    )
    if not sample.is_file():
        import pytest

        pytest.skip("sample block missing")

    out_dir = tmp_path / "one"
    cmd = [
        sys.executable,
        str(repo_root / "tools" / "mundusform_convert.py"),
        "--blocks",
        str(sample.parent),
        "--out-dir",
        str(out_dir),
    ]
    # converting whole dir is fine; assert the one hall
    subprocess.run(cmd, cwd=repo_root, check=True, capture_output=True)
    tile = json.loads((out_dir / "DweFacadeHallSm1way01.json").read_text(encoding="utf-8"))
    assert tile["type"] == "corridor"
    assert tile["exits"]
    assert tile["exits"][0]["dir"] in ("N", "E", "S", "W", "Up", "Down")
