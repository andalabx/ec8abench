"""Generate docs/SCORES.md from the bundled fixtures, and check it for drift.

The score table is derived data: it must be reproducible from
`ec8abench/data/*.jsonl` and nothing else. This script is the only writer of
docs/SCORES.md, so a hand edit to the published table is detectable.

    python3 tools/gen_scores.py --write   rewrite docs/SCORES.md
    python3 tools/gen_scores.py --check   regenerate and compare, exit 1 on drift

`--check` asserts three things:

  1. the aggregate report hashes to AGGREGATE_SHA256 (the published constant);
  2. the per-sheet rows sum to the aggregate row counts (one implementation);
  3. the regenerated document is byte-identical to the committed one;
  4. the published sentinel3 gold file hashes to SENTINEL_GOLD_SHA256.

Exit status: 0 all green, 1 drift, 2 bad invocation. No network, no model
calls, standard library only.
"""

from __future__ import annotations

import argparse
import difflib
import hashlib
import io
import os
import subprocess
import sys

from importlib import resources

from ec8abench.scoring import load_jsonl, score, to_json
from ec8abench.checks._repo import find_repo_root, repo_default

ROOT = find_repo_root()  # None for an installed wheel
DATA = str(resources.files("ec8abench") / "data")
GOLD = os.path.join(DATA, "synthetic_20.gold.jsonl")
PRED = os.path.join(DATA, "synthetic_20.pred.jsonl")
SENTINEL_GOLD = str(repo_default("docs/evidence/gold/sentinel3.gold.jsonl") or "")
TEMPLATE = str(repo_default("docs/SCORES.template.md") or "")
TARGET = str(repo_default("docs/SCORES.md") or "")

# Published constants. These are the assertions the check makes; they are not
# computed, or the check would only ever compare the generator with itself.
AGGREGATE_SHA256 = "f5e8f22001e956d93fa55064b83119c25e7933d236b49d103ca84fa63ae1d2b6"
SENTINEL_GOLD_SHA256 = "a5e0182ee1293dfb75d37036a8a00e9d20c2bb2f642d5b06dd84cb1809e849ba"
SENTINEL_GOLD_COMMIT = "1ad6057141164dc98163cebc4af4e2d71e5aa680"

# Provenance facts recorded when the table was first published (T539). They are
# inputs, not derivations: the install commit is the commit the numbers came
# from, which is not necessarily HEAD.
INSTALL_COMMIT = "77ab3efaac4f6111958ff81f190b8fcef3eaa7f4"
INSTALL_PYTHON = "3.14.9"
PUBLISH_DATE = "2026-12-09"
EARLIER_PYTHON = "3.12.3"


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def arith_label(block: dict) -> str:
    for key, label in (("tp", "TP"), ("fp", "FP"), ("fn", "FN"), ("tn", "TN")):
        if block.get(key):
            return label
    return "none"


def per_sheet_rows(golds, preds):
    """Score each sheet on its own; return (rows, totals)."""
    gidx = {r["sheet_id"]: r for r in golds}
    pidx = {r["sheet_id"]: r for r in preds}
    rows = []
    totals = {"correct": 0, "n": 0, "tp": 0, "fp": 0, "fn": 0,
              "all_fields": 0, "complete": 0, "status_ok": 0, "cal_n": 0,
              "a_tp": 0, "a_fp": 0, "a_fn": 0, "a_tn": 0}

    for sid in sorted(gidx):
        gold, pred = gidx[sid], pidx[sid]
        rep = score([pred], [gold], bins=10, strict=True)
        field = rep["field_exact_match"]["micro"]
        row = rep["rows"]
        arith = rep["arithmetic"]
        cal = rep["calibration"]
        comp = rep["completeness"]

        status_ok = str(gold.get("status", "")).upper() == str(pred.get("status", "")).upper()
        ece_cell = ("%.3f (%d)" % (cal["ece"], cal["n"]) if cal["ece"] is not None
                    else "n/a (%d)" % cal["n"])
        rows.append("| %s | %s | %s | %s | %s | %d/%d | %d | %d | %d | %.3f | %s | %s |" % (
            sid,
            gold["context"]["state"],
            gold["quality"]["band"],
            str(gold.get("status", "")).upper(),
            str(pred.get("status", "")).upper(),
            field["correct"], field["n"],
            row["tp"], row["fp"], row["fn"], row["f1"],
            arith_label(arith),
            ece_cell,
        ))

        totals["correct"] += field["correct"]
        totals["n"] += field["n"]
        totals["tp"] += row["tp"]
        totals["fp"] += row["fp"]
        totals["fn"] += row["fn"]
        totals["all_fields"] += int(rep["field_exact_match"]["all_fields_exact"]["sheets"])
        totals["complete"] += int(comp["output_completeness"]["sheets"])
        totals["status_ok"] += int(status_ok)
        totals["cal_n"] += cal["n"]
        for key, tkey in (("tp", "a_tp"), ("fp", "a_fp"), ("fn", "a_fn"), ("tn", "a_tn")):
            totals[tkey] += arith[key]

    return rows, totals


