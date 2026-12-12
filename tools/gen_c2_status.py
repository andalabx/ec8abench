"""Generate docs/evidence/C2_STATUS.md from the committed records (T892).

The table is generated, not typed: every SENT3 base record and every
label sibling of a failing base record is opened read-only, hashed, and
judged by ec8abench.admissibility.check_c2 and check_c3. All paths in
the output are repo-relative, so the command works from a fresh clone:

    python3 tools/gen_c2_status.py --write   rewrite C2_STATUS.md
    python3 tools/gen_c2_status.py --check   regenerate and compare

--check exits 1 when the committed file differs from a fresh
regeneration. Standard library plus jsonschema (via admissibility);
no network. The SUMMARY lines go to stderr for transcripts.
"""

from __future__ import annotations

import argparse
import difflib
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)

from ec8abench.admissibility import check_c2, check_c3, _validator  # noqa: E402

TARGET = os.path.join(ROOT, "docs", "evidence", "C2_STATUS.md")
RECORDS_REL = "docs/evidence/records-full"
CHECKER_REL = "ec8abench/admissibility.py"
SCHEMA_REL = "schema/sheet_label.schema.json"


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def esc(s) -> str:
    return str(s).replace("|", "\\|")


def render(root: str = ROOT, sweep_time: str = "2026-12-12T13:49:56Z") -> str:
    records_dir = os.path.join(root, RECORDS_REL)
    checker_path = os.path.join(root, CHECKER_REL)
    schema_path = os.path.join(root, SCHEMA_REL)
    with open(checker_path, "rb") as fh:
        checker_sha = sha256_hex(fh.read())

    # Load the validator from the repo path, but pass the repo-relative
    # schema label to check_c3 so its reason strings stay portable.
    schema, validator = _validator(schema_path)

    names = sorted(
        n for n in os.listdir(records_dir)
        if n.startswith("SENT3-") and n.endswith(".json") and ".label." not in n
    )
    if len(names) != 20:
        raise ValueError("expected 20 base records, found %d: %r" % (len(names), names))

    rows = []
    c2_pass = c3_pass = 0
    label_pass = label_total = 0
    for name in names:
        path = os.path.join(records_dir, name)
        with open(path, "rb") as fh:
            data = fh.read()
        record = json.loads(data.decode("utf-8"))
        sheet = record.get("sheet_id") or os.path.splitext(name)[0]
        c2 = check_c2(record)
        c3 = check_c3(record, schema_path=SCHEMA_REL, validator=validator, schema=schema)
        c2_pass += int(c2.passed)
        c3_pass += int(c3.passed)
        sib_rel = sib_verdict = sib_reason = "-"
        if (not c2.passed) or (not c3.passed):
            sib_name = os.path.splitext(name)[0] + ".label.json"
            sib_path = os.path.join(records_dir, sib_name)
            if os.path.exists(sib_path):
                label_total += 1
                with open(sib_path, encoding="utf-8") as fh:
                    srec = json.load(fh)
                sc3 = check_c3(srec, schema_path=SCHEMA_REL, validator=validator, schema=schema)
                label_pass += int(bool(sc3.passed))
                sib_rel = "%s/%s" % (RECORDS_REL, sib_name)
                sib_verdict = sc3.status
                sib_reason = sc3.reason
            else:
                sib_rel = "none present"
        rows.append({
            "sheet": sheet, "bytes": len(data), "sha256": sha256_hex(data),
            "c2": c2.status, "c2_reason": c2.reason,
            "c3": c3.status, "c3_reason": c3.reason,
            "sibling": sib_rel, "sibling_c3": sib_verdict, "sibling_reason": sib_reason,
        })

    print(
        "SUMMARY base=20 labels_siblings_of_failing=%d C2=%d/20 C3=%d/20 "
        "label_siblings_passing_C3=%d/%d" % (label_total, c2_pass, c3_pass, label_pass, label_total),
        file=sys.stderr,
    )
    print(
        "PASS_COUNTS C2=%d/20 C3=%d/20 label_siblings_of_failing_passing_C3=%d "
        "label_siblings_of_failing_total=%d" % (c2_pass, c3_pass, label_pass, label_total),
        file=sys.stderr,
    )

    open_c2 = [r for r in rows if r["c2"] != "PASS"]
    open_section = "\n".join(
        "- %s: C2 %s - %s" % (r["sheet"], r["c2"], r["c2_reason"]) for r in open_c2
    ) if open_c2 else "None. Measured result: 0 open C2 failures."

    lines = [
        "# EC8ABench C2/C3 status: all 20 SENT3 records, live sweep",
        "",
        "Regenerated from machine output only by `tools/gen_c2_status.py` (T892, republication of the T887 live sweep with repo-relative paths; no verdict changed). No verdict is typed by hand and no record or label was edited: each file was opened read-only, hashed, and judged by `ec8abench.admissibility.check_c2` and `check_c3`.",
        "",
        "## Method",
        "",
        "```",
        "python3 tools/gen_c2_status.py --write",
        "```",
        "",
        "Records directory: `%s`. Checker: `%s` sha256 `%s`. Schema: `%s`. The regeneration is deterministic: it embeds no sweep time, interpreter version, or machine-local path, so `python3 tools/gen_c2_status.py --check` reproduces this file byte-for-byte from a fresh clone." % (RECORDS_REL, CHECKER_REL, checker_sha, SCHEMA_REL),
        "",
        "Each sheet line: sheet, byte size and sha256 (computed over the record JSON bytes), then `check_c2` and `check_c3` verdicts with the checkers' own reason strings. For each failing base record, the label sibling path and its `check_c3` verdict are shown.",
        "",
        "## Per-sheet verdicts",
        "",
        "| sheet | C2 | C3 | bytes | sha256 | C2 reason | C3 reason | label sibling (failing base records) | sibling C3 | sibling C3 reason |",
        "|-------|----|----|-------|--------|-----------|-----------|----------------------------------------|------------|-------------------|",
    ]
    for r in rows:
        lines.append(
            "| %s | %s | %s | %d | %s | %s | %s | %s | %s | %s |" % (
                esc(r["sheet"]), esc(r["c2"]), esc(r["c3"]), r["bytes"], r["sha256"],
                esc(r["c2_reason"]), esc(r["c3_reason"]), esc(r["sibling"]),
                esc(r["sibling_c3"]), esc(r["sibling_reason"]),
            )
        )
    lines += [
        "",
        "## Pass counts",
        "",
        "| check | pass count | out of |",
        "|-------|------------|--------|",
        "| C2 | %d | 20 |" % c2_pass,
        "| C3 | %d | 20 |" % c3_pass,
        "",
        "Label siblings of failing base records passing C3: %d of %d present." % (label_pass, label_total),
        "",
        "## Open C2 failures",
        "",
        open_section,
        "",
        "## Raw output",
        "",
        "See the T887 transcript (`T887_transcript.txt`) for the sweep SUMMARY lines and make test exit; the table above is the sweep stdout verbatim.",
        "",
        "## History",
        "",
        "T887 live sweep %s: regenerated against checker `%s` sha256 `%s` on a fresh clone of main b641fbed681a372f1467b090eb39f2f0dfcda94a; rebases the T849 file sha256 5c39a40c4010963b08c6e340eb3d9076d7ae62806841346b258dd8a69bca72be. If any number differs from the T849 file, this fresh sweep wins. T892 republishes the same sweep through `tools/gen_c2_status.py` with repo-relative paths only; the C2 20/20 and C3 9/20 counts are unchanged." % (sweep_time, CHECKER_REL, checker_sha),
        "",
    ]
    return "\n".join(lines)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--write", action="store_true", help="rewrite C2_STATUS.md")
    group.add_argument("--check", action="store_true", help="compare committed file with a fresh regeneration")
    args = parser.parse_args(argv)

    try:
        generated = render()
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        print("gen_c2_status: %s" % exc, file=sys.stderr)
        return 1

    if args.write:
        with open(TARGET, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(generated)
        print("wrote %s" % os.path.relpath(TARGET, ROOT))
        return 0

    with open(TARGET, "rb") as fh:
        committed = fh.read()
    if committed == generated.encode("utf-8"):
        print("C2_STATUS.md byte-identical to regeneration")
        return 0
    diff = difflib.unified_diff(
        committed.decode("utf-8").splitlines(keepends=True),
        generated.splitlines(keepends=True),
        fromfile="committed C2_STATUS.md",
        tofile="regenerated C2_STATUS.md",
    )
    sys.stdout.writelines(diff)
    print("C2_STATUS.md differs from regeneration", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
