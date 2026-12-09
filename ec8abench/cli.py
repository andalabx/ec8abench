"""Command line entry point for EC8ABench.

Three commands:

    ec8abench score          score the 20 bundled fixtures, print a table
    ec8abench score -g G -p P  score your own gold/prediction JSONL
    ec8abench verify         prove the bundled fixtures reproduce the recorded report

`ec8abench score` with no arguments is the whole benchmark: the 20 frozen
synthetic sheets ship inside the package (ec8abench/data/), so a clean install
needs no download, no model, no network and no arguments.

--gold and --pred each take a single .jsonl file or a directory:

  * directory: every *.jsonl below it, recursively, in sorted path order.
    If any file name contains the role token ("gold" or "pred"), only those
    files are read, so one directory can hold both roles without mixing them.
    Otherwise the whole directory is read as one role.
  * file: read as given.

Concatenation order is the sorted path order, then line order within a file.
Nothing is sorted by sheet, re-keyed or de-duplicated: score() still rejects
duplicate sheet ids and, in strict mode, predictions with no gold label.

No metric logic lives here. This module loads input, calls scoring.score(...),
and writes scoring.to_json(...) verbatim. --bins default 10 and --no-strict map
onto the same scoring arguments the fixtures gate uses, so the bundled command
reproduces ec8abench/data/report.recorded.json byte for byte.
"""

from __future__ import annotations

import argparse
import hashlib
import os
import sys
from typing import Dict, List, Optional, Tuple

from .scoring import load_jsonl, score, to_json

VERSION = "1.0.0"
ROLE_TOKENS = {"gold": "gold", "pred": "pred"}
COMMANDS = ("score", "verify", "fixtures", "version")

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
BUNDLED_GOLD = os.path.join(DATA_DIR, "synthetic_20.gold.jsonl")
BUNDLED_PRED = os.path.join(DATA_DIR, "synthetic_20.pred.jsonl")
BUNDLED_REPORT = os.path.join(DATA_DIR, "report.recorded.json")

RECORDED_SHA256 = "f5e8f22001e956d93fa55064b83119c25e7933d236b49d103ca84fa63ae1d2b6"


def _resolve_files(path: str, role: str) -> List[str]:
    """Expand one --gold/--pred argument into a deterministic file list."""
    if not os.path.isdir(path):
        return [path]

    found: List[str] = []
    for dirpath, dirnames, filenames in os.walk(path):
        dirnames.sort()
        for name in sorted(filenames):
            if name.endswith(".jsonl"):
                found.append(os.path.join(dirpath, name))
    found.sort()

    token = ROLE_TOKENS[role]
    named = [p for p in found if token in os.path.basename(p).lower()]
    return named or found


def load_input(path: str, role: str) -> Tuple[List[dict], List[str]]:
    """Return (records, files) for one --gold/--pred argument."""
    if not os.path.exists(path):
        raise ValueError("%s path does not exist: %s" % (role, path))

    files = _resolve_files(path, role)
    if not files:
        raise ValueError("no .jsonl files under %s path %s" % (role, path))

    records: List[dict] = []
    for name in files:
        if not os.path.isfile(name):
            raise ValueError("%s file does not exist: %s" % (role, name))
        records.extend(load_jsonl(name))
    return records, files


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def table(report: Dict, payload: str, fixture_note: str) -> str:
    """Render the score table. Plain text, fixed width, no dependencies."""
    meta = report["meta"]
    field = report["field_exact_match"]["micro"]
    rows = report["rows"]
    comp = report["completeness"]
    arith = report["arithmetic"]
    cal = report["calibration"]

    pairs = [
        ("sheets scored", "%d" % meta["n_scored_sheets"]),
        ("field exact match (micro)",
         "%d/%d = %.6f" % (field["correct"], field["n"], field["exact_match"])),
        ("row F1", "%.6f  (TP %d, FP %d, FN %d)"
         % (rows["f1"], rows["tp"], rows["fp"], rows["fn"])),
        ("row precision / recall",
         "%.6f / %.6f" % (rows["precision"], rows["recall"])),
        ("status accuracy", "%.6f" % comp["status_accuracy"]),
        ("arithmetic F1", "%.6f" % arith["f1"]),
        ("ECE (%d bins, n=%d)" % (cal["bins"], cal["n"]), "%.6f" % cal["ece"]),
        ("report sha256", sha256_bytes(payload.encode("utf-8"))),
    ]
    width = max(len(k) for k, _ in pairs)
    out = [fixture_note, ""]
    for key, value in pairs:
        out.append("  %-*s  %s" % (width, key, value))

    parties = report["rows"].get("per_party", {})
    if parties:
        order = sorted(parties, key=lambda p: (-parties[p]["f1"], p))
        out.append("")
        out.append("  per-party F1  " + "  ".join(
            "%s %.3f" % (p, parties[p]["f1"]) for p in order))
    return "\n".join(out) + "\n"


