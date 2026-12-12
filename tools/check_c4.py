#!/usr/bin/env python3
"""Print one C4 duplicate-party/position verdict line per sheet (T871).

Loads every base record (SENT3-NN.json) and every label sibling
(SENT3-NN.label.json) in the records directory, groups files by sheet,
and prints one line per sheet. A sheet fails when two rows share a
party code or repeat a position. Blank party values are ignored, so
empty rows never collide with each other.

Exit status is non-zero when any sheet repeats a party code or a
position, and zero only when every sheet is clean. The script only
reads files; it never writes to the records directory.

The default records directory is the committed tree
(docs/evidence/records in this repository), so `make check-c4` works
on a clean clone with no machine-local bench path. Pass
--records-dir (or a single .json file) to check another directory,
for example the pre-fix label in a records-full evidence copy.

Run it alone:

    make check-c4
    make check-c4 RECORDS_DIR=/path/to/records
    python3 tools/check_c4.py --records-dir /path/to/SENT3-19.label.json
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_RECORDS = ROOT / "docs" / "evidence" / "records"


def sheet_id_for(path, data):
    sheet_id = data.get("sheet_id") if isinstance(data, dict) else None
    if sheet_id:
        return str(sheet_id)
    name = path.name
    if name.endswith(".label.json"):
        return name[: -len(".label.json")]
    return path.stem


def party_of(row):
    party = row.get("party") or row.get("party_printed")
    if party is None:
        return None
    party = str(party).strip().upper()
    return party or None


def duplicates(values):
    """Map each repeated value to the positions where it occurs."""
    seen = defaultdict(list)
    for value, position in values:
        seen[value].append(position)
    return {value: positions for value, positions in sorted(seen.items(), key=lambda item: str(item[0])) if len(positions) > 1}


def sheet_problems(data):
    rows = data.get("rows") if isinstance(data, dict) else None
    if not isinstance(rows, list):
        return [], {}, 0
    party_rows = []
    position_rows = []
    for row in rows:
        if not isinstance(row, dict):
            continue
        position = row.get("position")
        party = party_of(row)
        if party is not None:
            party_rows.append((party, position))
        if position is not None:
            position_rows.append((position, position))
    return [], duplicates(party_rows), duplicates(position_rows)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--records-dir",
        default=os.environ.get("EC8ABENCH_RECORDS_DIR", str(DEFAULT_RECORDS)),
        help="directory holding SENT3-NN.json records and .label.json siblings, "
        "or a single .json file (default: committed docs/evidence/records)",
    )
    args = parser.parse_args(argv)

    target = Path(args.records_dir)
    if target.is_file():
        paths = [target]
    elif target.is_dir():
        paths = sorted(target.glob("*.json"))
        # The committed LABELS.md sibling and any non-record JSON are
        # still counted as files only when they look like records; in
        # practice the records directories holding SENT3 files contain
        # no other .json, so globbing *.json is the record set.
    else:
        print(f"check-c4: records path does not exist: {target}")
        print("check-c4: pass RECORDS_DIR=<path> or set EC8ABENCH_RECORDS_DIR")
        return 2

    sheets = {}
    for path in paths:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:  # keep one line per sheet even on bad JSON
            sheet = sheet_id_for(path, {})
            entry = sheets.setdefault(sheet, {"files": [], "problems": [], "rows": 0})
            entry["files"].append(path.name)
            entry["problems"].append(f"unreadable JSON ({exc})")
            continue
        sheet = sheet_id_for(path, data)
        entry = sheets.setdefault(sheet, {"files": [], "problems": [], "rows": 0})
        entry["files"].append(path.name)
        _, dup_parties, dup_positions = sheet_problems(data)
        if isinstance(data.get("rows"), list):
            entry["rows"] += len(data["rows"])
        for party, positions in dup_parties.items():
            where = ", ".join(str(p) for p in positions)
            entry["problems"].append(
                f"duplicate party {party} at positions {where} ({path.name})"
            )
        for position, positions in dup_positions.items():
            entry["problems"].append(
                f"duplicate position {position} ({path.name})"
            )

    failed_sheets = []
    for sheet in sorted(sheets):
        entry = sheets[sheet]
        files = ",".join(entry["files"])
        if entry["problems"]:
            failed_sheets.append(sheet)
            print(f"{sheet} C4 FAIL files={files} " + "; ".join(entry["problems"]))
        else:
            print(f"{sheet} C4 PASS files={files} rows={entry['rows']}")

    print(
        f"SUMMARY files={len(paths)} sheets={len(sheets)} "
        f"failed={len(failed_sheets)}"
    )
    if failed_sheets:
        print("FAIL sheets failed: " + ", ".join(failed_sheets))
        return 1
    print(f"PASS {len(sheets)}/{len(sheets)} sheets clean")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
