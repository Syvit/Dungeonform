"""Patch Mundusform Capture .pas for selected-cell apply."""

from __future__ import annotations

import importlib.util
from pathlib import Path


def _load_patch_mod(repo_root: Path):
    mod_path = repo_root / "tools" / "xedit" / "patch_pas_use_selected_cell.py"
    spec = importlib.util.spec_from_file_location("pas_patch", mod_path)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_patch_create_record(tmp_path: Path, repo_root: Path):
    mod = _load_patch_mod(repo_root)
    sample = (
        "unit userscript;\n"
        "begin Result := 0; if not (Signature(e) = 'CELL') then begin Exit; end; "
        "cell := createRecord(GetFile(e), 'CELL');\n"
        "SetElementEditValues(cell, 'EDID', 'Cell Name');\n"
        "end;\n"
    )
    src = tmp_path / "UndauntedRift.pas"
    src.write_text(sample, encoding="utf-8")
    out = tmp_path / "out.pas"
    assert mod.main([str(src), "--out", str(out), "--also-edid", "DFDungeon_Seed_1"]) == 0
    text = out.read_text(encoding="utf-8")
    assert "createRecord" not in text
    assert "cell := e;" in text
    assert "DFDungeon_Seed_1" in text


def test_patch_missing_pattern_fails(tmp_path: Path, repo_root: Path):
    mod = _load_patch_mod(repo_root)
    src = tmp_path / "empty.pas"
    src.write_text("unit userscript; begin end.\n", encoding="utf-8")
    assert mod.main([str(src)]) == 1
