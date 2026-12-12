"""Pin docs/evidence/records/LABELS.md to the published label bytes (T851).

LABELS.md lists eleven label siblings with sha256, size and a check_c3
verdict. Nothing in `make test` read it, so the manifest could drift
from the bytes it describes without a failure. This test parses the
manifest table, hashes each published .label.json, compares bytes
(size) and sha256, and runs check_c3 on each file, failing on any
mismatch.

Run:
    python3 -m unittest discover -s tests -p test_label_manifest.py -v
    python3 -m unittest discover -s tests -v   (what `make test` runs)

Repo root is derived from this file's location, so a scratch copy of
the tree is tested as-is. EC8ABENCH_REPO_ROOT overrides it.

check_c3 needs jsonschema (declared in the `test` extra in
pyproject.toml). Where jsonschema is absent the test skips instead of
erroring, so a plain stdlib `make test` stays green; with the test
extra installed it pins for real.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import unittest
from pathlib import Path

from ec8abench.admissibility import check_c3

try:
    import jsonschema  # noqa: F401
except ImportError:  # pragma: no cover - exercised only without test extra
    jsonschema = None

ROOT = Path(os.environ.get("EC8ABENCH_REPO_ROOT") or Path(__file__).resolve().parents[1])
MANIFEST = ROOT / "docs" / "evidence" / "records" / "LABELS.md"
RECORDS_DIR = MANIFEST.parent
SCHEMA = ROOT / "schema" / "sheet_label.schema.json"

# | `docs/evidence/records/SENT3-05.label.json` | `<64 hex>` | 24753 | PASS |
ROW_RE = re.compile(
    r"^\|\s*`(?P<path>[^`]+)`\s*\|\s*`(?P<sha256>[0-9a-f]{64})`\s*"
    r"\|\s*(?P<size>\d+)\s*\|\s*(?P<verdict>[A-Z]+)\s*\|",
    re.MULTILINE,
)


def parse_manifest(text):
    return [
        {
            "path": m.group("path"),
            "sha256": m.group("sha256"),
            "size": int(m.group("size")),
            "verdict": m.group("verdict"),
        }
        for m in ROW_RE.finditer(text)
    ]


@unittest.skipIf(jsonschema is None, "jsonschema not installed (pip install '.[test]')")
class LabelManifestTest(unittest.TestCase):
    def test_manifest_rows_parse(self):
        rows = parse_manifest(MANIFEST.read_text(encoding="utf-8"))
        self.assertEqual(len(rows), 11, f"expected 11 manifest rows, parsed {len(rows)}")

    def test_manifest_matches_published_bytes_and_check_c3(self):
        rows = parse_manifest(MANIFEST.read_text(encoding="utf-8"))
        self.assertTrue(rows, f"no rows parsed from {MANIFEST}")
        on_disk = {p.name for p in RECORDS_DIR.glob("*.label.json")}
        self.assertEqual(
            on_disk,
            {Path(r["path"]).name for r in rows},
            "published .label.json files on disk differ from LABELS.md rows",
        )
        for row in rows:
            with self.subTest(path=row["path"]):
                target = ROOT / row["path"]
                self.assertTrue(target.is_file(), f"manifest path missing on disk: {target}")
                data = target.read_bytes()
                self.assertEqual(len(data), row["size"], f"{row['path']}: size mismatch")
                digest = hashlib.sha256(data).hexdigest()
                self.assertEqual(digest, row["sha256"], f"{row['path']}: sha256 mismatch")
                result = check_c3(json.loads(data.decode("utf-8")), schema_path=str(SCHEMA))
                self.assertEqual(result.status, row["verdict"], f"{row['path']}: check_c3 verdict mismatch")
                self.assertTrue(result.passed, f"{row['path']}: check_c3 failed: {result.reason}")


if __name__ == "__main__":
    unittest.main()
