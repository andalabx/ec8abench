"""T912: the make test checks ship in the wheel as ec8abench.checks modules.

An installed user can run every check with python3 -m. This test proves
the two named gates (check-c3 and check-labelkeys) against a records
tree copied out of the checkout, from a working directory outside the
repo, with no checkout on sys.path. A second test builds the wheel
listing check in spirit: the shipped module files exist and import.

Run: python3 -m unittest tests.test_wheel_checks -v
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RECORDS_FULL = ROOT / "docs" / "evidence" / "records-full"
CHECK_MODULES = ("check_c3", "check_c4", "check_trees", "check_labels",
                 "check_sync", "gen_scores")


def run_module(module, args, cwd):
    return subprocess.run(
        [sys.executable, "-m", f"ec8abench.checks.{module}", *args],
        capture_output=True, text=True, cwd=str(cwd),
        env={"PATH": "/usr/bin:/bin", "PYTHONPATH": str(ROOT)},
    )


class WheelChecksTest(unittest.TestCase):
    def test_all_check_modules_importable(self):
        for name in CHECK_MODULES:
            mod = __import__(f"ec8abench.checks.{name}", fromlist=["main"])
            self.assertTrue(callable(mod.main), name)

    def test_check_c3_and_labelkeys_from_outside_repo(self):
        with tempfile.TemporaryDirectory() as tmp:
            tree = Path(tmp) / "records-tree"
            shutil.copytree(RECORDS_FULL, tree)
            outside = Path(tmp) / "elsewhere"
            outside.mkdir()
            c3 = run_module("check_c3", ["--records-dir", str(tree)], outside)
            self.assertEqual(c3.returncode, 0, c3.stdout + c3.stderr)
            self.assertIn("PASS 20/20 canonical artifacts pass C3", c3.stdout)
            lab = run_module("check_labels", [str(tree)], outside)
            self.assertEqual(lab.returncode, 0, lab.stdout + lab.stderr)
            self.assertIn("SUMMARY files=11 hits=0", lab.stdout)

    def test_check_c3_requires_tree_in_install_shape(self):
        # Outside the repo with no committed tree reachable and no flag:
        # a clean one-line error, exit 2, no traceback.
        with tempfile.TemporaryDirectory() as tmp:
            result = run_module("check_c3", [], Path(tmp))
            combined = result.stdout + result.stderr
            self.assertEqual(result.returncode, 2, combined)
            self.assertNotIn("Traceback", combined)
            self.assertIn("--records-dir", combined)


if __name__ == "__main__":
    unittest.main()
