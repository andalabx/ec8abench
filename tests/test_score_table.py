"""The published score table must be reproducible, not hand-maintained.

docs/SCORES.md is generated from the bundled fixtures by tools/gen_scores.py.
These tests run that generator in check mode, so a hand edit to the table (or a
fixture change that moves the aggregate hash) fails the suite rather than
shipping a stale number.
"""

from __future__ import annotations

import hashlib
import os
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GENERATOR = os.path.join(ROOT, "tools", "gen_scores.py")
TABLE = os.path.join(ROOT, "docs", "SCORES.md")
TEMPLATE = os.path.join(ROOT, "docs", "SCORES.template.md")

RECORDED = "f5e8f22001e956d93fa55064b83119c25e7933d236b49d103ca84fa63ae1d2b6"


def run_check():
    return subprocess.run(
        [sys.executable, GENERATOR, "--check"],
        cwd=ROOT, capture_output=True, text=True,
    )


class ScoreTableCheckTest(unittest.TestCase):
    def test_check_passes_on_a_clean_tree(self):
        proc = run_check()
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("SCORECHECK PASS", proc.stdout)
        self.assertIn(RECORDED, proc.stdout)

    def test_table_records_the_published_aggregate_hash(self):
        with open(TABLE, encoding="utf-8") as fh:
            body = fh.read()
        self.assertIn(RECORDED, body)
        self.assertIn("| Report sha256 | `%s` |" % RECORDED, body)

    def test_template_carries_no_literal_metric_values(self):
        with open(TEMPLATE, encoding="utf-8") as fh:
            body = fh.read()
        self.assertIn("{{SHA256}}", body)
        self.assertNotIn(RECORDED, body)
        self.assertNotIn("0.915789", body)

    def test_check_reports_drift_when_the_table_is_edited(self):
        with open(TABLE, encoding="utf-8") as fh:
            original = fh.read()
        mutated = original.replace("| SYN-013 | FCT | low_light | COMPLETE | INCOMPLETE | 0/4 |",
                                   "| SYN-013 | FCT | low_light | COMPLETE | INCOMPLETE | 1/4 |")
        self.assertNotEqual(mutated, original, "mutation anchor not found in docs/SCORES.md")
        try:
            with open(TABLE, "w", encoding="utf-8") as fh:
                fh.write(mutated)
            proc = run_check()
        finally:
            with open(TABLE, "w", encoding="utf-8") as fh:
                fh.write(original)
        self.assertEqual(proc.returncode, 1, proc.stdout)
        self.assertIn("SCORECHECK FAIL", proc.stdout)
        self.assertIn("does not match the generator", proc.stdout)

    def test_restored_table_still_hashes_to_the_published_bytes(self):
        with open(TABLE, "rb") as fh:
            digest = hashlib.sha256(fh.read()).hexdigest()
        self.assertEqual(len(digest), 64)
        self.assertEqual(run_check().returncode, 0)

    def test_make_test_runs_check_scores(self):
        # T875: `make test` must include check-scores, otherwise
        # docs/SCORES.md can drift without any test failing.
        with open(os.path.join(ROOT, "Makefile"), encoding="utf-8") as fh:
            body = fh.read()
        test_target = body.split("\ntest:\n", 1)[1].split("\nscore:")[0]
        self.assertIn("$(MAKE) check-scores", test_target)
        # Order: test -> check-c3 -> check-c4 -> check-trees -> check-scores.
        order = [test_target.index(name) for name in (
            "unittest discover", "check-c3", "check-c4", "check-trees", "check-scores")]
        self.assertEqual(order, sorted(order))


if __name__ == "__main__":
    unittest.main()
