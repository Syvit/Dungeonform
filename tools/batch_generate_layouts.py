#!/usr/bin/env python3
"""Batch-generate seeded offline layouts for authoring preview (ADR 0005).

Example:
  set PYTHONPATH=tools
  python tools/batch_generate_layouts.py ^
    --request examples/requests/sample-dungeon-request.json ^
    --pack examples/tiles ^
    --seeds 1,2,3,10,42 ^
    --out-dir out/layouts
"""

from __future__ import annotations

import argparse
import copy
import json
import sys
from pathlib import Path

# Allow `python tools/batch_generate_layouts.py` without PYTHONPATH when run from repo root.
_TOOLS = Path(__file__).resolve().parent
if str(_TOOLS) not in sys.path:
    sys.path.insert(0, str(_TOOLS))

from dungeonform_gen.generator import GenerationError, generate_layout  # noqa: E402
from dungeonform_gen.pack import load_pack, load_request  # noqa: E402


def parse_seeds(spec: str) -> list[int]:
    """Parse '1,2,3' or '1-5' or mix '1,3,10-12'."""
    out: list[int] = []
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            a, b = part.split("-", 1)
            start, end = int(a), int(b)
            if end < start:
                raise ValueError(f"bad range: {part}")
            out.extend(range(start, end + 1))
        else:
            out.append(int(part))
    if not out:
        raise ValueError("no seeds parsed")
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Batch offline layout generation (seeded; not ESP bake)"
    )
    parser.add_argument("--request", type=Path, required=True)
    parser.add_argument("--pack", type=Path, required=True)
    parser.add_argument(
        "--seeds",
        required=True,
        help="Comma list and/or ranges, e.g. 1,2,10-15",
    )
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--pretty", action="store_true", default=True)
    args = parser.parse_args(argv)

    try:
        seeds = parse_seeds(args.seeds)
        base = load_request(args.request)
        tiles = load_pack(args.pack)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    args.out_dir.mkdir(parents=True, exist_ok=True)
    index: list[dict] = []
    failed = 0

    for seed in seeds:
        req = copy.deepcopy(base)
        req["seed"] = seed
        out_path = args.out_dir / f"layout-seed-{seed}.json"
        try:
            layout = generate_layout(req, tiles)
        except GenerationError as exc:
            print(f"seed {seed}: FAIL {exc}", file=sys.stderr)
            failed += 1
            index.append({"seed": seed, "ok": False, "error": str(exc)})
            continue
        text = json.dumps(layout, indent=2 if args.pretty else None, sort_keys=True)
        out_path.write_text(text + "\n", encoding="utf-8")
        print(
            f"seed {seed}: ok hash={layout['hash']} tiles={layout['stats']['tileCount']} -> {out_path}"
        )
        index.append(
            {
                "seed": seed,
                "ok": True,
                "hash": layout["hash"],
                "tileCount": layout["stats"]["tileCount"],
                "path": out_path.name,
            }
        )

    index_path = args.out_dir / "index.json"
    index_path.write_text(json.dumps(index, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {index_path} ({len(seeds) - failed}/{len(seeds)} ok)")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
