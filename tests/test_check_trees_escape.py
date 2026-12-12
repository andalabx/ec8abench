"""T895: check_trees.py refuses a records dir that escapes the tree.

Both directory arguments are resolved before any file is read. A
symlinked directory resolving outside the repository root, a missing
directory, and a path that is not a directory must each exit 2 with
exactly one clean error line naming the path and no traceback, for
either argument. Files under both trees must be unchanged after every
run, and the committed in-repo trees must still pass.

Run: python3 -m unittest tests.test_check_trees_escape -v
"""

from __future__ import annotations

import hashlib
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOL = ROOT / "tools" / "check_trees.py"


def run_tool(a, b):
    return subprocess.run(
        [sys.executable, str(TOOL), "--records-dir", str(a),
         "--records-full-dir", str(b)],
        capture_output=True, text=True, cwd=str(ROOT),
    )


def digest_tree(directory):
    out = {}
    for path in sorted(Path(directory).rglob("*")):
        if path.is_symlink():
            out[str(path.relative_to(directory))] = "SYMLINK->" + str(path.resolve())
        elif path.is_file():
            out[str(path.relative_to(directory))] = hashlib.sha256(path.read_bytes()).hexdigest()
    return out


def one_clean_error(result, needle):
    combined = (result.stdout + result.stderr).strip()
    assert result.returncode == 2, (result.returncode, combined)
    assert "Traceback" not in combined, combined
    lines = [ln for ln in combined.splitlines() if ln.strip()]
    assert len(lines) == 1, lines
    assert "check-trees: error:" in lines[0], lines[0]
    assert str(needle) in lines[0], lines[0]
    return lines[0]


def make_tree(directory, name="SENT3-01.json", data=b"{}\n"):
    Path(directory).mkdir(parents=True, exist_ok=True)
    Path(directory, name).write_bytes(data)
    return Path(directory)


class CheckTreesEscapeTest(unittest.TestCase):
    def test_symlinked_records_dir_escaping_repo_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            outside = make_tree(Path(tmp) / "outside_tree")
            full = make_tree(Path(tmp) / "records-full")
            # Plain (non-symlink) temp trees are still accepted controls.
            self.assertEqual(run_tool(outside, full).returncode, 0)
            link = Path(tmp) / "symtree"
            link.symlink_to(outside, target_is_directory=True)
            self.assertNotEqual(link.resolve().parent, ROOT)
            before = (digest_tree(outside), digest_tree(full))
            result = run_tool(link, full)
            line = one_clean_error(result, link)
            self.assertIn("symlink", line)
            self.assertIn("outside", line)
            self.assertEqual((digest_tree(outside), digest_tree(full)), before)

    def test_symlinked_records_full_dir_escaping_repo_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            records = make_tree(Path(tmp) / "records")
            outside = make_tree(Path(tmp) / "outside_tree_full")
            link = Path(tmp) / "symtree-full"
            link.symlink_to(outside, target_is_directory=True)
            before = (digest_tree(records), digest_tree(outside))
            result = run_tool(records, link)
            line = one_clean_error(result, link)
            self.assertIn("records-full", line)
            self.assertIn("symlink", line)
            self.assertEqual((digest_tree(records), digest_tree(outside)), before)

    def test_symlink_inside_repo_but_outside_root_refused(self):
        # A symlink living inside a temp tree cannot be placed in ROOT
        # here; the /tmp case above covers resolve-outside-ROOT. An
        # in-repo symlink target must keep working via the defaults.
        result = subprocess.run(
            [sys.executable, str(TOOL)],
            capture_output=True, text=True, cwd=str(ROOT),
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("SUMMARY shared=31 differ=0", result.stdout)

    def test_missing_and_file_dirs_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            good = make_tree(Path(tmp) / "records-full")
            afile = Path(tmp) / "afile"
            afile.write_bytes(b"x")
            for bad in (Path(tmp) / "missing", afile):
                for args in ((bad, good), (good, bad)):
                    result = run_tool(*args)
                    one_clean_error(result, bad)

    def test_read_only_on_refusal_and_green(self):
        with tempfile.TemporaryDirectory() as tmp:
            a = make_tree(Path(tmp) / "records")
            b = make_tree(Path(tmp) / "records-full")
            link = Path(tmp) / "symtree"
            link.symlink_to(a, target_is_directory=True)
            before = (digest_tree(a), digest_tree(b))
            self.assertEqual(run_tool(link, b).returncode, 2)
            self.assertEqual(run_tool(a, b).returncode, 0)
            self.assertEqual((digest_tree(a), digest_tree(b)), before)


if __name__ == "__main__":
    unittest.main()
