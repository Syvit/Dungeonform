"""Stable layout hashing for determinism checks."""

from __future__ import annotations

import hashlib
import json
from typing import Any


def layout_hash(layout: dict[str, Any]) -> str:
    """Hash placements only (sorted), ignoring stats/timestamps."""
    placements = layout.get("placements") or []
    normalized = sorted(
        placements,
        key=lambda p: (p["tileId"], p["x"], p["y"], p["z"], p["yaw"]),
    )
    payload = json.dumps(normalized, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()
