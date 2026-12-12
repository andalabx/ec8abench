"""Published sentinel3 gold must regenerate byte-identically (T868).

Exact recipe from T861 t861_run_identity.py: for the eleven sheets in
order, parse each docs/evidence/records/<SHEET>.label.json sibling,
reserialise with sorted keys and compact separators plus a trailing
newline, and assert byte equality with docs/evidence/gold/sentinel3.gold.jsonl.

Run: python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import hashlib
import json
import os
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
GOLD = os.path.join(ROOT, "docs", "evidence", "gold", "sentinel3.gold.jsonl")
RECORDS = os.path.join(ROOT, "docs", "evidence", "records")
SHEETS = [
    "SENT3-05",
    "SENT3-07",
    "SENT3-08",
    "SENT3-09",
    "SENT3-10",
    "SENT3-11",
    "SENT3-15",
    "SENT3-16",
    "SENT3-17",
    "SENT3-19",
    "SENT3-20",
]
EXPECTED_SHA256 = "a5e0182ee1293dfb75d37036a8a00e9d20c2bb2f642d5b06dd84cb1809e849ba"


class Sentinel3GoldRegeneratesTest(unittest.TestCase):
    def test_regeneration_is_byte_identical(self):
        lines = []
        for sid in SHEETS:
            src = os.path.join(RECORDS, f"{sid}.label.json")
            with open(src, encoding="utf-8") as fh:
                obj = json.load(fh)
            self.assertEqual(obj["sheet_id"], sid)
            line = json.dumps(obj, sort_keys=True, separators=(",", ":")) + "\n"
            self.assertEqual(json.loads(line), obj)
            lines.append(line)
        regenerated = "".join(lines).encode()
        with open(GOLD, "rb") as fh:
            published = fh.read()
        self.assertEqual(regenerated, published)
        self.assertEqual(hashlib.sha256(published).hexdigest(), EXPECTED_SHA256)
        self.assertEqual(len(published.splitlines()), 11)


if __name__ == "__main__":
    unittest.main()
