"""make check-c3-full must prove C3 over records-full on its own (T877).

The Makefile target names docs/evidence/records-full explicitly, and
`make test` runs it beside check-c3. The green run over the committed
records-full tree prints the SUMMARY and PASS lines recorded in
docs/evidence/T877_CHECK_C3_FULL_CONTROLS.txt. The red control copies
records-full to a temp dir, breaks one label (removes its required
status block), and the same checker exits non-zero naming that file.

Run: python3 -m unittest tests.test_check_c3_full -v
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAKEFILE = ROOT / "Makefile"
TOOL = ROOT / "tools" / "check_c3.py"
RECORDS_FULL = ROOT / "docs" / "evidence" / "records-full"
BROKEN = "SENT3-05.label.json"


def run_tool(records_dir):
    return subprocess.run(
        [sys.executable, str(TOOL), "--records-dir", str(records_dir)],
        capture_output=True, text=True, cwd=str(ROOT),
    )


class CheckC3FullTest(unittest.TestCase):
    def test_makefile_target_explicit_and_wired_into_test(self):
        text = MAKEFILE.read_text(encoding="utf-8")
        self.assertIn("check-c3-full:", text)
        self.assertIn(
            "$(PYTHON) tools/check_c3.py --records-dir $(RECORDS_FULL_DIR)", text
        )
        self.assertIn("RECORDS_FULL_DIR ?= docs/evidence/records-full", text)
        self.assertIn("\t$(MAKE) check-c3-full\n", text)

    def test_green_committed_records_full_tree(self):
        result = run_tool(RECORDS_FULL)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn(
            "SUMMARY files=31 base=20 labels=11 canonical=20 canonical_failed=0",
            result.stdout,
        )
        self.assertIn("PASS 20/20 canonical artifacts pass C3", result.stdout)

    def test_red_broken_label_in_temp_copy_names_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "records-full"
            target.mkdir()
            for source in sorted(RECORDS_FULL.iterdir()):
                if source.is_file():
                    (target / source.name).write_bytes(source.read_bytes())
            broken = target / BROKEN
            data = json.loads(broken.read_text(encoding="utf-8"))
            data.pop("status", None)
            broken.write_text(json.dumps(data), encoding="utf-8")
            result = run_tool(target)
            self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn(f"{BROKEN} C3 FAIL canonical", result.stdout)
            self.assertIn(
                "FAIL canonical artifacts failed: SENT3-05.label.json",
                result.stdout,
            )
            self.assertIn("canonical_failed=1", result.stdout)


if __name__ == "__main__":
    unittest.main()
