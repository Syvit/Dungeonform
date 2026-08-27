"""Nexus / FOMOD packaging smoke tests."""

from __future__ import annotations

import subprocess
from pathlib import Path


def test_fomod_metadata_exists(repo_root: Path):
    fomod = repo_root / "packaging" / "fomod"
    assert (fomod / "ModuleConfig.xml").is_file()
    assert (fomod / "info.xml").is_file()
    text = (fomod / "ModuleConfig.xml").read_text(encoding="utf-8")
    assert "00 Core" in text
    assert "Dungeonform" in text


def test_nexus_docs_exist(repo_root: Path):
    nexus = repo_root / "packaging" / "nexus"
    assert (nexus / "README.md").is_file()
    assert (nexus / "NEXUS_DESCRIPTION.md").is_file()
    assert (repo_root / "docs" / "guides" / "nexus-publishing.md").is_file()


def test_build_nexus_release(repo_root: Path, tmp_path: Path):
    script = repo_root / "tools" / "build-nexus-release.ps1"
    out = tmp_path / "nexus-out"
    result = subprocess.run(
        [
            "powershell",
            "-NoProfile",
            "-ExecutionPolicy",
            "Bypass",
            "-File",
            str(script),
            "-OutDir",
            str(out),
            "-Version",
            "0.0.0-test",
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    stage = out / "Dungeonform-0.0.0-test"
    assert (stage / "fomod" / "ModuleConfig.xml").is_file()
    assert (stage / "fomod" / "info.xml").is_file()
    assert (stage / "00 Core" / "Mundusform" / "Settings.json").is_file()
    assert (stage / "00 Core" / "Dungeonform" / "README.md").is_file()
    assert (out / "Dungeonform-0.0.0-test.zip").is_file()
    info = (stage / "fomod" / "info.xml").read_text(encoding="utf-8")
    assert "0.0.0-test" in info
