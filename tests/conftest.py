"""Shared fixtures for Dungeonform tests."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def repo_root() -> Path:
    return REPO_ROOT


@pytest.fixture
def schemas_dir(repo_root: Path) -> Path:
    return repo_root / "schemas"


@pytest.fixture
def examples_tiles(repo_root: Path) -> Path:
    return repo_root / "examples" / "tiles"


@pytest.fixture
def sample_request(repo_root: Path) -> dict:
    path = repo_root / "examples" / "requests" / "sample-dungeon-request.json"
    return json.loads(path.read_text(encoding="utf-8"))


@pytest.fixture
def packaging_manifest(repo_root: Path) -> dict:
    path = repo_root / "packaging" / "manifest.json"
    return json.loads(path.read_text(encoding="utf-8"))
