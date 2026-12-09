"""Tests for the label contract.

The JSON Schema file is the published contract; ec8abench.schema is the
executable subset. These tests check that the example label passes and that the
rules a schema cannot express are actually enforced.

Run: python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import copy
import json
import os
import unittest

from ec8abench.schema import LabelError, assert_valid, validate_label

HERE = os.path.dirname(os.path.abspath(__file__))
EXAMPLE = os.path.join(HERE, "..", "docs", "examples", "example_label.json")
SCHEMA = os.path.join(HERE, "..", "schema", "sheet_label.schema.json")


def load_example():
    with open(EXAMPLE, encoding="utf-8") as fh:
        return json.load(fh)


class SchemaTest(unittest.TestCase):
    def test_example_is_valid(self):
        self.assertEqual(validate_label(load_example()), [])

    def test_schema_file_parses_and_has_defs(self):
        with open(SCHEMA, encoding="utf-8") as fh:
            schema = json.load(fh)
        self.assertEqual(schema["$schema"], "https://json-schema.org/draft/2020-12/schema")
        self.assertIn("bbox", schema["$defs"])

    def test_present_without_bbox_fails(self):
        label = load_example()
        del label["fields"]["rejected"]["bbox"]
        self.assertTrue(any("bbox" in e for e in validate_label(label)))

    def test_complete_with_unread_fails(self):
        label = load_example()
        label["fields"]["total_cast"] = {"value": None, "state": "UNREAD"}
        self.assertTrue(any("COMPLETE" in e for e in validate_label(label)))

    def test_incomplete_requires_null_checks(self):
        label = load_example()
        label["fields"]["total_cast"] = {"value": None, "state": "UNREAD"}
        label["status"] = "INCOMPLETE"
        label["checks"] = {
            "rows_sum_matches_total_valid": True,
            "valid_plus_rejected_matches_cast": True,
            "cast_within_accredited": True,
        }
        self.assertTrue(any("INCOMPLETE" in e for e in validate_label(label)))

    def test_arithmetic_fail_without_false_check_fails(self):
        label = load_example()
        label["status"] = "ARITHMETIC_FAIL"
        self.assertTrue(any("ARITHMETIC_FAIL" in e for e in validate_label(label)))

    def test_conflict_needs_words(self):
        label = load_example()
        label["fields"]["rejected"] = {"value": None, "state": "CONFLICT", "bbox": [1, 2, 3, 4]}
        self.assertTrue(any("value_words" in e for e in validate_label(label)))

    def test_double_annotation_needs_two_distinct_annotators(self):
        label = load_example()
        label["annotations"][1]["annotator_id"] = label["annotations"][0]["annotator_id"]
        self.assertTrue(any("distinct" in e for e in validate_label(label)))

    def test_adjudicator_cannot_be_an_annotator(self):
        label = load_example()
        label["adjudication"]["adjudicator_id"] = label["annotations"][0]["annotator_id"]
        self.assertTrue(any("adjudicator" in e for e in validate_label(label)))

    def test_unknown_band_fails(self):
        label = load_example()
        label["quality"]["band"] = "slightly fuzzy"
        self.assertTrue(any("band" in e for e in validate_label(label)))

    def test_assert_valid_raises(self):
        label = copy.deepcopy(load_example())
        label["status"] = "INCOMPLETE"
        with self.assertRaises(LabelError):
            assert_valid(label)


if __name__ == "__main__":
    unittest.main()
