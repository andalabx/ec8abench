#!/usr/bin/env python3
"""Guard docs/evidence/records and docs/evidence/records-full against drift (T874).

Compares every shared filename byte-for-byte, prints one line per file
plus a SUMMARY line, and treats LABELS.md as the single named
records-only file. Exits non-zero when a shared file differs, or when
a file appears in only one tree without being whitelisted.

Run it alone:

    make check-trees
    make check-trees RECORDS_DIR=/path/to/records RECORDS_FULL_DIR=/path/to/records-full
    python3 tools/check_trees.py --records-dir A --records-full-dir B

The defaults are docs/evidence/records and docs/evidence/records-full
in this repository. RECORDS_DIR, RECORDS_FULL_DIR, and the
--records-dir / --records-full-dir flags override them. The script
only reads files.
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_RECORDS = ROOT / "docs" / "evidence" / "records"
DEFAULT_RECORDS_FULL = ROOT / "docs" / "evidence" / "records-full"

# The single named records-only file. A file present only in records
# passes only when it is in this set; a file present only in
# records-full never passes, because no records-full-only file is
# whitelisted.
RECORDS_ONLY = {"LABELS.md"}


def filenames(directory):
    return {p.name for p in directory.iterdir() if p.is_file()}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--records-dir",
        default=os.environ.get("EC8ABENCH_RECORDS_DIR", str(DEFAULT_RECORDS)),
        help="first tree (default docs/evidence/records)",
    )
    parser.add_argument(
        "--records-full-dir",
        default=os.environ.get("EC8ABENCH_RECORDS_FULL_DIR", str(DEFAULT_RECORDS_FULL)),
        help="second tree (default docs/evidence/records-full)",
    )
    # Aliases so other spellings of the two trees also work.
    parser.add_argument("--records", dest="records_dir", default=argparse.SUPPRESS)
    parser.add_argument("--tree-a", "--dir-a", dest="records_dir", default=argparse.SUPPRESS)
    parser.add_argument("--records-full", dest="records_full_dir", default=argparse.SUPPRESS)
    parser.add_argument("--tree-b", "--dir-b", dest="records_full_dir", default=argparse.SUPPRESS)
    parser.add_argument(
        "trees",
        nargs="*",
        help="optional positional [records-dir records-full-dir]",
    )
    args = parser.parse_args(argv)

    if args.trees:
        if len(args.trees) != 2:
            parser.error("expected two positional trees: records-dir records-full-dir")
        args.records_dir, args.records_full_dir = args.trees

    records = Path(args.records_dir)
    records_full = Path(args.records_full_dir)
    for label, directory in (("records", records), ("records-full", records_full)):
        if not directory.is_dir():
            print(f"check-trees: {label} directory does not exist: {directory}")
            return 2

    a_names = filenames(records)
    b_names = filenames(records_full)
    shared = sorted(a_names & b_names)
    only_records = sorted(a_names - b_names)
    only_full = sorted(b_names - a_names)

    differ = []
    for name in shared:
        same = (records / name).read_bytes() == (records_full / name).read_bytes()
        if same:
            print(f"{name} SAME records records-full")
        else:
            print(f"{name} DIFFER records records-full")
            differ.append(name)

    unlisted = []
    for name in only_records:
        if name in RECORDS_ONLY:
            print(f"{name} ONLY records whitelisted")
        else:
            print(f"{name} ONLY records not-whitelisted")
            unlisted.append(name)
    for name in only_full:
        if name in RECORDS_ONLY:
            print(f"{name} ONLY records-full whitelisted")
        else:
            print(f"{name} ONLY records-full not-whitelisted")
            unlisted.append(name)

    print(
        f"SUMMARY shared={len(shared)} differ={len(differ)} "
        f"only_records={len(only_records)} only_records_full={len(only_full)} "
        f"unlisted={len(unlisted)}"
    )
    if differ or unlisted:
        problems = []
        if differ:
            problems.append("differ: " + ", ".join(differ))
        if unlisted:
            problems.append("only in one tree and not whitelisted: " + ", ".join(unlisted))
        print("FAIL " + "; ".join(problems))
        return 1
    print(f"PASS {len(shared)}/{len(shared)} shared files identical")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
