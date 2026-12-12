#!/usr/bin/env python3
"""Print one C3 verdict line per sentinel3 file (T844).

Iterates every base record (SENT3-NN.json) and every label sibling
(SENT3-NN.label.json) in the records directory and prints one line per
file with its check_c3 verdict. A file is a canonical artifact when it
is a label sibling or when a base record passes C3 on its own, because
a passing base record is itself a full label record. The eleven base
records that fail C3 for absent required blocks are non-canonical: the
passing artifact beside them is the .label.json sibling.

A label sibling is also judged stale when its rows or annotations no
longer match the cleaned rows and annotations of its current base
record, using the same row and annotation key cleaning as
tools/to_label.py in the bench repo. A schema-passing but stale label
is a canonical failure, because check_c3 alone cannot see that the
base record moved after the label was written.

Exit status is non-zero when any canonical artifact fails C3 or is
stale against its base record. Non-canonical base records do not fail
the run. The script only reads files.

Run it alone:

    make check-c3
    make check-c3 RECORDS_DIR=/path/to/records

The default records directory is docs/evidence/records-full in this
repository, so a fresh clone needs no outside path. The --records-dir
flag, the RECORDS_DIR make variable, and EC8ABENCH_RECORDS_DIR in the
environment each override that default.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

from ec8abench.admissibility import DEFAULT_SCHEMA, check_c3
from ec8abench.checks._repo import repo_default

DEFAULT_RECORDS = repo_default("docs/evidence/records-full")
SCHEMA = str(DEFAULT_SCHEMA)
ROW_KEYS = ("position", "party", "party_printed", "votes", "state", "bbox", "ink", "note")
ANNOTATION_KEYS = ("annotator_id", "pass", "started_at", "finished_at", "minutes", "tool_version")


def clean_rows(rows):
    out = []
    for row in rows or []:
        if isinstance(row, dict):
            new = {k: row[k] for k in ROW_KEYS if k in row}
            if new.get("state") != "PRESENT":
                new.pop("bbox", None)
                new.pop("ink", None)
            out.append(new)
    return out


def clean_annotations(annotations):
    out = []
    for entry in annotations or []:
        if isinstance(entry, dict):
            out.append({k: entry[k] for k in ANNOTATION_KEYS if k in entry})
    return out


def leaf_diffs(a, b, prefix=""):
    diffs = []
    if type(a) is not type(b):
        if isinstance(a, (int, float)) and isinstance(b, (int, float)):
            pass
        else:
            return [prefix or "<root>"]
    if isinstance(a, dict):
        for key in sorted(set(a) | set(b)):
            path = f"{prefix}.{key}" if prefix else key
            if key not in a or key not in b:
                diffs.append(path)
            else:
                diffs.extend(leaf_diffs(a[key], b[key], path))
    elif isinstance(a, list):
        if len(a) != len(b):
            diffs.append(f"{prefix}[len {len(a)} != {len(b)}]")
        for i, (x, y) in enumerate(zip(a, b)):
            diffs.extend(leaf_diffs(x, y, f"{prefix}[{i}]"))
    elif a != b:
        diffs.append(prefix or "<root>")
    return sorted(diffs)


def stale_detail(label, base):
    problems = []
    row_diffs = leaf_diffs(label.get("rows"), clean_rows(base.get("rows")), "rows")
    if row_diffs:
        problems.append("rows differ at " + ", ".join(row_diffs))
    ann_diffs = leaf_diffs(label.get("annotations"), clean_annotations(base.get("annotations")), "annotations")
    if ann_diffs:
        problems.append("annotations differ at " + ", ".join(ann_diffs))
    return "; ".join(problems)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--records-dir",
        default=os.environ.get("EC8ABENCH_RECORDS_DIR") or None,
        help="directory holding SENT3-NN.json records (default: committed "
             "docs/evidence/records-full in a checkout; required in an install)",
    )
    parser.add_argument("--schema", default=str(SCHEMA))
    args = parser.parse_args(argv)
    if not args.records_dir:
        if DEFAULT_RECORDS is None:
            print("check-c3: error: no --records-dir given and no committed records tree found (installed wheel); pass --records-dir DIR", file=sys.stderr)
            return 2
        args.records_dir = str(DEFAULT_RECORDS)

    records = Path(args.records_dir)
    if records.is_symlink():
        print(f"check-c3: error: records directory is a symlink, refusing to follow it: {records}", file=sys.stderr)
        return 2
    if not records.exists():
        print(f"check-c3: error: records directory does not exist: {records}", file=sys.stderr)
        return 2
    if not records.is_dir():
        print(f"check-c3: error: records directory is not a directory: {records}", file=sys.stderr)
        return 2
    try:
        records_resolved = records.resolve(strict=True)
    except OSError as exc:
        print(f"check-c3: error: cannot resolve records directory {records}: {exc}", file=sys.stderr)
        return 2

    paths = []
    for path in sorted(records.glob("*.json")):
        if path.is_symlink():
            print(f"check-c3: error: refusing to follow symlink inside records directory: {path}", file=sys.stderr)
            return 2
        try:
            resolved = path.resolve(strict=True)
        except OSError as exc:
            print(f"check-c3: error: cannot resolve {path}: {exc}", file=sys.stderr)
            return 2
        if records_resolved not in resolved.parents:
            print(f"check-c3: error: refusing to follow path outside records directory: {path} -> {resolved}", file=sys.stderr)
            return 2
        paths.append(path)
    if not paths:
        print(f"check-c3: error: no .json records found in records directory: {records}", file=sys.stderr)
        return 2
    base_count = 0
    label_count = 0
    canonical = 0
    canonical_failed = []
    for path in paths:
        is_label = path.name.endswith(".label.json")
        data = json.loads(path.read_text(encoding="utf-8"))
        result = check_c3(data, schema_path=args.schema)
        if is_label:
            label_count += 1
        else:
            base_count += 1
        is_canonical = is_label or result.passed
        stale = ""
        failed = False
        if is_label:
            stem = path.name[: -len(".label.json")]
            base_path = records / f"{stem}.json"
            if base_path.is_symlink():
                print(f"check-c3: error: refusing to follow symlink inside records directory: {base_path}", file=sys.stderr)
                return 2
            if not base_path.is_file():
                stale = f"stale: no base record {stem}.json beside it"
                failed = True
            else:
                base = json.loads(base_path.read_text(encoding="utf-8"))
                detail = stale_detail(data, base)
                if data.get("sheet_id") != stem:
                    detail = (detail + "; " if detail else "") + f"sheet_id is {data.get('sheet_id')!r}, not {stem!r}"
                if detail:
                    stale = "stale: " + detail
                    failed = True
        if not result.passed:
            failed = is_canonical
        kind = "canonical" if is_canonical else "non-canonical"
        line = f"{path.name} C3 {result.status} {kind} {result.reason}"
        if stale:
            line += f"; {stale}"
        print(line)
        if is_canonical:
            canonical += 1
            if failed:
                canonical_failed.append(path.name)

    print(
        f"SUMMARY files={len(paths)} base={base_count} labels={label_count} "
        f"canonical={canonical} canonical_failed={len(canonical_failed)}"
    )
    if canonical_failed:
        print("FAIL canonical artifacts failed: " + ", ".join(canonical_failed))
        return 1
    print(f"PASS {canonical}/{canonical} canonical artifacts pass C3")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
