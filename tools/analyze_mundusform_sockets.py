#!/usr/bin/env python3
"""Offline Mundusform Blocks/ socket analysis (EXP-001 R0) — no Skyrim required.

Reads array-format block JSON from vendor (or any Blocks directory).

Example:
  python tools/analyze_mundusform_sockets.py
  python tools/analyze_mundusform_sockets.py --blocks vendor/Mundusform/datafiles/Mundusform/Blocks --out out/socket-analysis.json
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path


def load_block(path: Path) -> dict | None:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return {"error": str(exc), "path": str(path)}
    if not isinstance(data, list) or len(data) < 6:
        return {"error": "expected array len>=6", "path": str(path)}
    type_row = data[0]
    entrance = data[2]
    exits = data[5]
    block_type = type_row[0] if type_row else "?"
    entrance_id = entrance[0] if isinstance(entrance, list) and entrance else None
    exit_types: list[str] = []
    if isinstance(exits, list):
        for ex in exits:
            if isinstance(ex, list) and ex:
                exit_types.append(str(ex[0]))
    return {
        "path": path.name,
        "type": str(block_type),
        "entranceId": entrance_id,
        "exitTypes": exit_types,
        "exitCount": len(exit_types),
        "formCount": len(data[3]) if isinstance(data[3], list) else 0,
        "navCount": len(data[4]) if isinstance(data[4], list) else 0,
    }


def analyze(blocks_dir: Path) -> dict:
    files = sorted(p for p in blocks_dir.glob("*.json") if p.is_file())
    blocks: list[dict] = []
    errors: list[dict] = []
    for path in files:
        row = load_block(path)
        if row is None:
            continue
        if "error" in row and "type" not in row:
            errors.append(row)
        else:
            blocks.append(row)

    by_type = Counter(b["type"] for b in blocks)
    entrance_ids = {b["entranceId"] for b in blocks if b.get("entranceId")}
    exit_ids = Counter(t for b in blocks for t in b["exitTypes"])

    # R0: exittype string must equal some block's entranceId
    unmatched_exits: Counter[str] = Counter()
    matched_edges = 0
    total_exits = 0
    providers: dict[str, list[str]] = defaultdict(list)
    for b in blocks:
        if b.get("entranceId"):
            providers[str(b["entranceId"])].append(b["path"])

    for b in blocks:
        for et in b["exitTypes"]:
            total_exits += 1
            if et in providers:
                matched_edges += 1
            else:
                unmatched_exits[et] += 1

    orphans = sorted(entrance_ids - set(exit_ids))  # entrances never targeted
    missing_targets = sorted(unmatched_exits.keys())

    return {
        "blocksDir": str(blocks_dir).replace("\\", "/"),
        "blockFileCount": len(files),
        "parsedOk": len(blocks),
        "parseErrors": errors,
        "byType": dict(by_type),
        "uniqueEntranceIds": sorted(str(x) for x in entrance_ids),
        "exitTypeCounts": dict(exit_ids),
        "r0": {
            "description": "exittype string equality vs some block entranceId",
            "totalExits": total_exits,
            "matchedExits": matched_edges,
            "unmatchedExits": dict(unmatched_exits),
            "matchRate": (matched_edges / total_exits) if total_exits else None,
            "entranceIdsNeverUsedAsExitTarget": orphans,
            "exitTypesWithNoProvider": missing_targets,
        },
        "blocks": blocks,
    }


def main(argv: list[str] | None = None) -> int:
    repo = Path(__file__).resolve().parents[1]
    default_blocks = (
        repo / "vendor" / "Mundusform" / "datafiles" / "Mundusform" / "Blocks"
    )
    parser = argparse.ArgumentParser(description="Analyze Mundusform Blocks sockets (offline)")
    parser.add_argument("--blocks", type=Path, default=default_blocks)
    parser.add_argument("--out", type=Path, help="Write full JSON report")
    parser.add_argument("--summary-md", type=Path, help="Write markdown summary")
    args = parser.parse_args(argv)

    if not args.blocks.is_dir():
        print(f"error: blocks dir not found: {args.blocks}", file=sys.stderr)
        return 1

    report = analyze(args.blocks)
    r0 = report["r0"]
    print(
        f"blocks={report['parsedOk']}/{report['blockFileCount']} "
        f"types={report['byType']} "
        f"R0 match={r0['matchedExits']}/{r0['totalExits']} "
        f"({(r0['matchRate'] or 0):.1%})"
    )
    if r0["exitTypesWithNoProvider"]:
        print("unmatched exit types:", ", ".join(r0["exitTypesWithNoProvider"]))

    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        # omit full block dump in default? keep it for EXP artifacts
        args.out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        print(f"wrote {args.out}")

    if args.summary_md:
        lines = [
            f"# Socket analysis ({report['blocksDir']})",
            "",
            f"- Parsed blocks: **{report['parsedOk']}**",
            f"- By type: `{report['byType']}`",
            f"- R0 matched exits: **{r0['matchedExits']}/{r0['totalExits']}**"
            f" ({(r0['matchRate'] or 0):.1%})",
            "",
            "## Exit types with no entrance provider",
            "",
        ]
        if r0["exitTypesWithNoProvider"]:
            for t in r0["exitTypesWithNoProvider"]:
                lines.append(f"- `{t}` (count={r0['unmatchedExits'].get(t, 0)})")
        else:
            lines.append("_None._")
        lines.append("")
        args.summary_md.parent.mkdir(parents=True, exist_ok=True)
        args.summary_md.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"wrote {args.summary_md}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
