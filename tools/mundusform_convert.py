#!/usr/bin/env python3
"""Convert Mundusform array block JSON → Dungeonform object-schema tiles (BL-01).

Heuristic offline converter. Does not preserve full form/nav fidelity for gameplay;
enough for offline graph experiments and schema validation.

Example:
  python tools/mundusform_convert.py \\
    --blocks vendor/Mundusform/datafiles/Mundusform/Blocks \\
    --out-dir out/converted-tiles
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

TYPE_MAP = {
    "entrance": "entrance",
    "hall": "corridor",
    "room": "chamber",
    "exit": "exit",
    "end": "cap",
}


def _norm_type(raw: str) -> str:
    key = str(raw).strip().lower()
    return TYPE_MAP.get(key, "special")


def _slug(name: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "-", name).strip("-").lower()
    return s or "block"


def _dir_from_offset(x: float, y: float, z: float) -> str:
    """Map Mundusform exit offset to abstract N/E/S/W/Up/Down (Dungeonform grid)."""
    ax, ay, az = abs(x), abs(y), abs(z)
    if az >= ax and az >= ay and az > 0:
        return "Up" if z > 0 else "Down"
    # Dungeonform: N=(0,-1), S=(0,+1), E=(+1,0), W=(-1,0)
    if ay >= ax:
        return "S" if y >= 0 else "N"
    return "E" if x >= 0 else "W"


def _size_class(quadsize: int | None) -> str:
    if quadsize is None:
        return "M"
    if quadsize <= 64:
        return "S"
    if quadsize <= 128:
        return "M"
    if quadsize <= 256:
        return "L"
    return "XL"


def _footprint(bbox: list, grid: int = 256) -> dict:
    """Bounding box [x, y, width, height] → rough grid size."""
    try:
        _x, _y, w, h = (float(bbox[0]), float(bbox[1]), float(bbox[2]), float(bbox[3]))
    except (IndexError, TypeError, ValueError):
        return {"x": 1, "y": 1, "z": 1}
    sx = max(1, int(round(abs(w) / grid)) or 1)
    sy = max(1, int(round(abs(h) / grid)) or 1)
    return {"x": sx, "y": sy, "z": 1}


def convert_block(data: list, *, source_name: str, theme: str) -> dict:
    type_row = data[0]
    bbox = data[1] if isinstance(data[1], list) else [0, 0, 512, 512]
    entrance = data[2] if isinstance(data[2], list) else []
    forms = data[3] if isinstance(data[3], list) else []
    nav = data[4] if isinstance(data[4], list) else []
    exits = data[5] if isinstance(data[5], list) else []

    block_type = _norm_type(type_row[0] if type_row else "special")
    entrance_id = str(entrance[0]) if entrance else source_name
    try:
        entrance_quad = int(entrance[4]) if len(entrance) > 4 else None
    except (TypeError, ValueError):
        entrance_quad = None

    out_exits: list[dict] = []
    # Synthetic entrance socket as required "from parent" is not in object schema;
    # encode exits only. Tag with connector id for offline matching experiments.
    for ex in exits:
        if not isinstance(ex, list) or not ex:
            continue
        try:
            et = str(ex[0])
            x, y, z = float(ex[1]), float(ex[2]), float(ex[3])
            q = int(ex[4]) if len(ex) > 4 else entrance_quad or 128
            bearing = int(ex[5]) if len(ex) > 5 else 0
        except (TypeError, ValueError, IndexError):
            continue
        out_exits.append(
            {
                "dir": _dir_from_offset(x, y, z),
                # Connector id kept as a tag so offline filters can see Mundusform exittype.
                "tags": [et, theme, f"quad-{q}", f"bearing-{bearing}"],
                "sizeClass": _size_class(q),
                "required": True,
            }
        )

    # Caps / ends often have zero exits — keep empty list
    tile_id = f"mundusform.{_slug(source_name)}"
    tags = list(
        dict.fromkeys(
            [theme, block_type, "mundusform-converted", f"connector-{_slug(entrance_id)}"]
        )
    )
    return {
        "$schema": "../../schemas/tile.schema.json",
        "id": tile_id,
        "type": block_type,
        "size": _footprint(bbox),
        "exits": out_exits,
        "tags": tags,
        "refs": {
            "forms": [
                {
                    "plugin": f[0] if isinstance(f, list) and f else "Skyrim.esm",
                    "formId": f[1] if isinstance(f, list) and len(f) > 1 else 0,
                }
                for f in forms
                if isinstance(f, list)
            ]
        },
        "navmesh": {
            "quads": [
                {
                    "x": n[0],
                    "y": n[1],
                    "z": n[2],
                    "size": n[3] if len(n) > 3 else 128,
                }
                for n in nav
                if isinstance(n, list) and len(n) >= 3
            ],
            "entrance": {
                "id": entrance_id,
                "quadsize": entrance_quad,
            },
        },
        "description": f"Converted from Mundusform block {source_name}",
    }


def convert_dir(blocks_dir: Path, out_dir: Path, *, theme: str) -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)
    summary = {"ok": [], "errors": []}
    for path in sorted(blocks_dir.glob("*.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(data, list) or len(data) < 6:
                raise ValueError("expected Mundusform array len>=6")
            tile = convert_block(data, source_name=path.stem, theme=theme)
            dest = out_dir / f"{path.stem}.json"
            dest.write_text(json.dumps(tile, indent=2) + "\n", encoding="utf-8")
            summary["ok"].append({"source": path.name, "id": tile["id"], "out": dest.name})
        except (OSError, ValueError, json.JSONDecodeError, TypeError) as exc:
            summary["errors"].append({"source": path.name, "error": str(exc)})
    (out_dir / "convert-index.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8"
    )
    return summary


def main(argv: list[str] | None = None) -> int:
    repo = Path(__file__).resolve().parents[1]
    default_blocks = (
        repo / "vendor" / "Mundusform" / "datafiles" / "Mundusform" / "Blocks"
    )
    parser = argparse.ArgumentParser(description="Mundusform blocks → Dungeonform tiles")
    parser.add_argument("--blocks", type=Path, default=default_blocks)
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--theme", default="mundusform")
    args = parser.parse_args(argv)

    if not args.blocks.is_dir():
        print(f"error: blocks dir not found: {args.blocks}", file=sys.stderr)
        return 1

    summary = convert_dir(args.blocks, args.out_dir, theme=args.theme)
    print(
        f"converted {len(summary['ok'])} ok, {len(summary['errors'])} errors → {args.out_dir}"
    )
    return 1 if summary["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
