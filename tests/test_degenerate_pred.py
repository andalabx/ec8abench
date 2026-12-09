"""T339: the scorer must refuse a pred file whose field values never vary.

T329 established that the input behind the stale ppocr 0/77 report was a
placeholder: one record repeated on all 20 sheets, every field UNREAD. Because
the fixture gold is near-constant, a repeated record can also look perfect, so
the guard is checked in both directions here: a constant pred file is refused,
a varied pred file still scores.

Run with either runner:

    python3 -m pytest tests/test_degenerate_pred.py -v
    python3 -m unittest tests.test_degenerate_pred -v
"""

from __future__ import annotations

import unittest

from ec8abench.scoring import FIELDS, score

GOLD_VALUES = {
    "SYN-000": (1000, 500, 10, 510),
    "SYN-001": (1100, 540, 12, 552),
    "SYN-002": (900, 450, 8, 458),
    "SYN-003": (1200, 600, 15, 615),
}


def _gold(sheet_id, values):
    return {
        "sheet_id": sheet_id,
        "status": "COMPLETE",
        "fields": {
            field: {"state": "PRESENT", "value": value}
            for field, value in zip(FIELDS, values)
        },
        "rows": [],
        "checks": {
            "rows_sum_matches_total_valid": True,
            "valid_plus_rejected_matches_cast": True,
            "cast_within_accredited": True,
        },
    }


def _pred(sheet_id, values):
    return {
        "sheet_id": sheet_id,
        "status": "COMPLETE",
        "fields": {
            field: {"state": "PRESENT", "value": value}
            for field, value in zip(FIELDS, values)
        },
        "rows": [],
    }


def _golds():
    return [_gold(sheet_id, values) for sheet_id, values in GOLD_VALUES.items()]


class DegeneratePredGuardTest(unittest.TestCase):
    def test_rejects_constant_pred_and_accepts_varied_pred(self):
        golds = _golds()

        # One record's field values copied onto every sheet. T329's placeholder
        # shape, with readable numbers instead of UNREAD states.
        constant = [_pred(sheet_id, GOLD_VALUES["SYN-000"]) for sheet_id in GOLD_VALUES]

        with self.assertRaises(ValueError) as caught:
            score(constant, golds)
        message = str(caught.exception)
        self.assertIn("degenerate prediction file", message)
        self.assertIn("all 4 sheets", message)
        self.assertIn("accredited_voters=1000", message)

        # Same sheets, one record each: the guard must not block a real pred file.
        varied = [_pred(sheet_id, values) for sheet_id, values in GOLD_VALUES.items()]

        report = score(varied, golds)

        self.assertEqual(report["meta"]["n_scored_sheets"], 4)
        self.assertEqual(report["field_exact_match"]["micro"]["correct"], 16)
        self.assertEqual(report["field_exact_match"]["micro"]["exact_match"], 1.0)

    def test_rejects_all_unread_placeholder(self):
        """The exact T329 fingerprint: every field UNREAD on every sheet."""
        golds = _golds()
        placeholder = [
            {
                "sheet_id": sheet_id,
                "status": "INCOMPLETE",
                "fields": {field: {"state": "UNREAD", "value": None} for field in FIELDS},
                "rows": [],
            }
            for sheet_id in GOLD_VALUES
        ]

        with self.assertRaises(ValueError) as caught:
            score(placeholder, golds)

        self.assertIn("T329 placeholder fingerprint", str(caught.exception))


if __name__ == "__main__":
    unittest.main()