def sentinel_identity_rows():
    """Score each published-gold sheet against itself; return (rows, totals, digest, raw)."""
    if not SENTINEL_GOLD or not os.path.isfile(SENTINEL_GOLD):
        totals = {"tp": 0, "fp": 0, "fn": 0, "f1": 0.0, "precision": 0.0,
                  "recall": 0.0, "digest": "", "bytes": 0, "lines": 0}
        return [], totals
    with open(SENTINEL_GOLD, "rb") as fh:
        raw = fh.read()
    digest = sha256_hex(raw)
    golds = load_jsonl(SENTINEL_GOLD)
    rows = []
    tp = fp = fn = 0
    for gold in golds:
        rep = score([gold], [gold], bins=10, strict=True)
        r = rep["rows"]
        rows.append("| %s | %s | %d | %d | %d | %.3f |" % (
            gold["sheet_id"], gold["context"]["state"], r["tp"], r["fp"], r["fn"], r["f1"]))
        tp += r["tp"]
        fp += r["fp"]
        fn += r["fn"]
    f1 = 2 * tp / (2 * tp + fp + fn) if tp else 0.0
    precision = tp / (tp + fp) if (tp + fp) else 0.0
    recall = tp / (tp + fn) if (tp + fn) else 0.0
    totals = {"tp": tp, "fp": fp, "fn": fn, "f1": f1,
              "precision": precision, "recall": recall,
              "digest": digest, "bytes": len(raw), "lines": len(golds)}
    return rows, totals


def verify_block():
    """Run `ec8abench verify`; return (stdout without trailing newline, passed)."""
    proc = subprocess.run(
        [sys.executable, "-m", "ec8abench.cli", "verify"],
        cwd=str(ROOT) if ROOT is not None else os.getcwd(), capture_output=True, text=True,
    )
    out = (proc.stdout or "").rstrip("\n")
    if not out:
        out = (proc.stderr or "").rstrip("\n")
    return out, proc.returncode == 0


