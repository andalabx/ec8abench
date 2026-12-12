"""tools/check_labels_nokey.py rule 3 refuses separator-free values (T915).

The four T915 controls copy docs/evidence/records-full and replace only
SENT3-05 rows[0].note: the colon form exits 1, the whitespace form
("ground truth votes 41", no colon or equals) exits 1, prose naming the
marker without a number exits 0, and the clean tree exits 0 with
hits=0. The whitespace case is the regression fixture for T915: the
pre-patch guard exited 0 on it because every votes branch required
[:=] after the marker phrase.

Run: python3 -m unittest tests.test_check_labels_nokey_separator -v
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOL = ROOT / "tools" / "check_labels_nokey.py"
RECORDS_FULL = ROOT / "docs" / "evidence" / "records-full"
BASE = "SENT3-05.label.json"

COLON_NOTE = "party APC, votes 41, ground truth votes: 41"
WHITESPACE_NOTE = "party APC, votes 41, ground truth votes 41"
PROSE_NO_NUMBER_NOTE = "party APC, ground truth votes not shown in this cell"


def run_guard(*dirs):
    return subprocess.run(
        [sys.executable, str(TOOL), *[str(d) for d in dirs]],
        capture_output=True, text=True, cwd=str(ROOT),
    )


def copy_tree_with_note(tmp, note):
    target = Path(tmp) / "records-full"
    shutil.copytree(RECORDS_FULL, target)
    path = target / BASE
    data = json.loads(path.read_text(encoding="utf-8"))
    data["rows"][0]["note"] = note
    path.write_text(json.dumps(data), encoding="utf-8")
    return target


class CheckLabelsNokeySeparatorTest(unittest.TestCase):
    def test_colon_note_exits_1(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = run_guard(copy_tree_with_note(tmp, COLON_NOTE))
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertIn("SUMMARY files=11 hits=1", result.stdout)
            self.assertIn("rows[0].note", result.stdout)

    def test_whitespace_note_exits_1(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = run_guard(copy_tree_with_note(tmp, WHITESPACE_NOTE))
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertIn("SUMMARY files=11 hits=1", result.stdout)
            self.assertIn("rows[0].note", result.stdout)

    def test_prose_without_number_exits_0(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = run_guard(copy_tree_with_note(tmp, PROSE_NO_NUMBER_NOTE))
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("SUMMARY files=11 hits=0", result.stdout)

    def test_clean_records_full_exits_0_hits_0(self):
        result = run_guard(RECORDS_FULL)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("SUMMARY files=11 hits=0", result.stdout)


if __name__ == "__main__":
    unittest.main()
