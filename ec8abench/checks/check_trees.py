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

Both directory arguments are resolved before any file is read (T895,
the T879 guard). A directory that is a symlink resolving outside the
repository root, a missing directory, or a path that is not a
directory is refused with one clean error line and exit 2, with no
traceback. A plain (non-symlink) directory outside the repository is
still accepted, so temp-tree fixtures keep working.
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

from ec8abench.checks._repo import find_repo_root, repo_default

ROOT = find_repo_root()
DEFAULT_RECORDS = repo_default("docs/evidence/records")
DEFAULT_RECORDS_FULL = repo_default("docs/evidence/records-full")

# The single named records-only file. A file present only in records
# passes only when it is in this set; a file present only in
# records-full never passes, because no records-full-only file is
# whitelisted.
RECORDS_ONLY = {"LABELS.md"}


def filenames(directory):
    return {p.name for p in directory.iterdir() if p.is_file()}


def _within(path, root):
    return path == root or root in path.parents


def validate_directory(label, directory):
    """Return an error line if directory must be refused, else None.

    Refusal (T895/T879): a symlink (the directory itself or any
    component of its absolute path) resolving outside the repository
    root, a missing path, or a path that is not a directory.
    """
    absolute = Path(os.path.abspath(directory))
    has_symlink = any(p.is_symlink() for p in (absolute, *absolute.parents))
    if has_symlink:
        try:
            resolved = absolute.resolve(strict=False)
        except OSError as exc:
            return f"check-trees: error: {label} directory cannot be resolved: {directory}: {exc}"
        if ROOT is None:
            return (
                f"check-trees: error: {label} directory is a symlink "
                f"resolving outside the repository: {directory} -> {resolved}"
            )
        if not _within(resolved, ROOT):
            return (
                f"check-trees: error: {label} directory is a symlink "
                f"resolving outside the repository: {directory} -> {resolved}"
            )
    if not absolute.exists():
        return f"check-trees: error: {label} directory does not exist: {directory}"
    if not absolute.is_dir():
        return f"check-trees: error: {label} directory is not a directory: {directory}"
    return None


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--records-dir",
        default=os.environ.get("EC8ABENCH_RECORDS_DIR") or None,
        help="first tree (default docs/evidence/records)",
    )
    parser.add_argument(
        "--records-full-dir",
        default=os.environ.get("EC8ABENCH_RECORDS_FULL_DIR") or None,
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

    if not args.trees:
        if not args.records_dir and DEFAULT_RECORDS is not None:
            args.records_dir = str(DEFAULT_RECORDS)
        if not args.records_full_dir and DEFAULT_RECORDS_FULL is not None:
            args.records_full_dir = str(DEFAULT_RECORDS_FULL)
        if not args.records_dir or not args.records_full_dir:
            print("check-trees: error: both trees are required in an installed wheel; pass --records-dir A --records-full-dir B", file=sys.stderr)
            return 2
    if args.trees:
        if len(args.trees) != 2:
            parser.error("expected two positional trees: records-dir records-full-dir")
        args.records_dir, args.records_full_dir = args.trees

    records = Path(args.records_dir)
    records_full = Path(args.records_full_dir)
    for label, directory in (("records", records), ("records-full", records_full)):
        error = validate_directory(label, directory)
        if error is not None:
            print(error, file=sys.stderr)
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
