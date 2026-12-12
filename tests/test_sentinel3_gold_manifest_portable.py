"""Published gold manifest is portable and pins its source paths (T872).

Every source_path in docs/evidence/gold/sentinel3.gold.manifest.json must
be repo-relative, must resolve from the repository root in a fresh clone,
and must hash to its pinned source_sha256. The manifest must name a
source_commit per entry (and at top level), the sum of line_bytes must
equal the gold file size, and the gold sha256 must stay pinned.

Run: python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import hashlib
import json
import os
import subprocess
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
MANIFEST = os.path.join(ROOT, "docs", "evidence", "gold", "sentinel3.gold.manifest.json")
EXPECTED_GOLD_SHA256 = "a5e0182ee1293dfb75d37036a8a00e9d20c2bb2f642d5b06dd84cb1809e849ba"


class Sentinel3GoldManifestPortableTest(unittest.TestCase):
    def setUp(self):
        with open(MANIFEST, encoding="utf-8") as fh:
            self.raw = fh.read()
        self.manifest = json.loads(self.raw)

    def test_no_machine_local_paths(self):
        self.assertNotIn("/home/", self.raw)
        self.assertTrue(self.manifest.get("source_commit"))
        for entry in self.manifest["entries"]:
            rel = entry["source_path"]
            self.assertFalse(os.path.isabs(rel), rel)
            self.assertNotIn("..", rel.split("/"), rel)
            self.assertTrue(entry.get("source_commit"), entry["sheet_id"])
            self.assertRegex(entry["source_commit"], r"^[0-9a-f]{40}$")

    def test_every_source_resolves_and_hashes(self):
        self.assertEqual(len(self.manifest["entries"]), 11)
        for entry in self.manifest["entries"]:
            path = os.path.join(ROOT, entry["source_path"])
            self.assertTrue(os.path.isfile(path), entry["source_path"])
            with open(path, "rb") as fh:
                data = fh.read()
            self.assertEqual(len(data), entry["source_bytes"], entry["sheet_id"])
            self.assertEqual(
                hashlib.sha256(data).hexdigest(), entry["source_sha256"], entry["sheet_id"]
            )

    def test_source_commit_bytes_match_when_git_available(self):
        git_dir = os.path.join(ROOT, ".git")
        if not os.path.exists(git_dir):
            self.skipTest("not a git checkout")
        for entry in self.manifest["entries"]:
            out = subprocess.run(
                ["git", "show", "%s:%s" % (entry["source_commit"], entry["source_path"])],
                cwd=ROOT, capture_output=True,
            )
            if out.returncode != 0:
                continue
            self.assertEqual(
                hashlib.sha256(out.stdout).hexdigest(), entry["source_sha256"], entry["sheet_id"]
            )

    def test_line_bytes_sum_and_gold_sha_pinned(self):
        gold_rel = self.manifest["gold_path"]
        self.assertFalse(os.path.isabs(gold_rel), gold_rel)
        gold = os.path.join(ROOT, gold_rel)
        with open(gold, "rb") as fh:
            data = fh.read()
        self.assertEqual(hashlib.sha256(data).hexdigest(), EXPECTED_GOLD_SHA256)
        self.assertEqual(self.manifest["gold_sha256"], EXPECTED_GOLD_SHA256)
        self.assertEqual(sum(e["line_bytes"] for e in self.manifest["entries"]), len(data))
        self.assertEqual(len(data), 227379)


if __name__ == "__main__":
    unittest.main()
