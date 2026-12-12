"""T896: the C3 schema must load from the installed package, not the checkout.

The published schema used to live only at the repository root
(``schema/sheet_label.schema.json``), so ``check_c3`` from an installed
wheel raised ``FileNotFoundError``. It now ships inside the package
(``ec8abench/schema/sheet_label.schema.json``) and ``DEFAULT_SCHEMA``
resolves through ``importlib.resources`` with the source-tree path as a
fallback. These tests pin that: the bundled schema loads, it matches the
repository copy byte for byte when one is present, and ``check_c3`` over
SENT3-01 returns the same verdict bundled and repo-resolved.
"""

from __future__ import annotations

import json
import os
import unittest
from importlib import resources
from pathlib import Path

from ec8abench.admissibility import DEFAULT_SCHEMA, check_c3

HERE = Path(__file__).resolve().parent
REPO_SCHEMA = HERE.parent / "schema" / "sheet_label.schema.json"
SENT3_01 = HERE.parent / "docs" / "evidence" / "records-full" / "SENT3-01.json"


class WheelSchemaTest(unittest.TestCase):
    def test_default_schema_exists_and_parses(self):
        self.assertTrue(Path(DEFAULT_SCHEMA).is_file(), "DEFAULT_SCHEMA not found: %s" % DEFAULT_SCHEMA)
        with open(DEFAULT_SCHEMA, encoding="utf-8") as fh:
            schema = json.load(fh)
        self.assertEqual(schema["$schema"], "https://json-schema.org/draft/2020-12/schema")
        self.assertIn("bbox", schema["$defs"])

    def test_packaged_schema_loads_via_importlib_resources(self):
        bundled = resources.files("ec8abench") / "schema" / "sheet_label.schema.json"
        self.assertTrue(bundled.is_file(), "packaged schema missing: %s" % bundled)
        schema = json.loads(bundled.read_text(encoding="utf-8"))
        self.assertIn("bbox", schema["$defs"])

    def test_packaged_schema_matches_repo_schema(self):
        if not REPO_SCHEMA.is_file():
            self.skipTest("no source-tree schema in this install")
        self.assertEqual(
            Path(DEFAULT_SCHEMA).read_bytes(),
            REPO_SCHEMA.read_bytes(),
            "bundled schema drifted from schema/sheet_label.schema.json",
        )

    def test_check_c3_sent3_01_matches_repo_verdict(self):
        if not SENT3_01.is_file():
            self.skipTest("SENT3-01 record not present in this install")
        record = json.loads(SENT3_01.read_text(encoding="utf-8"))
        bundled = check_c3(record)
        repo = check_c3(record, schema_path=str(REPO_SCHEMA)) if REPO_SCHEMA.is_file() else None
        self.assertEqual(bundled.condition, "C3")
        if repo is not None:
            self.assertEqual(
                (bundled.condition, bundled.passed),
                (repo.condition, repo.passed),
            )
        self.assertTrue(bundled.passed, bundled.reason)


if __name__ == "__main__":
    unittest.main()
