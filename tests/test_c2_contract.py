"""The C2 record contract, as a test.

C2 is the admissibility condition "values transcribed by a human from that
image". T426 turns it into a schema contract with six required items:

    annotations[].annotator_id
    annotations[].pass             1 or 2
    annotations[].started_at       date-time string
    annotations[].finished_at      date-time string
    annotations[].tool_version     string
    rows[].bbox                    present on every transcribed (PRESENT) row

Both directions are proved here. A complete synthetic record passes the
published JSON Schema, the executable validator and ``check_c2``. Each of the
six items is then omitted in turn, and that omission must fail C2 with the
missing field named in the reason, fail the executable validator, and fail the
published schema.

The point of the schema test is that the contract lives in the artifact a
reader can audit, not only in the checker's code: a record cannot be
schema-valid and C2-fail on any of the six, and a record cannot be stripped of
any of the six and stay schema-valid.

Run: python3 -m unittest tests.test_c2_contract -v
"""

from __future__ import annotations

import copy
import json
import os
import unittest

TESTED_ANNOTATION_KEYS = ("annotator_id", "pass", "started_at", "finished_at", "tool_version")

HERE = os.path.dirname(os.path.abspath(__file__))
SCHEMA = os.path.join(HERE, "..", "schema", "sheet_label.schema.json")

from ec8abench.admissibility import check_c2  # noqa: E402
from ec8abench.schema import validate_label  # noqa: E402

try:
    import jsonschema
except ImportError:  # pragma: no cover
    jsonschema = None


def complete_record():
    """A complete, single-pass synthetic record that satisfies C2.

    Invented sheet, invented sha256, invented annotator. It exists to state the
    contract, not to describe a real polling unit.
    """
    return {
        "label_version": "1.0.0",
        "sheet_id": "SYN-C2-0001",
        "created_at": "2026-12-09T00:00:00Z",
        "image": {
            "sha256": "0" * 63 + "1",
            "width": 1600,
            "height": 2200,
            "source_id": "S5",
        },
        "context": {
            "election": "synthetic",
            "state": "Synthetic",
            "pu_code": "00/00/00/000",
            "form_code": "EC8A",
            "form_era": "E3_mock_training",
            "party_count_observed": 2,
        },
        "quality": {"band": "sharp"},
        "fields": {
            "accredited_voters": {"value": 412, "state": "PRESENT", "bbox": [100, 200, 80, 30]},
            "total_valid": {"value": 398, "state": "PRESENT", "bbox": [100, 300, 80, 30]},
            "rejected": {"value": 6, "state": "PRESENT", "bbox": [100, 400, 80, 30]},
            "total_cast": {"value": 404, "state": "PRESENT", "bbox": [100, 500, 80, 30]},
        },
        "rows": [
            {"position": 1, "party": "APC", "votes": 201, "state": "PRESENT", "bbox": [300, 600, 90, 28], "ink": "hand", "note": "synthetic fixture: figure read from the page"},
            {"position": 2, "party": "PDP", "votes": 197, "state": "PRESENT", "bbox": [300, 640, 90, 28], "ink": "hand", "note": "synthetic fixture: figure read from the page"},
        ],
        "checks": {
            "rows_sum_matches_total_valid": True,
            "valid_plus_rejected_matches_cast": True,
            "cast_within_accredited": True,
        },
        "status": "COMPLETE",
        "annotations": [
            {
                "annotator_id": "ann-syn-01",
                "pass": 1,
                "started_at": "2026-12-09T00:00:00Z",
                "finished_at": "2026-12-09T00:07:00Z",
                "minutes": 7,
                "tool_version": "labeltool-0.1.0",
            }
        ],
    }


def published_schema_errors(record):
    with open(SCHEMA, encoding="utf-8") as fh:
        schema = json.load(fh)
    validator = jsonschema.Draft202012Validator(schema)
    return sorted(validator.iter_errors(record), key=lambda err: list(err.path))


