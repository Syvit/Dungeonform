"""CLI: python -m dungeonform_gen --request ... --pack ... --out ..."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .generator import GenerationError, generate_layout
from .pack import load_pack, load_request


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Dungeonform offline layout generator")
    parser.add_argument("--request", type=Path, required=True, help="Path to dungeon request JSON")
    parser.add_argument("--pack", type=Path, required=True, help="Directory of tile JSON files")
    parser.add_argument("--out", type=Path, help="Write layout JSON to this path")
    parser.add_argument("--pretty", action="store_true", help="Pretty-print JSON")
    args = parser.parse_args(argv)

    try:
        request = load_request(args.request)
        tiles = load_pack(args.pack)
        layout = generate_layout(request, tiles)
    except (OSError, ValueError, GenerationError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    text = json.dumps(layout, indent=2 if args.pretty else None, sort_keys=args.pretty)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text + "\n", encoding="utf-8")
        print(f"wrote {args.out} hash={layout['hash']} tiles={layout['stats']['tileCount']}")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
