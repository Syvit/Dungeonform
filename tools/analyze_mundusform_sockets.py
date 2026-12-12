#!/usr/bin/env python3
"""Offline Mundusform Blocks/ socket analysis (EXP-001 R0/R1) — no Skyrim required.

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


def _as_int(value) -> int | None:
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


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
    entrance_quad = None
    if isinstance(entrance, list) and len(entrance) > 4:
        entrance_quad = _as_int(entrance[4])

    exit_rows: list[dict] = []
    if isinstance(exits, list):
        for ex in exits:
            if not isinstance(ex, list) or not ex:
                continue
            exit_rows.append(
                {
                    "exittype": str(ex[0]),
                    "quadsize": _as_int(ex[4]) if len(ex) > 4 else None,
                    "bearing": _as_int(ex[5]) if len(ex) > 5 else None,
                }
            )
    return {
        "path": path.name,
        "type": str(block_type),
        "entranceId": entrance_id,
        "entranceQuadsize": entrance_quad,
        "exits": exit_rows,
        "exitTypes": [e["exittype"] for e in exit_rows],
        "exitCount": len(exit_rows),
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

    providers: dict[str, list[dict]] = defaultdict(list)
    for b in blocks:
        if b.get("entranceId"):
            providers[str(b["entranceId"])].append(
                {"path": b["path"], "entranceQuadsize": b.get("entranceQuadsize")}
            )

    unmatched_exits: Counter[str] = Counter()
    matched_edges = 0
    total_exits = 0

    # R1: among R0-matched exits, does exit.quadsize equal *some* provider entranceQuadsize?
    r1_checked = 0
    r1_ok = 0
    r1_mismatch: list[dict] = []
    r1_missing_size: list[dict] = []

    for b in blocks:
        for ex in b.get("exits") or []:
            total_exits += 1
            et = ex["exittype"]
            if et not in providers:
                unmatched_exits[et] += 1
                continue
            matched_edges += 1
            r1_checked += 1
            exit_q = ex.get("quadsize")
            provider_sizes = {
                p.get("entranceQuadsize") for p in providers[et]
            }
            if exit_q is None or all(s is None for s in provider_sizes):
                r1_missing_size.append(
                    {"from": b["path"], "exittype": et, "exitQuadsize": exit_q}
                )
                continue
            if exit_q in provider_sizes:
                r1_ok += 1
            else:
                r1_mismatch.append(
                    {
                        "from": b["path"],
                        "exittype": et,
                        "exitQuadsize": exit_q,
                        "providerQuadsizes": sorted(
                            s for s in provider_sizes if s is not None
                        ),
                    }
                )

    orphans = sorted(str(x) for x in (entrance_ids - set(exit_ids)))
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
        "r1": {
            "description": (
                "R0 match AND exit.quadsize equals at least one provider entranceQuadsize"
            ),
            "checked": r1_checked,
            "quadsizeMatch": r1_ok,
            "quadsizeMismatch": r1_mismatch,
            "missingQuadsize": r1_missing_size,
            "matchRateAmongR0": (r1_ok / r1_checked) if r1_checked else None,
            "strictPassRate": (
                (r1_ok / r1_checked) if r1_checked and not r1_missing_size else None
            ),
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
    r1 = report["r1"]
    print(
        f"blocks={report['parsedOk']}/{report['blockFileCount']} "
        f"types={report['byType']} "
        f"R0={r0['matchedExits']}/{r0['totalExits']} "
        f"({(r0['matchRate'] or 0):.1%}) "
        f"R1={r1['quadsizeMatch']}/{r1['checked']} "
        f"({(r1['matchRateAmongR0'] or 0):.1%}) "
        f"mismatch={len(r1['quadsizeMismatch'])} missingSize={len(r1['missingQuadsize'])}"
    )
    if r0["exitTypesWithNoProvider"]:
        print("unmatched exit types:", ", ".join(r0["exitTypesWithNoProvider"]))

    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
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
            f"- R1 quadsize match (among R0): **{r1['quadsizeMatch']}/{r1['checked']}**"
            f" ({(r1['matchRateAmongR0'] or 0):.1%})",
            f"- R1 mismatches: **{len(r1['quadsizeMismatch'])}**",
            f"- R1 missing quadsize fields: **{len(r1['missingQuadsize'])}**",
            "",
            "## Exit types with no entrance provider",
            "",
        ]
        if r0["exitTypesWithNoProvider"]:
            for t in r0["exitTypesWithNoProvider"]:
                lines.append(f"- `{t}` (count={r0['unmatchedExits'].get(t, 0)})")
        else:
            lines.append("_None._")
        lines.extend(["", "## R1 quadsize mismatches", ""])
        if r1["quadsizeMismatch"]:
            for row in r1["quadsizeMismatch"][:30]:
                lines.append(
                    f"- `{row['from']}` → `{row['exittype']}` "
                    f"exit={row['exitQuadsize']} providers={row['providerQuadsizes']}"
                )
            if len(r1["quadsizeMismatch"]) > 30:
                lines.append(f"- … +{len(r1['quadsizeMismatch']) - 30} more")
        else:
            lines.append("_None._")
        lines.append("")
        args.summary_md.parent.mkdir(parents=True, exist_ok=True)
        args.summary_md.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"wrote {args.summary_md}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
