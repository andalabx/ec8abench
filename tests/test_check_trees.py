"""tools/check_trees.py must guard the two record trees against drift (T874).

Compares every shared filename byte-for-byte, prints one line per file
plus a SUMMARY line, treats LABELS.md as the single named records-only
file, and exits non-zero when a file differs or when a file appears
in only one tree without being whitelisted. Both controls are built
here in temp dirs so the test needs no checkout beyond this repo.

Run: python3 -m unittest tests.test_check_trees -v
"""

from __future__ import annotations

import hashlib
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOL = ROOT / "tools" / "check_trees.py"


def write(directory, name, data):
    Path(directory, name).write_bytes(data)


def run_tool(a, b):
    return subprocess.run(
        [sys.executable, str(TOOL), "--records-dir", str(a), "--records-full-dir", str(b)],
        capture_output=True, text=True, cwd=str(ROOT),
    )


def digest_tree(directory):
    out = {}
    for path in sorted(Path(directory).rglob("*")):
        if path.is_file():
            out[str(path.relative_to(directory))] = hashlib.sha256(path.read_bytes()).hexdigest()
    return out


class CheckTreesTest(unittest.TestCase):
    def test_green_identical_trees_with_labels_md_only_in_records(self):
        with tempfile.TemporaryDirectory() as tmp:
            a, b = Path(tmp) / "records", Path(tmp) / "records-full"
            a.mkdir(); b.mkdir()
            write(a, "SENT3-01.json", b"{}\n"); write(b, "SENT3-01.json", b"{}\n")
            write(a, "LABELS.md", b"# labels\n")
            result = run_tool(a, b)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("SENT3-01.json SAME", result.stdout)
            self.assertIn("LABELS.md ONLY records whitelisted", result.stdout)
            self.assertIn("SUMMARY shared=1 differ=0", result.stdout)

    def test_red_mutated_shared_file_names_it(self):
        with tempfile.TemporaryDirectory() as tmp:
            a, b = Path(tmp) / "records", Path(tmp) / "records-full"
            a.mkdir(); b.mkdir()
            write(a, "SENT3-19.json", b"original\n"); write(b, "SENT3-19.json", b"mutated\n")
            result = run_tool(a, b)
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertIn("SENT3-19.json DIFFER", result.stdout)
            self.assertIn("SUMMARY shared=1 differ=1", result.stdout)

    def test_unlisted_records_only_file_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            a, b = Path(tmp) / "records", Path(tmp) / "records-full"
            a.mkdir(); b.mkdir()
            write(a, "SENT3-01.json", b"{}\n"); write(b, "SENT3-01.json", b"{}\n")
            write(a, "EXTRA.json", b"{}\n")
            result = run_tool(a, b)
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertIn("EXTRA.json ONLY records not-whitelisted", result.stdout)
            self.assertIn("unlisted=1", result.stdout)

    def test_unlisted_records_full_only_file_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            a, b = Path(tmp) / "records", Path(tmp) / "records-full"
            a.mkdir(); b.mkdir()
            write(a, "SENT3-01.json", b"{}\n"); write(b, "SENT3-01.json", b"{}\n")
            write(b, "EXTRA.json", b"{}\n")
            result = run_tool(a, b)
            self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
            self.assertIn("EXTRA.json ONLY records-full not-whitelisted", result.stdout)

    def test_read_only_over_both_trees(self):
        with tempfile.TemporaryDirectory() as tmp:
            a, b = Path(tmp) / "records", Path(tmp) / "records-full"
            a.mkdir(); b.mkdir()
            write(a, "SENT3-01.json", b"a\n"); write(b, "SENT3-01.json", b"b\n")
            before = (digest_tree(a), digest_tree(b))
            result = run_tool(a, b)
            self.assertEqual(result.returncode, 1)
            self.assertEqual((digest_tree(a), digest_tree(b)), before)


if __name__ == "__main__":
    unittest.main()
