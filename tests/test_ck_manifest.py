"""Manifest structure and install dry-run semantics (no Skyrim required)."""

from __future__ import annotations

import json
from pathlib import Path


def test_manifest_has_required_sources(repo_root: Path, packaging_manifest: dict):
    source_root = repo_root / "packaging" / "ck-data"
    assert packaging_manifest.get("stampFile")
    entries = packaging_manifest["entries"]
    assert entries
    for entry in entries:
        assert "id" in entry and "source" in entry and "dest" in entry
        src = source_root / entry["source"]
        if entry.get("required", False):
            assert src.is_file() or src.exists(), f"required missing: {entry['source']}"


def test_manifest_optional_may_be_absent(repo_root: Path, packaging_manifest: dict):
    source_root = repo_root / "packaging" / "ck-data"
    optionals = [e for e in packaging_manifest["entries"] if not e.get("required", False)]
    assert optionals, "expected optional ESP/DLL entries for post-vendor"
    for entry in optionals:
        # may or may not exist; just ensure dest is under Data-style relative path
        assert not entry["dest"].startswith("/")
        assert ".." not in Path(entry["dest"]).parts


def test_ck_install_dry_run(repo_root: Path, tmp_path: Path):
    import subprocess

    target = tmp_path / "Data"
    script = repo_root / "tools" / "ck-install.ps1"
    # PowerShell dry-run should exit 0
    cmd = [
        "powershell",
        "-NoProfile",
        "-ExecutionPolicy",
        "Bypass",
        "-File",
        str(script),
        "-Target",
        str(target),
        "-DryRun",
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, check=False)
    assert result.returncode == 0, result.stdout + result.stderr
    assert "[dry-run]" in result.stdout
    assert not (target / ".dungeonform-install.json").exists()


def test_ck_install_and_uninstall_roundtrip(repo_root: Path, tmp_path: Path):
    import subprocess

    target = tmp_path / "Data"
    install = repo_root / "tools" / "ck-install.ps1"
    uninstall = repo_root / "tools" / "ck-uninstall.ps1"

    r1 = subprocess.run(
        [
            "powershell",
            "-NoProfile",
            "-ExecutionPolicy",
            "Bypass",
            "-File",
            str(install),
            "-Target",
            str(target),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert r1.returncode == 0, r1.stdout + r1.stderr
    stamp = target / ".dungeonform-install.json"
    assert stamp.is_file()
    assert (target / "Mundusform" / "Settings.json").is_file()
    assert (target / "Dungeonform" / "README.md").is_file()

    data = json.loads(stamp.read_text(encoding="utf-8-sig"))
    assert data["files"]

    r2 = subprocess.run(
        [
            "powershell",
            "-NoProfile",
            "-ExecutionPolicy",
            "Bypass",
            "-File",
            str(uninstall),
            "-Target",
            str(target),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert r2.returncode == 0, r2.stdout + r2.stderr
    assert not stamp.exists()
    assert not (target / "Mundusform" / "Settings.json").exists()