def _cmd_fixtures() -> int:
    print("gold   %s" % BUNDLED_GOLD)
    print("pred   %s" % BUNDLED_PRED)
    print("report %s" % BUNDLED_REPORT)
    for path in (BUNDLED_GOLD, BUNDLED_PRED, BUNDLED_REPORT):
        with open(path, "rb") as fh:
            print("%s  %s" % (sha256_bytes(fh.read()), os.path.basename(path)))
    return 0


def _bundle_note(report: Dict) -> str:
    return "EC8ABench synthetic-20, %d sheets (bundled fixture set v1.0.0)" % (
        report["meta"]["n_scored_sheets"],)


def _cmd_score(args) -> int:
    if bool(args.gold) != bool(args.pred):
        sys.stderr.write("ec8abench: give both --gold and --pred, or neither "
                         "to score the bundled fixtures\n")
        return 2

    bundled = not args.gold
    gold_path = args.gold if args.gold else BUNDLED_GOLD
    pred_path = args.pred if args.pred else BUNDLED_PRED

    if args.bins < 2:
        sys.stderr.write("ec8abench: --bins must be at least 2\n")
        return 2

    try:
        preds, pred_files = load_input(pred_path, "pred")
        golds, gold_files = load_input(gold_path, "gold")
        report = score(preds, golds, bins=args.bins, strict=not args.no_strict)
    except ValueError as exc:
        sys.stderr.write("ec8abench: %s\n" % exc)
        return 2

    payload = to_json(report)

    if not args.quiet:
        if args.verbose:
            sys.stderr.write("gold: %d records from %d file(s)\n"
                             % (len(golds), len(gold_files)))
            for name in gold_files:
                sys.stderr.write("  %s\n" % name)
            sys.stderr.write("pred: %d records from %d file(s)\n"
                             % (len(preds), len(pred_files)))
            for name in pred_files:
                sys.stderr.write("  %s\n" % name)
        if args.out:
            sys.stderr.write("wrote %s\n" % args.out)

    if args.json or args.quiet:
        sys.stdout.write(payload)
        return 0

    note = _bundle_note(report) if bundled else "EC8ABench run on %s" % gold_path
    if not args.quiet:
        sys.stdout.write(table(report, payload, note))

    if bundled and not args.out:
        digest = sha256_bytes(payload.encode("utf-8"))
        if digest != RECORDED_SHA256:
            sys.stderr.write(
                "ec8abench: bundle drift, sha256 %s != recorded %s\n"
                % (digest, RECORDED_SHA256))
            return 1
    return 0