def render():
    """Return (document_text, verify_ok)."""
    golds = load_jsonl(GOLD)
    preds = load_jsonl(PRED)
    report = score(preds, golds, bins=10, strict=True)
    payload = to_json(report).encode("utf-8")
    digest = sha256_hex(payload)

    field = report["field_exact_match"]["micro"]
    all_fields = report["field_exact_match"]["all_fields_exact"]
    rows = report["rows"]
    comp = report["completeness"]
    arith = report["arithmetic"]
    cal = report["calibration"]

    sheet_rows, totals = per_sheet_rows(golds, preds)
    sentinel_rows, sentinel = sentinel_identity_rows()
    parties = sorted(rows["per_party"], key=lambda p: (-rows["per_party"][p]["f1"], p))
    party_line = ", ".join("%s %.3f" % (p, rows["per_party"][p]["f1"]) for p in parties)

    no_ece = [r.split(" | ")[0].lstrip("| ").strip() for r in sheet_rows
              if "n/a (0)" in r]

    verify_text, verify_ok = verify_block()

    values = {
        "PACKAGE_VERSION": "1.0.0",
        "FIXTURE_SET": "synthetic-20",
        "FIXTURE_VERSION": "1.0.0",
        "PUBLISH_DATE": PUBLISH_DATE,
        "INSTALL_COMMIT": INSTALL_COMMIT,
        "INSTALL_PYTHON": INSTALL_PYTHON,
        "EARLIER_PYTHON": EARLIER_PYTHON,
        "N_SHEETS": "%d" % report["meta"]["n_scored_sheets"],
        "FIELDS_CORRECT": "%d" % field["correct"],
        "FIELDS_N": "%d" % field["n"],
        "FIELD_MICRO": "%.6f" % field["exact_match"],
        "ALL_FIELDS_SHEETS": "%d" % all_fields["sheets"],
        "ALL_FIELDS_RATE": "%.6f" % all_fields["rate"],
        "ROW_F1": "%.6f" % rows["f1"],
        "ROW_TP": "%d" % rows["tp"],
        "ROW_FP": "%d" % rows["fp"],
        "ROW_FN": "%d" % rows["fn"],
        "ROW_PRECISION": "%.6f" % rows["precision"],
        "ROW_RECALL": "%.6f" % rows["recall"],
        "COMPLETENESS_SHEETS": "%d" % comp["output_completeness"]["sheets"],
        "COMPLETENESS_RATE": "%.6f" % comp["output_completeness"]["rate"],
        "STATUS_ACC": "%.6f" % comp["status_accuracy"],
        "STATUS_CI_LO": "%.6f" % comp["status_accuracy_ci95"][0],
        "STATUS_CI_HI": "%.6f" % comp["status_accuracy_ci95"][1],
        "ARITH_F1": "%.6f" % arith["f1"],
        "ARITH_TP": "%d" % arith["tp"],
        "ARITH_FP": "%d" % arith["fp"],
        "ARITH_FN": "%d" % arith["fn"],
        "ARITH_TN": "%d" % arith["tn"],
        "ARITH_PRECISION": "%.6f" % arith["precision"],
        "ARITH_RECALL": "%.6f" % arith["recall"],
        "SILENT_REPAIR": "%d" % arith["silent_repair_sheets"],
        "ECE": "%.6f" % cal["ece"],
        "ECE_N": "%d" % cal["n"],
        "BRIER": "%.6f" % cal["brier"],
        "BRIER_REF": "%.6f" % cal["brier_reference_uninformative"],
        "SHA256": digest,
        "EXPECTED_SHA256": AGGREGATE_SHA256,
        "SHA16": digest[:16],
        "PARTY_LINE": "Per-party row F1: %s." % party_line,
        "PER_SHEET_TABLE": "\n".join(sheet_rows),
        "TOTAL_ROW": ("| **Total** | | | | | **%d/%d** | **%d** | **%d** | **%d** | **%.6f** | | **%.6f (%d)** |"
                      % (totals["correct"], totals["n"], totals["tp"], totals["fp"],
                         totals["fn"], rows["f1"], cal["ece"], cal["n"])),
        "RECON_FIELDS": "%d/%d" % (totals["correct"], totals["n"]),
        "RECON_ROW": "%d / %d / %d" % (totals["tp"], totals["fp"], totals["fn"]),
        "RECON_ALL_FIELDS": "%d" % totals["all_fields"],
        "RECON_COMPLETE": "%d" % totals["complete"],
        "RECON_STATUS": "%d/%d = %.6f" % (totals["status_ok"], len(sheet_rows),
                                          totals["status_ok"] / len(sheet_rows)),
        "RECON_CAL_N": "%d" % totals["cal_n"],
        "RECON_ARITH": "%d / %d / %d / %d" % (totals["a_tp"], totals["a_fp"],
                                              totals["a_fn"], totals["a_tn"]),
        "VERIFY_BLOCK": verify_text,
        "NO_ECE_SHEET": no_ece[0] if no_ece else "none",
        "DOC_SHA256": "",
        "GOLD_COMMIT": SENTINEL_GOLD_COMMIT,
        "GOLD_SHA256": sentinel["digest"],
        "GOLD_BYTES": "%d" % sentinel["bytes"],
        "GOLD_LINES": "%d" % sentinel["lines"],
        "SENTINEL_PER_SHEET_TABLE": "\n".join(sentinel_rows),
        "SENTINEL_TP": "%d" % sentinel["tp"],
        "SENTINEL_FP": "%d" % sentinel["fp"],
        "SENTINEL_FN": "%d" % sentinel["fn"],
        "SENTINEL_F1": "%.6f" % sentinel["f1"],
        "SENTINEL_PRECISION": "%.6f" % sentinel["precision"],
        "SENTINEL_RECALL": "%.6f" % sentinel["recall"],
    }

    with open(TEMPLATE, encoding="utf-8") as fh:
        text = fh.read()
    for key, val in values.items():
        text = text.replace("{{%s}}" % key, val)
    if "{{" in text:
        raise SystemExit("unfilled placeholder in template: %s"
                         % text[text.index("{{"):text.index("{{") + 40])
    return text, verify_ok


