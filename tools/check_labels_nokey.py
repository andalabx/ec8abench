#!/usr/bin/env python3
"""Prove published label siblings carry no answer key (T882).

Walks every .label.json in docs/evidence/records-full and in
labels/sentinel3/records, prints one line per file with its key count
and any answer-key hit, and exits non-zero on either hit:

  1. a key path containing groundtruth (case-insensitive, separators
     ignored), or a gt_*/gold* key segment naming the answer key; or
  2. a row whose votes object is keyed by anything outside the seven
     allowed keys (the canonical ROW_KEYS shape), or whose own keys
     fall outside that allowed set.

Key paths are dotted paths with list indices collapsed, so a file
with fifteen rows still counts each distinct path once. The seven
allowed keys are position, party, votes, state, bbox, ink, note (see
ROW_KEYS in ec8abench/admissibility.py). A votes value that is an int
or None carries no keys and cannot trip rule 2; a votes dict, as in
groundTruthVotes, must be keyed only by allowed keys.

The default trees are docs/evidence/records-full (committed here) and
labels/sentinel3/records (the bench-repo tree this repo publishes
from). A tree that does not exist on this host is skipped with a
SKIP line, so a fresh clone still asserts everything it ships. Pass
--records-full-dir / --labels-dir, LABELS_DIR / RECORDS_FULL_DIR, or
positional dirs to override, as the red control does. The script only
reads files; it never writes to the trees.

Run it alone:

    make check-labelkeys
    python3 tools/check_labels_nokey.py
    python3 tools/check_labels_nokey.py /tmp/copy-of-records-full
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_RECORDS_FULL = ROOT / "docs" / "evidence" / "records-full"
DEFAULT_LABELS = ROOT / "labels" / "sentinel3" / "records"

# The seven allowed keys: the canonical row shape (ROW_KEYS).
ALLOWED_KEYS = frozenset(
    ("position", "party", "votes", "state", "bbox", "ink", "note")
)

# Answer-key naming, matched on any key segment of a dotted path.
# groundtruth covers groundTruthVotes, ground_truth and ground truth
# once separators and case are normalised away; gt/gold cover gt_votes,
# gtVotes, goldVotes and gold.
_GROUND_RE = re.compile(r"groundtruth", re.IGNORECASE)
_GT_RE = re.compile(r"(?:^|[._])gt(?:[._]|$)|gt(?=[A-Z_])", re.IGNORECASE)
_GOLD_RE = re.compile(r"(?:^|[._])gold", re.IGNORECASE)


def _segments(path):
    return [seg for seg in path.split(".") if seg and not seg.isdigit()]


def is_answer_key_path(path):
    """True when any segment of a dotted key path names the answer key."""
    for seg in _segments(path):
        compact = re.sub(r"[^A-Za-z0-9]", "", seg)
        if _GROUND_RE.search(compact):
            return True
        if _GT_RE.search(seg) or _GT_RE.search(compact):
            return True
        if _GOLD_RE.search(seg) or _GOLD_RE.search(compact):
            return True
    return False


def key_paths(obj, prefix=""):
    """Distinct dotted key paths in obj, list indices collapsed."""
    paths = set()
    if isinstance(obj, dict):
        for key, value in obj.items():
            path = "%s.%s" % (prefix, key) if prefix else str(key)
            paths.add(path)
            paths |= key_paths(value, path)
    elif isinstance(obj, list):
        for item in obj:
            paths |= key_paths(item, prefix)
    return paths


def row_problems(data):
    """Rule 2 hits: rows keyed outside the seven allowed keys, and
    row votes objects keyed outside the seven allowed keys."""
    problems = []
    rows = data.get("rows") if isinstance(data, dict) else None
    if not isinstance(rows, list):
        return problems
    for index, row in enumerate(rows):
        if not isinstance(row, dict):
            continue
        where = "rows[%d]" % index
        stray = sorted(set(row) - ALLOWED_KEYS)
        if stray:
            problems.append(
                "%s: keys %s outside the seven allowed keys"
                % (where, ", ".join(stray))
            )
        votes = row.get("votes")
        if isinstance(votes, dict):
            stray_votes = sorted(set(votes) - ALLOWED_KEYS)
            if stray_votes:
                problems.append(
                    "%s.votes: keys %s outside the seven allowed keys"
                    % (where, ", ".join(stray_votes))
                )
    return problems


def scan_file(path):
    """Return (key_count, hits) for one .label.json file."""
    data = json.loads(path.read_text(encoding="utf-8"))
    paths = key_paths(data)
    hits = sorted(p for p in paths if is_answer_key_path(p))
    hits.extend(row_problems(data))
    return len(paths), hits


def find_label_files(directory):
    return sorted(directory.rglob("*.label.json")) if directory.is_dir() else []


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--records-full-dir",
        default=os.environ.get(
            "RECORDS_FULL_DIR", str(DEFAULT_RECORDS_FULL)
        ),
        help="first tree (default docs/evidence/records-full)",
    )
    parser.add_argument(
        "--labels-dir",
        default=os.environ.get("LABELS_DIR", str(DEFAULT_LABELS)),
        help="second tree (default labels/sentinel3/records)",
    )
    parser.add_argument(
        "dirs",
        nargs="*",
        help="optional positional trees overriding both defaults",
    )
    args = parser.parse_args(argv)

    if args.dirs:
        trees = [Path(d) for d in args.dirs]
    else:
        trees = [Path(args.records_full_dir), Path(args.labels_dir)]

    files = 0
    hits_total = 0
    for tree in trees:
        if not tree.is_dir():
            print("SKIP %s (no such directory)" % tree)
            continue
        for path in find_label_files(tree):
            files += 1
            try:
                count, hits = scan_file(path)
            except (OSError, ValueError) as exc:
                hits_total += 1
                print("%s keys=unreadable HIT unreadable: %s" % (path, exc))
                continue
            hits_total += len(hits)
            if hits:
                print(
                    "%s keys=%d HIT %s"
                    % (path, count, "; ".join(hits))
                )
            else:
                print("%s keys=%d OK" % (path, count))

    print("SUMMARY files=%d hits=%d" % (files, hits_total))
    return 1 if hits_total else 0


if __name__ == "__main__":
    sys.exit(main())
