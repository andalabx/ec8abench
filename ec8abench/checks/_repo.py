"""Locate a source checkout for tools whose defaults name repo trees.

Installed wheels ship no docs/evidence trees, so defaults that point at
those trees only resolve inside a checkout. ``find_repo_root`` walks up
from the current directory looking for the
committed records tree. It returns None for a plain installed wheel,
and callers then require the tree (or file) to be passed explicitly.
"""
from __future__ import annotations
from pathlib import Path

def find_repo_root():
    # CWD only: an installed wheel must not pick up a checkout merely
    # because PYTHONPATH or the import location points at one.
    starts = [Path.cwd()]
    seen = set()
    for start in starts:
        for cand in (start, *start.parents):
            if cand in seen:
                continue
            seen.add(cand)
            if (cand / "docs" / "evidence" / "records-full").is_dir() and (cand / "Makefile").is_file():
                return cand
    return None

def repo_default(rel):
    root = find_repo_root()
    return (root / rel) if root is not None else None