class C2ContractTest(unittest.TestCase):
    def setUp(self):
        if jsonschema is None:  # pragma: no cover
            self.skipTest("jsonschema is not installed")
        self.record = complete_record()

    # -- direction 1: the complete record passes -------------------------------

    def test_complete_record_passes_schema_and_c2(self):
        self.assertEqual(published_schema_errors(self.record), [])
        self.assertEqual(validate_label(self.record), [])
        result = check_c2(self.record)
        self.assertTrue(result.passed, result.reason)
        # four fields plus two rows, every one boxed
        self.assertIn("6 of 6 transcribed values carry a bbox", result.reason)

    def test_schema_file_declares_the_six_required_items(self):
        with open(SCHEMA, encoding="utf-8") as fh:
            schema = json.load(fh)
        required = schema["properties"]["annotations"]["items"]["required"]
        for key in TESTED_ANNOTATION_KEYS:
            self.assertIn(key, required, "annotations.required is missing %s" % key)
        row_item = schema["properties"]["rows"]["items"]
        then_clauses = [clause.get("then", {}) for clause in row_item.get("allOf", [])]
        self.assertTrue(
            any("bbox" in (clause.get("required") or []) for clause in then_clauses),
            "rows.items has no conditional bbox requirement: %r" % (row_item.get("allOf"),),
        )

    # -- direction 2: six separate failures, one per omitted field -------------

    def test_each_omitted_field_fails_c2_and_names_it(self):
        self.assert_all_six_cases()

    def assert_all_six_cases(self):
        cases = [
            ("annotator_id", lambda r: r["annotations"][0].pop("annotator_id"), ["annotations", 0]),
            ("pass", lambda r: r["annotations"][0].pop("pass"), ["annotations", 0]),
            ("started_at", lambda r: r["annotations"][0].pop("started_at"), ["annotations", 0]),
            ("finished_at", lambda r: r["annotations"][0].pop("finished_at"), ["annotations", 0]),
            ("tool_version", lambda r: r["annotations"][0].pop("tool_version"), ["annotations", 0]),
            ("bbox", lambda r: r["rows"][0].pop("bbox"), ["rows", 0]),
        ]
        self.assertEqual(len(cases), 6)
        for expected_name, omit, where in cases:
            self.assert_omitted_fails(expected_name, omit, where)

    def assert_omitted_fails(self, expected_name, omit, where):
        with self.subTest(omitted=expected_name, at="/".join(str(p) for p in where)):
            record = copy.deepcopy(self.record)
            omit(record)

            c2 = check_c2(record)
            self.assertFalse(c2.passed, "%s: C2 passed without it" % expected_name)
            self.assertIn(expected_name, c2.reason,
                          "%s: C2 reason does not name it: %s" % (expected_name, c2.reason))

            executable = validate_label(record)
            self.assertTrue(executable, "%s: executable validator passed without it" % expected_name)
            self.assertTrue(any(expected_name in e for e in executable),
                            "%s: executable errors do not name it: %r" % (expected_name, executable))

            schema_errors = published_schema_errors(record)
            self.assertTrue(schema_errors, "%s: published schema passed without it" % expected_name)
            at_the_spot = [e for e in schema_errors
                           if list(e.path) == where and expected_name in e.message]
            self.assertTrue(at_the_spot,
                            "%s: no schema error at %r names it: %r"
                            % (expected_name, where,
                               [(list(e.path), e.message) for e in schema_errors]))

    def test_omitted_annotator_id_fails_c2(self):
        self.assert_omitted_fails("annotator_id",
                                  lambda r: r["annotations"][0].pop("annotator_id"),
                                  ["annotations", 0])

    def test_omitted_pass_fails_c2(self):
        self.assert_omitted_fails("pass", lambda r: r["annotations"][0].pop("pass"),
                                  ["annotations", 0])

    def test_omitted_started_at_fails_c2(self):
        self.assert_omitted_fails("started_at", lambda r: r["annotations"][0].pop("started_at"),
                                  ["annotations", 0])

    def test_omitted_finished_at_fails_c2(self):
        self.assert_omitted_fails("finished_at", lambda r: r["annotations"][0].pop("finished_at"),
                                  ["annotations", 0])

    def test_omitted_tool_version_fails_c2(self):
        self.assert_omitted_fails("tool_version", lambda r: r["annotations"][0].pop("tool_version"),
                                  ["annotations", 0])

    def test_omitted_row_bbox_fails_c2(self):
        self.assert_omitted_fails("bbox", lambda r: r["rows"][0].pop("bbox"), ["rows", 0])

    def test_complete_record_with_second_pass_also_passes(self):
        """A two-pass record is the real target; the contract is per pass."""
        record = complete_record()
        second = copy.deepcopy(record["annotations"][0])
        second["annotator_id"] = "ann-syn-02"
        second["pass"] = 2
        second["started_at"] = "2026-12-09T01:00:00Z"
        second["finished_at"] = "2026-12-09T01:07:00Z"
        record["annotations"].append(second)
        record["double_annotated"] = True
        record["adjudication"] = {"required": True, "adjudicator_id": "adj-syn-01",
                                 "decided_at": "2026-12-09T02:00:00Z", "final_source": "adjudicated",
                                 "disagreements": []}
        self.assertEqual(published_schema_errors(record), [])
        self.assertEqual(validate_label(record), [])
        self.assertTrue(check_c2(record).passed, check_c2(record).reason)


if __name__ == "__main__":
    unittest.main(verbosity=2)
