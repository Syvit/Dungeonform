"""Load tile packs and dungeon requests from disk."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def load_json(path: Path) -> Any:
    with path.open(encoding="utf-8") as f:
        return json.load(f)


def load_request(path: Path) -> dict[str, Any]:
    data = load_json(path)
    if "seed" not in data or "size" not in data:
        raise ValueError(f"Invalid dungeon request: {path}")
    return data


def load_pack(pack_dir: Path) -> list[dict[str, Any]]:
    """Load all *.json tile definitions from a directory (skip README)."""
    tiles: list[dict[str, Any]] = []
    if not pack_dir.is_dir():
        raise FileNotFoundError(f"Pack directory not found: {pack_dir}")
    for path in sorted(pack_dir.glob("*.json")):
        tile = load_json(path)
        if "id" not in tile or "type" not in tile or "exits" not in tile:
            raise ValueError(f"Invalid tile file: {path}")
        tiles.append(tile)
    if not tiles:
        raise ValueError(f"No tiles found in pack: {pack_dir}")
    return tiles


def filter_tiles(
    tiles: list[dict[str, Any]],
    *,
    theme: str | None,
    banned_tags: list[str] | None,
    allow_vertical: bool,
) -> list[dict[str, Any]]:
    banned = set(banned_tags or ())
    out: list[dict[str, Any]] = []
    for tile in tiles:
        tags = set(tile.get("tags") or [])
        if banned & tags:
            continue
        if theme and theme not in tags:
            continue
        if not allow_vertical:
            if any(e.get("dir") in ("Up", "Down") for e in tile.get("exits") or []):
                continue
        out.append(tile)
    return out
