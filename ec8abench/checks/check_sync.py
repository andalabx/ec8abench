"""Verify the 31 pinned record hashes in one or two records trees (T912).

Python port of tools/check_sync_hashes.sh, which stays the repo form.
Reads the T862 manifest rows (``| n | path | sha256 | size | family |``),
hashes ``<tree>/<basename>`` for each row, and prints one OK or DIFF line
per file plus a checked summary. Exit 1 on any mismatch, 2 on a bad
invocation, a symlink, a missing tree, or a manifest with no 31 rows.

In a checkout the defaults are the committed manifest and both trees.
In an installed wheel pass --manifest FILE and --records-dir DIR (one
tree) or --records-dir A --records-full-dir B (two trees).

    python3 -m ec8abench.checks.check_sync --manifest M --records-dir T
"""
from __future__ import annotations
import argparse, hashlib, re, sys
from pathlib import Path
from ec8abench.checks._repo import repo_default

def _err(msg):
    print(f"check-sync-hashes: error: {msg}", file=sys.stderr)

def parse_manifest(path):
    rows = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if not line.lstrip().startswith("|"):
            continue
        cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
        if len(cells) < 3 or not cells[0].isdigit():
            continue
        if not cells[1].startswith("docs/evidence/records/"):
            continue
        rows.append((cells[1], cells[2]))
    return rows

def validate_tree(tree):
    tree = Path(tree)
    if tree.is_symlink():
        _err(f"records directory is a symlink, refusing to follow it: {tree}"); return 2
    if not tree.exists():
        _err(f"records directory does not exist: {tree}"); return 2
    if not tree.is_dir():
        _err(f"records directory is not a directory: {tree}"); return 2
    jsons = [p for p in tree.glob("*.json")]
    if not jsons:
        _err(f"no .json records found in records directory: {tree}"); return 2
    for p in jsons:
        if p.is_symlink():
            _err(f"refusing to follow symlink inside records directory: {p}"); return 2
    return 0

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--manifest", default=None, help="T862 manifest file (default: committed manifest in a checkout)")
    p.add_argument("--records-dir", default=None, help="single records tree")
    p.add_argument("--records-full-dir", default=None, help="second records tree (with --records-dir)")
    p.add_argument("repo", nargs="?", default=None, help="checkout root (legacy positional form)")
    args = p.parse_args(argv)
    trees = []
    if args.repo:
        base = Path(args.repo)
        trees = [base / "docs" / "evidence" / "records", base / "docs" / "evidence" / "records-full"]
        if not args.manifest:
            args.manifest = str(base / "docs" / "evidence" / "T862_SHA_MANIFEST.md")
    if args.records_dir:
        trees = [Path(args.records_dir)]
        if args.records_full_dir:
            trees.append(Path(args.records_full_dir))
    if not trees:
        a, b = repo_default("docs/evidence/records"), repo_default("docs/evidence/records-full")
        if a and b:
            trees = [a, b]
    if not args.manifest:
        m = repo_default("docs/evidence/T862_SHA_MANIFEST.md")
        args.manifest = str(m) if m else None
    if not trees or not args.manifest:
        _err("pass --manifest FILE and --records-dir DIR (installed wheel), or run inside a checkout"); return 2
    for t in trees:
        rc = validate_tree(t)
        if rc: return rc
    manifest = Path(args.manifest)
    if manifest.is_symlink() or not manifest.is_file():
        _err(f"manifest not found: {manifest}"); return 2
    rows = parse_manifest(manifest)
    fail = 0; checked_files = 0
    for path, sha in rows:
        for tree in trees:
            f = tree / Path(path).name
            label = f"docs/evidence/{tree.name}/{Path(path).name}" if tree.name in ("records", "records-full") else f"{tree}/{Path(path).name}"
            if f.is_symlink():
                _err(f"refusing to follow symlink inside records directory: {f}"); return 2
            got = hashlib.sha256(f.read_bytes()).hexdigest() if f.is_file() else "missing"
            checked_files += 1
            if got == sha:
                print(f"OK {label} sha256={sha}")
            else:
                print(f"DIFF {label} got={got} want={sha}", file=sys.stderr); fail = 1
    print(f"checked={len(rows)} files={checked_files} failures={fail}")
    if len(rows) != 31:
        _err(f"expected 31 manifest rows, checked {len(rows)}"); return 1
    if fail: return 1
    print("RESULT PASS all 31 files match their pinned sha256 in both trees" if len(trees) > 1 else "RESULT PASS all 31 files match their pinned sha256")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
