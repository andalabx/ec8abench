"""tools/check_c4.py must catch a repeated party code and position (T871).

Loads every base record and every .label.json sibling, prints one line
per sheet plus a SUMMARY line, exits non-zero when a sheet repeats a
party code or a position, and edits nothing. The two controls are the
pre-fix SENT3-19 label (positions 12 and 13 both SDP, red) and the
corrected SENT3-19 label (position 12 PRP, green); both are built here
in temp dirs from inline rows so the test needs no machine-local path.

Run: python3 -m unittest tests.test_check_c4 -v
"""

from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOL = ROOT / "tools" / "check_c4.py"


def write_sheet(directory, name, rows):
    path = Path(directory) / name
    path.write_text(json.dumps({"sheet_id": name.split(".")[0], "rows": rows}), encoding="utf-8")
    return path


def run_tool(target):
    return subprocess.run(
        [sys.executable, str(TOOL), "--records-dir", str(target)],
        capture_output=True, text=True, cwd=str(ROOT),
    )


def digest_tree(directory):
    out = {}
    for path in sorted(Path(directory).rglob("*")):
        if path.is_file():
            out[str(path.relative_to(directory))] = hashlib.sha256(path.read_bytes()).hexdigest()
    return out


class CheckC4Test(unittest.TestCase):
    def test_red_duplicate_party_names_positions_12_and_13_both_sdp(self):
        with tempfile.TemporaryDirectory() as tmp:
            write_sheet(tmp, "SENT3-19.label.json", [
                {"position": 12, "party": "SDP"},
                {"position": 13, "party": "SDP"},
            ])
            result = run_tool(tmp)
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertIn("SENT3-19 C4 FAIL", result.stdout)
            self.assertIn("duplicate party SDP at positions 12, 13", result.stdout)
            self.assertIn("SUMMARY files=1 sheets=1 failed=1", result.stdout)

    def test_green_corrected_label_exits_zero(self):
        with tempfile.TemporaryDirectory() as tmp:
            write_sheet(tmp, "SENT3-19.label.json", [
                {"position": 12, "party": "PRP"},
                {"position": 13, "party": "SDP"},
            ])
            result = run_tool(tmp)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("SENT3-19 C4 PASS", result.stdout)
            self.assertIn("SUMMARY files=1 sheets=1 failed=0", result.stdout)

    def test_duplicate_position_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            write_sheet(tmp, "SENT3-01.json", [
                {"position": 1, "party": "APC"},
                {"position": 1, "party": "PDP"},
            ])
            result = run_tool(tmp)
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertIn("duplicate position 1", result.stdout)
            self.assertIn("SUMMARY files=1 sheets=1 failed=1", result.stdout)

    def test_every_base_and_label_file_prints_one_line_per_sheet(self):
        with tempfile.TemporaryDirectory() as tmp:
            rows = [{"position": 1, "party": "APC"}, {"position": 2, "party": "PDP"}]
            write_sheet(tmp, "SENT3-01.json", rows)
            write_sheet(tmp, "SENT3-01.label.json", rows)
            write_sheet(tmp, "SENT3-02.json", rows)
            result = run_tool(tmp)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("SENT3-01 C4 PASS files=SENT3-01.json,SENT3-01.label.json", result.stdout)
            self.assertIn("SENT3-02 C4 PASS files=SENT3-02.json", result.stdout)
            self.assertIn("SUMMARY files=3 sheets=2 failed=0", result.stdout)

    def test_blank_party_rows_do_not_collide(self):
        with tempfile.TemporaryDirectory() as tmp:
            write_sheet(tmp, "SENT3-03.json", [
                {"position": 1, "party": ""},
                {"position": 2, "party": None},
                {"position": 3},
            ])
            result = run_tool(tmp)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("SUMMARY files=1 sheets=1 failed=0", result.stdout)

    def test_read_only_over_records(self):
        with tempfile.TemporaryDirectory() as tmp:
            write_sheet(tmp, "SENT3-19.label.json", [
                {"position": 12, "party": "SDP"},
                {"position": 13, "party": "SDP"},
            ])
            before = digest_tree(tmp)
            result = run_tool(tmp)
            self.assertEqual(result.returncode, 1)
            self.assertEqual(digest_tree(tmp), before)


if __name__ == "__main__":
    unittest.main()
