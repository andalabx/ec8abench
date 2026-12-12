"""Published sentinel3 gold file must load with the shipped loader (T860).

Loadability only: the SENT3-19 duplicate-party row is a known defect
fixed under a separate ticket, so this test must not assert row scoring.

Run: python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import hashlib
import json
import os
import unittest

from ec8abench.scoring import index_by_sheet, load_jsonl

HERE = os.path.dirname(os.path.abspath(__file__))
GOLD = os.path.join(HERE, "..", "docs", "evidence", "gold", "sentinel3.gold.jsonl")
MANIFEST = os.path.join(
    HERE, "..", "docs", "evidence", "gold", "sentinel3.gold.manifest.json"
)


class Sentinel3GoldLoadableTest(unittest.TestCase):
    def test_gold_loads_eleven_lines_eleven_sheets_and_manifest_sha(self):
        # sha256 must not drift from the manifest.
        with open(MANIFEST, encoding="utf-8") as fh:
            manifest = json.load(fh)
        with open(GOLD, "rb") as fh:
            data = fh.read()
        self.assertEqual(hashlib.sha256(data).hexdigest(), manifest["gold_sha256"])

        # Exactly eleven lines and eleven distinct sheet ids, via shipped loader.
        records = load_jsonl(GOLD)
        self.assertEqual(len(records), 11)
        self.assertEqual(manifest["gold_lines"], 11)
        by_sheet = index_by_sheet(records, "gold")
        self.assertEqual(len(by_sheet), 11)
        self.assertEqual(len({r["sheet_id"] for r in records}), 11)


if __name__ == "__main__":
    unittest.main()