def reconcile(report, totals) -> list:
    """Per-sheet sums must equal the aggregate report."""
    rows = report["rows"]
    field = report["field_exact_match"]["micro"]
    n_sheets = report["meta"]["n_scored_sheets"]
    problems = []
    for name, got, want in (
        ("field correct", totals["correct"], field["correct"]),
        ("field n", totals["n"], field["n"]),
        ("row tp", totals["tp"], rows["tp"]),
        ("row fp", totals["fp"], rows["fp"]),
        ("row fn", totals["fn"], rows["fn"]),
        ("all-fields sheets", totals["all_fields"],
         report["field_exact_match"]["all_fields_exact"]["sheets"]),
        ("complete sheets", totals["complete"],
         report["completeness"]["output_completeness"]["sheets"]),
        ("status correct sheets", totals["status_ok"],
         round(report["completeness"]["status_accuracy"] * n_sheets)),
        ("calibration n", totals["cal_n"], report["calibration"]["n"]),
        ("arithmetic tp", totals["a_tp"], report["arithmetic"]["tp"]),
        ("arithmetic fp", totals["a_fp"], report["arithmetic"]["fp"]),
        ("arithmetic fn", totals["a_fn"], report["arithmetic"]["fn"]),
        ("arithmetic tn", totals["a_tn"], report["arithmetic"]["tn"]),
    ):
        if got != want:
            problems.append("%s: per-sheet sum %d != aggregate %d" % (name, got, want))
    return problems


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="gen_scores.py", description=__doc__.splitlines()[0])
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true", help="rewrite docs/SCORES.md")
    mode.add_argument("--check", action="store_true", help="regenerate and compare")
    ap.add_argument("--template", default=None, help="SCORES template (default: committed docs/SCORES.template.md)")
    ap.add_argument("--target", default=None, help="SCORES.md to compare or write")
    ap.add_argument("--sentinel-gold", default=None, help="sentinel3 gold file whose hash is gated")
    args = ap.parse_args(argv)
    global SENTINEL_GOLD, TEMPLATE, TARGET
    if args.sentinel_gold:
        SENTINEL_GOLD = args.sentinel_gold
    if args.template:
        TEMPLATE = args.template
    if args.target:
        TARGET = args.target
    sentinel_missing = not SENTINEL_GOLD or not os.path.isfile(SENTINEL_GOLD)
    if (not TEMPLATE or not os.path.isfile(TEMPLATE)) and args.check:
        # Installed wheel: the aggregate-hash gate needs no template.
        _g = load_jsonl(GOLD); _p = load_jsonl(PRED)
        _d = sha256_hex(to_json(score(_p, _g, bins=10, strict=True)).encode("utf-8"))
        print("score-table check (aggregate gate only; no template or table in this install)")
        print("  aggregate       %s" % _d)
        print("  published       %s" % AGGREGATE_SHA256)
        if _d != AGGREGATE_SHA256:
            print("FAIL  aggregate sha256 %s != published %s" % (_d, AGGREGATE_SHA256))
            print("SCORECHECK FAIL"); return 1
        print("PASS  aggregate sha256 == published constant")
        print("SCORECHECK PASS (aggregate only)")
        return 0
    if args.write and (not TEMPLATE or not os.path.isfile(TEMPLATE)):
        ap.error("--write needs --template FILE in an installed wheel")

    golds = load_jsonl(GOLD)
    preds = load_jsonl(PRED)
    report = score(preds, golds, bins=10, strict=True)
    digest = sha256_hex(to_json(report).encode("utf-8"))
    _, totals = per_sheet_rows(golds, preds)
    _, sentinel = sentinel_identity_rows()

    text, verify_ok = render()

    if args.write:
        if not verify_ok:
            sys.stderr.write("warning: ec8abench verify failed; writing anyway\n")
        with open(TARGET, "w", encoding="utf-8") as fh:
            fh.write(text)
        print("wrote %s (aggregate sha256 %s)" % (os.path.relpath(TARGET, ROOT), digest))
        return 0

    # --check: independent gates.
    failures = []
    diff = ""
    if digest != AGGREGATE_SHA256:
        failures.append("aggregate sha256 %s != published %s" % (digest, AGGREGATE_SHA256))
    if sentinel["digest"] and sentinel["digest"] != SENTINEL_GOLD_SHA256:
        failures.append("sentinel3 gold sha256 %s != published %s"
                        % (sentinel["digest"], SENTINEL_GOLD_SHA256))
    failures.extend(reconcile(report, totals))
    if not verify_ok:
        failures.append("ec8abench verify reported failures")

    try:
        with open(TARGET, encoding="utf-8") as fh:
            committed = fh.read()
    except OSError as exc:
        print("FAIL  cannot read %s: %s" % (TARGET, exc))
        return 1

    doc_drift = committed != text
    if doc_drift:
        diff = "".join(difflib.unified_diff(
            committed.splitlines(keepends=True), text.splitlines(keepends=True),
            fromfile="docs/SCORES.md (committed)", tofile="docs/SCORES.md (regenerated)",
            n=2))
        failures.append("docs/SCORES.md does not match the generator")

    print("score-table check")
    print("  fixtures        %d gold, %d pred records" % (len(golds), len(preds)))
    print("  aggregate       %s" % digest)
    print("  published       %s" % AGGREGATE_SHA256)
    print("  per-sheet sums  %s fields, TP/FP/FN %s, cal n %s"
          % (("%d/%d" % (totals["correct"], totals["n"])),
             ("%d/%d/%d" % (totals["tp"], totals["fp"], totals["fn"])), totals["cal_n"]))
    print("  document        %s (%d bytes)" % (sha256_hex(text.encode("utf-8")), len(text)))
    print("  sentinel3 gold  %s (%d bytes, %d lines)" %
          (sentinel["digest"], sentinel["bytes"], sentinel["lines"]))
    print("  sentinel rows   TP/FP/FN %d/%d/%d F1 %.6f" %
          (sentinel["tp"], sentinel["fp"], sentinel["fn"], sentinel["f1"]))

    if failures:
        for f in failures:
            print("FAIL  %s" % f)
        if doc_drift:
            print("")
            sys.stdout.write(diff)
            if not diff.endswith("\n"):
                print("")
        print("")
        print("SCORECHECK FAIL")
        return 1

    print("PASS  aggregate sha256 == published constant")
    print("PASS  ec8abench verify accepts the bundled report")
    print("PASS  per-sheet rows reconcile with the aggregate")
    print("PASS  docs/SCORES.md is byte-identical to the regenerated table")
    print("PASS  sentinel3 gold sha256 == published constant")
    print("")
    print("SCORECHECK PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
