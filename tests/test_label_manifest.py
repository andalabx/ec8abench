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

T904: the four byte-pinning assertions (row count, on-disk set, size,
sha256) run on the standard library alone. Only the check_c3 verdict
assertion is skipped when jsonschema is absent (declared in the
`test` extra in pyproject.toml), because check_c3 needs it. Before
T904 the skip wrapped the whole class, so a stdlib-only clone pinned
nothing and three tampered trees exited 0 (T899).
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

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


class LabelManifestBytesTest(unittest.TestCase):
    """Byte pins. Standard library only; never skipped for jsonschema."""

    def test_manifest_rows_parse(self):
        rows = parse_manifest(MANIFEST.read_text(encoding="utf-8"))
        self.assertEqual(len(rows), 11, f"expected 11 manifest rows, parsed {len(rows)}")

    def test_manifest_matches_published_bytes(self):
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


@unittest.skipIf(jsonschema is None, "jsonschema not installed (pip install '.[test]')")
class LabelManifestCheckC3Test(unittest.TestCase):
    """check_c3 verdict pin. The only assertion that needs jsonschema."""

    def test_manifest_check_c3_verdicts(self):
        from ec8abench.admissibility import check_c3

        rows = parse_manifest(MANIFEST.read_text(encoding="utf-8"))
        self.assertTrue(rows, f"no rows parsed from {MANIFEST}")
        for row in rows:
            with self.subTest(path=row["path"]):
                target = ROOT / row["path"]
                data = target.read_bytes()
                result = check_c3(json.loads(data.decode("utf-8")), schema_path=str(SCHEMA))
                self.assertEqual(result.status, row["verdict"], f"{row['path']}: check_c3 verdict mismatch")
                self.assertTrue(result.passed, f"{row['path']}: check_c3 failed: {result.reason}")


_SKIP_ENV = "T904_MANIFEST_RED_CONTROL_CHILD"
_BLOCKER = (
    "import sys\n"
    "class _Blocker:\n"
    "    def find_spec(self, name, path=None, target=None):\n"
    "        if name == 'jsonschema' or name.startswith('jsonschema.'):\n"
    "            raise ImportError('jsonschema blocked by T904 red control')\n"
    "        return None\n"
    "sys.meta_path.insert(0, _Blocker())\n"
)


def _run_manifest_test_with_jsonschema_blocked(repo_root):
    """Run this module against repo_root with jsonschema blocked.

    A sitecustomize.py on PYTHONPATH raises ImportError for jsonschema
    before any test code runs, so the child is a genuine stdlib-only
    interpreter whatever the host has installed.
    """
    with tempfile.TemporaryDirectory() as blocker_dir:
        Path(blocker_dir, "sitecustomize.py").write_text(_BLOCKER, encoding="utf-8")
        env = dict(os.environ)
        env["EC8ABENCH_REPO_ROOT"] = str(repo_root)
        env[_SKIP_ENV] = "1"
        existing = env.get("PYTHONPATH")
        env["PYTHONPATH"] = blocker_dir + (os.pathsep + existing if existing else "")
        return subprocess.run(
            [
                sys.executable,
                "-m",
                "unittest",
                "tests.test_label_manifest.LabelManifestBytesTest",
                "-v",
            ],
            cwd=str(repo_root),
            env=env,
            capture_output=True,
            text=True,
        )


@unittest.skipIf(os.environ.get(_SKIP_ENV), "child run of the T904 red control")
class LabelManifestTamperRedControlTest(unittest.TestCase):
    """T899 hole, inverted: tampered trees must exit 1 with jsonschema blocked.

    Each case copies the tree, tampers it, and runs only the byte-pin
    class in a subprocess where jsonschema raises ImportError. The
    skipped verdict test cannot mask a byte failure, so exit must be 1.
    """

    def _copy_tree(self, dst):
        shutil.copytree(ROOT, dst, symlinks=False)

    def _assert_tamper_exits_1(self, case, tamper):
        with tempfile.TemporaryDirectory() as tmp:
            tree = Path(tmp) / "tree"
            self._copy_tree(tree)
            tamper(tree)
            result = _run_manifest_test_with_jsonschema_blocked(tree)
            combined = result.stdout + result.stderr
            self.assertEqual(
                result.returncode,
                1,
                f"{case}: expected exit 1 with jsonschema blocked, got "
                f"{result.returncode}\n{combined}",
            )
            self.assertIn("FAIL", combined, f"{case}: no FAIL in output\n{combined}")

    def test_tampered_trees_exit_1_without_jsonschema(self):
        rows = parse_manifest(MANIFEST.read_text(encoding="utf-8"))
        self.assertTrue(rows, f"no rows parsed from {MANIFEST}")
        first = ROOT / rows[0]["path"]

        def tamper_last_byte(tree):
            target = tree / rows[0]["path"]
            data = bytearray(target.read_bytes())
            data[-1] ^= 0x01
            target.write_bytes(bytes(data))

        def docs_rel():
            return Path("docs") / "evidence" / "records" / "LABELS.md"

        def drop_manifest_row(tree):
            manifest = tree / docs_rel()
            lines = manifest.read_text(encoding="utf-8").splitlines()
            kept = [ln for ln in lines if Path(rows[0]["path"]).name not in ln]
            manifest.write_text("\n".join(kept) + "\n", encoding="utf-8")

        def add_extra_label_file(tree):
            extra = tree / RECORDS_DIR.relative_to(ROOT) / "EXTRA99.label.json"
            extra.write_bytes(first.read_bytes())
        self._assert_tamper_exits_1("flipped byte in a published label", tamper_last_byte)
        self._assert_tamper_exits_1("row dropped from LABELS.md", drop_manifest_row)
        self._assert_tamper_exits_1("extra .label.json added on disk", add_extra_label_file)


if __name__ == "__main__":
    unittest.main()