def _cmd_verify(_args) -> int:
    checks: List[Tuple[bool, str, str]] = []

    try:
        with open(BUNDLED_REPORT, "rb") as fh:
            recorded = fh.read()
        golds = load_jsonl(BUNDLED_GOLD)
        preds = load_jsonl(BUNDLED_PRED)
    except OSError as exc:
        print("FAIL could not read bundled fixtures: %s" % exc)
        return 1

    checks.append((len(golds) == 20, "gold records", "%d" % len(golds)))
    checks.append((len(preds) == 20, "prediction records", "%d" % len(preds)))

    report = score(preds, golds, bins=10, strict=True)
    payload = to_json(report).encode("utf-8")
    digest = sha256_bytes(payload)
    recorded_digest = sha256_bytes(recorded)

    checks.append((digest == recorded_digest, "report byte-identical",
                   "%s vs %s" % (digest[:16], recorded_digest[:16])))
    checks.append((digest == RECORDED_SHA256, "report sha256 == recorded constant",
                   RECORDED_SHA256))

    headline = [
        ("row F1", report["rows"]["f1"], 0.915789),
        ("field exact match", report["field_exact_match"]["micro"]["exact_match"], 0.792208),
        ("ECE", report["calibration"]["ece"], 0.039879),
    ]
    for name, got, want in headline:
        checks.append((abs(got - want) < 5e-7, name, "%.6f" % got))

    checks.append((report["field_exact_match"]["micro"]["correct"] == 61,
                   "field micro count", "%d/77"
                   % report["field_exact_match"]["micro"]["correct"]))
    checks.append((report["rows"]["tp"] == 87 and report["rows"]["fp"] == 6
                   and report["rows"]["fn"] == 10, "row counts",
                   "TP 87 FP 6 FN 10"))

    for ok, name, value in checks:
        print("%s  %-32s %s" % ("PASS" if ok else "FAIL", name, value))

    passed = all(ok for ok, _, _ in checks)
    print("")
    print("ACCEPTANCE %s: 20 fixtures, row F1 0.915789, field micro 61/77, "
          "ECE 0.039879" % ("PASS" if passed else "FAIL"))
    return 0 if passed else 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ec8abench",
        description="EC8ABench scorer for Form EC8A result sheets. "
                    "Run `ec8abench score` with no arguments to score the "
                    "20 bundled fixtures.",
        epilog=(
            "examples:\n"
            "  ec8abench score                      score the bundled 20 fixtures\n"
            "  ec8abench verify                     prove the bundle reproduces its report\n"
            "  ec8abench score -g gold.jsonl -p pred.jsonl --out report.json\n"
            "  ec8abench score -g labels/ -p runs/pp-ocr/ --out report.json\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("command", nargs="?", default="score",
                        help="score (default), verify, fixtures, version")
    parser.add_argument("-g", "--gold",
                        help="gold labels: .jsonl file, or directory of .jsonl files")
    parser.add_argument("-p", "--pred",
                        help="predictions: .jsonl file, or directory of .jsonl files")
    parser.add_argument("--out", default=None,
                        help="write the JSON report to this path")
    parser.add_argument("--json", action="store_true",
                        help="print the JSON report to stdout instead of the table")
    parser.add_argument("--bins", type=int, default=10,
                        help="calibration bins (default 10)")
    parser.add_argument("--no-strict", action="store_true",
                        help="allow predictions for sheets that have no gold label")
    parser.add_argument("-q", "--quiet", action="store_true",
                        help="print nothing but the JSON report (implies --json)")
    parser.add_argument("-v", "--verbose", action="store_true",
                        help="list the gold and prediction files read")
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)

    if argv and not argv[0].startswith("-") and argv[0] not in COMMANDS:
        sys.stderr.write("ec8abench: unknown command %r (expected: %s)\n"
                         % (argv[0], ", ".join(COMMANDS)))
        return 2

    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "version":
        print("ec8abench %s" % VERSION)
        return 0
    if args.command == "fixtures":
        return _cmd_fixtures()
    if args.command == "verify":
        return _cmd_verify(args)
    return _cmd_score(args)


if __name__ == "__main__":
    raise SystemExit(main())
