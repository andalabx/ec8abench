"""T923: check_labels_nokey.py refuses a tree it cannot read.

An explicitly passed --records-full-dir / --labels-dir (or positional
dir) that does not exist exits 2 naming the directory, a run that
finds zero .label.json files anywhere exits 2, and the absent default
labels tree on a fresh clone stays green via one REQUIRED-or-covered
line naming the checked records-full siblings.

Run: python3 -m unittest tests.test_check_labels_nokey_missing -v
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOL = ROOT / "tools" / "check_labels_nokey.py"
RECORDS_FULL = ROOT / "docs" / "evidence" / "records-full"


def run_tool(*args, env=None):
    import os

    e = dict(os.environ)
    e.pop("RECORDS_FULL_DIR", None)
    e.pop("LABELS_DIR", None)
    if env:
        e.update(env)
    return subprocess.run(
        [sys.executable, str(TOOL), *[str(a) for a in args]],
        capture_output=True, text=True, cwd=str(ROOT), env=e,
    )


class CheckLabelsNokeyMissingTest(unittest.TestCase):
    def test_missing_records_full_dir_exit_2(self):
        with tempfile.TemporaryDirectory() as tmp:
            missing = Path(tmp) / "nope"
            result = run_tool("--records-full-dir", missing)
            self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
            self.assertIn(str(missing), result.stderr)
            self.assertNotIn("files=0", result.stdout + result.stderr)

    def test_missing_labels_dir_exit_2(self):
        with tempfile.TemporaryDirectory() as tmp:
            missing = Path(tmp) / "nope-labels"
            result = run_tool("--labels-dir", missing)
            self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
            self.assertIn(str(missing), result.stderr)

    def test_missing_positional_dir_exit_2(self):
        with tempfile.TemporaryDirectory() as tmp:
            missing = Path(tmp) / "nope-pos"
            result = run_tool(missing)
            self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
            self.assertIn(str(missing), result.stderr)

    def test_empty_dir_exit_2(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = run_tool(tmp)
            self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
            self.assertIn("no .label.json files", result.stderr)
            self.assertNotIn("SUMMARY files=0 hits=0", result.stdout)

    def test_clean_tree_exit_0_files_11(self):
        result = run_tool()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("SUMMARY files=11 hits=0", result.stdout)
        # The absent default labels tree is named, not silently skipped.
        default_labels = ROOT / "labels" / "sentinel3" / "records"
        if not default_labels.is_dir():
            self.assertIn("REQUIRED-or-covered", result.stdout)
            self.assertIn(str(default_labels), result.stdout)
            self.assertIn("11 records-full siblings were checked instead", result.stdout)

    def test_clean_explicit_records_full_exit_0(self):
        result = run_tool("--records-full-dir", RECORDS_FULL)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("SUMMARY files=11 hits=0", result.stdout)


if __name__ == "__main__":
    unittest.main()
