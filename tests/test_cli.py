"""The published contract: one command, recorded hash, non-zero on drift."""

from __future__ import annotations

import contextlib
import hashlib
import io
import json
import os
import tempfile
import unittest

from ec8abench import cli

RECORDED = "f5e8f22001e956d93fa55064b83119c25e7933d236b49d103ca84fa63ae1d2b6"


def run(argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = cli.main(argv)
    return code, out.getvalue(), err.getvalue()


class BundledScoreTest(unittest.TestCase):
    def test_score_with_no_arguments_exits_zero_and_prints_recorded_hash(self):
        code, out, _ = run(["score"])
        self.assertEqual(code, 0)
        self.assertIn(RECORDED, out)
        self.assertIn("row F1                     0.915789", out)
        self.assertIn("field exact match (micro)  61/77 = 0.792208", out)

    def test_default_command_is_score(self):
        code, out, _ = run([])
        self.assertEqual(code, 0)
        self.assertIn(RECORDED, out)

    def test_json_matches_recorded_report_bytes(self):
        code, out, _ = run(["score", "--json"])
        self.assertEqual(code, 0)
        self.assertEqual(hashlib.sha256(out.encode("utf-8")).hexdigest(), RECORDED)

    def test_out_writes_the_recorded_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "report.json")
            code, out, _ = run(["score", "--out", path, "-q"])
            self.assertEqual(code, 0)
            # -q prints only the JSON report, and it is the same bytes as the file
            self.assertEqual(hashlib.sha256(out.encode("utf-8")).hexdigest(), RECORDED)
            with open(path, "rb") as fh:
                self.assertEqual(fh.read(), out.encode("utf-8"))

    def test_verify_passes(self):
        code, out, _ = run(["verify"])
        self.assertEqual(code, 0)
        self.assertIn("ACCEPTANCE PASS", out)
        self.assertNotIn("FAIL", out)

    def test_verify_detects_drift(self):
        original = cli.RECORDED_SHA256
        try:
            cli.RECORDED_SHA256 = "0" * 64
            code, out, _ = run(["verify"])
        finally:
            cli.RECORDED_SHA256 = original
        self.assertEqual(code, 1)
        self.assertIn("ACCEPTANCE FAIL", out)


class ArgumentsTest(unittest.TestCase):
    def test_unknown_command_exits_two(self):
        code, _, err = run(["frobnicate"])
        self.assertEqual(code, 2)
        self.assertIn("unknown command", err)

    def test_gold_without_pred_exits_two(self):
        code, _, err = run(["score", "--gold", "x.jsonl"])
        self.assertEqual(code, 2)
        self.assertIn("both --gold and --pred", err)

    def test_bins_below_two_exits_two(self):
        code, _, err = run(["score", "--bins", "1"])
        self.assertEqual(code, 2)
        self.assertIn("--bins", err)

    def test_custom_pair_scores(self):
        gold = {"sheet_id": "S-1", "status": "COMPLETE",
                "fields": {"total_cast": {"value": 10, "state": "PRESENT"}},
                "rows": [{"party": "APC", "votes": 10, "state": "PRESENT"}]}
        pred = {"sheet_id": "S-1", "status": "COMPLETE",
                "fields": {"total_cast": {"value": 10, "confidence": 0.9}},
                "rows": [{"party": "APC", "votes": 10, "confidence": 0.9}],
                "checks": {"rows_sum_matches_total_valid": True,
                           "valid_plus_rejected_matches_cast": True,
                           "cast_within_accredited": True}}
        with tempfile.TemporaryDirectory() as tmp:
            g = os.path.join(tmp, "gold.jsonl")
            p = os.path.join(tmp, "pred.jsonl")
            with open(g, "w", encoding="utf-8") as fh:
                fh.write(json.dumps(gold) + "\n")
            with open(p, "w", encoding="utf-8") as fh:
                fh.write(json.dumps(pred) + "\n")
            code, out, _ = run(["score", "-g", g, "-p", p, "--json"])
        self.assertEqual(code, 0)
        report = json.loads(out)
        self.assertEqual(report["meta"]["n_scored_sheets"], 1)
        self.assertEqual(report["rows"]["f1"], 1.0)


if __name__ == "__main__":
    unittest.main()
