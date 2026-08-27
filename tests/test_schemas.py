"""Validate example JSON against schemas."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator


def _load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def test_tile_examples_match_schema(schemas_dir: Path, examples_tiles: Path):
    schema = _load(schemas_dir / "tile.schema.json")
    validator = Draft202012Validator(schema)
    files = sorted(examples_tiles.glob("*.json"))
    assert files, "expected example tile JSON files"
    for path in files:
        tile = _load(path)
        errors = sorted(validator.iter_errors(tile), key=lambda e: e.path)
        assert not errors, f"{path.name}: " + "; ".join(e.message for e in errors)


def test_dungeon_request_matches_schema(schemas_dir: Path, repo_root: Path):
    schema = _load(schemas_dir / "dungeon-request.schema.json")
    validator = Draft202012Validator(schema)
    path = repo_root / "examples" / "requests" / "sample-dungeon-request.json"
    req = _load(path)
    errors = sorted(validator.iter_errors(req), key=lambda e: e.path)
    assert not errors, "; ".join(e.message for e in errors)
