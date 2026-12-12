#!/usr/bin/env python3
"""Rewrite Mundusform CaptureArea .pas to apply into the selected CELL.

Mundusform emits:
  cell := createRecord(GetFile(e), 'CELL');

This patch replaces that with:
  cell := e;

so refs/navmesh land on the CELL you selected in SSEEdit (batch bake target).

Example:
  python tools/xedit/patch_pas_use_selected_cell.py path/to/UndauntedRift.pas
  # writes path/to/UndauntedRift_SelectedCell.pas
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

CREATE_RE = re.compile(
    r"cell\s*:=\s*createRecord\s*\(\s*GetFile\s*\(\s*e\s*\)\s*,\s*'CELL'\s*\)\s*;",
    re.IGNORECASE,
)
REPLACEMENT = "cell := e; // Dungeonform: apply bake into selected CELL"


def patch(text: str) -> tuple[str, int]:
    new_text, n = CREATE_RE.subn(REPLACEMENT, text, count=1)
    return new_text, n


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Patch Mundusform .pas for selected-cell apply")
    parser.add_argument("pas", type=Path, help="Path to UndauntedRift.pas (or copy)")
    parser.add_argument(
        "--out",
        type=Path,
        help="Output path (default: <name>_SelectedCell.pas beside input)",
    )
    parser.add_argument(
        "--also-edid",
        metavar="EDID",
        help="If set, rewrite SetElementEditValues(cell, 'EDID', ...) to this EditorID",
    )
    args = parser.parse_args(argv)

    if not args.pas.is_file():
        print(f"error: not found: {args.pas}", file=sys.stderr)
        return 1

    text = args.pas.read_text(encoding="utf-8", errors="replace")
    new_text, n = patch(text)
    if n == 0:
        print(
            "error: createRecord(GetFile(e), 'CELL') not found — already patched or not a Capture .pas?",
            file=sys.stderr,
        )
        return 1

    if args.also_edid:
        edid_re = re.compile(
            r"SetElementEditValues\s*\(\s*cell\s*,\s*'EDID'\s*,\s*'[^']*'\s*\)\s*;",
            re.IGNORECASE,
        )
        new_text, n_edid = edid_re.subn(
            f"SetElementEditValues(cell, 'EDID', '{args.also_edid}');",
            new_text,
            count=1,
        )
        if n_edid == 0:
            print("warning: EDID SetElementEditValues not found; skipped", file=sys.stderr)

    out = args.out
    if out is None:
        out = args.pas.with_name(args.pas.stem + "_SelectedCell.pas")

    out.write_text(new_text, encoding="utf-8")
    print(f"wrote {out} (createRecord→selected cell, replacements={n})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
