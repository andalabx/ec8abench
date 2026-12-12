"""T879: evidence tools refuse symlinks, bad paths, and empty trees.

check_c3.py and check_c4.py must exit non-zero with one clean error
line (no traceback) for a file, a missing path, /etc (no records), and
a symlink inside the records dir pointing outside. check_sync_hashes.sh
takes --records-dir and must do the same. A run must not modify any
file under the target tree.

Run: python3 -m unittest tests.test_t879_tools_hardening -v
"""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
C3 = ROOT / "tools" / "check_c3.py"
C4 = ROOT / "tools" / "check_c4.py"
SYNC = ROOT / "tools" / "check_sync_hashes.sh"


def digest_tree(d):
    out = {}
    for p in sorted(Path(d).rglob("*")):
        if p.is_symlink():
            out[str(p.relative_to(d))] = "SYMLINK->" + str(p.resolve())
        elif p.is_file():
            out[str(p.relative_to(d))] = hashlib.sha256(p.read_bytes()).hexdigest()
    return out


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, cwd=str(ROOT))


def one_clean_error(result):
    combined = (result.stdout + result.stderr).strip()
    assert result.returncode != 0, combined
    assert "Traceback" not in combined, combined
    lines = [ln for ln in combined.splitlines() if ln.strip()]
    assert len(lines) == 1, lines
    assert "error:" in lines[0], lines[0]
    return lines[0]


class ToolsHardeningTest(unittest.TestCase):
    def make_records(self, tmp):
        d = Path(tmp) / "records"
        d.mkdir()
        (d / "SENT3-01.json").write_text(json.dumps(
            {"sheet_id": "SENT3-01", "rows": [{"position": 1, "party": "APC"}]}))
        return d

    def test_c3_c4_reject_file_missing_and_etc(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = self.make_records(tmp)
            for tool in (C3, C4):
                for target in (d / "SENT3-01.json", Path(tmp) / "missing", Path("/etc")):
                    r = run([sys.executable, str(tool), "--records-dir", str(target)])
                    one_clean_error(r)

    def test_c3_c4_refuse_symlink_escape(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = self.make_records(tmp)
            outside = Path(tmp) / "outside.json"
            outside.write_text(json.dumps(
                {"sheet_id": "SENT3-99", "rows": [{"position": 9, "party": "ZZZ"}]}))
            (d / "SENT3-99.json").symlink_to(outside)
            for tool in (C3, C4):
                r = run([sys.executable, str(tool), "--records-dir", str(d)])
                line = one_clean_error(r)
                self.assertIn("symlink", line)

    def test_read_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = self.make_records(tmp)
            before = digest_tree(d)
            for tool in (C3, C4):
                run([sys.executable, str(tool), "--records-dir", str(d)])
            self.assertEqual(digest_tree(d), before)

    def test_sync_rejects_bad_records_dir(self):
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / "afile"
            f.write_text("x")
            for target in (f, Path(tmp) / "missing", Path("/etc")):
                r = run(["bash", str(SYNC), "--records-dir", str(target)])
                one_clean_error(r)

    def test_sync_refuses_symlink_inside_tree(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = self.make_records(tmp)
            outside_dir = Path(tmp) / "outside"
            outside_dir.mkdir()
            (d / "SENT3-01.json").unlink()
            (d / "SENT3-01.json").symlink_to(outside_dir / "x.json")
            r = run(["bash", str(SYNC), "--records-dir", str(d)])
            line = one_clean_error(r)
            self.assertIn("symlink", line)


if __name__ == "__main__":
    unittest.main()
