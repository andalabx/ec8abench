#!/usr/bin/env python3
"""Prove published label siblings carry no answer key (T882).

Walks every .label.json in docs/evidence/records-full and in
labels/sentinel3/records, prints one line per file with its key count
and any answer-key hit, and exits non-zero on either hit:

  1. a key path containing groundtruth (case-insensitive, separators
     ignored), or a gt_*/gold* key segment naming the answer key; or
  2. any key path outside the strict allowlist of paths the schema
     (schema/sheet_label.schema.json) permits, at any depth, so a
     renamed answer key (verdictVotes, expectedVotes, ...) fails at
     the top level and inside any subtree, not only inside rows; or
  3. an answer-shaped string value, e.g. a note carrying an
     "ANSWER KEY" marker or a JSON ground-truth payload.

Key paths are dotted paths with list indices collapsed, so a file
with fifteen rows still counts each distinct path once. Rule 2 walks
every path in the record: the top level, rows, and every nested
subtree (context, fields, annotations, ...) must match
ALLOWED_PATHS exactly (the one free-form subtree,
transformations.params.*, is admitted). Rule 3 flags a string value that names the answer key
(ANSWER KEY, ground-truth votes assignment, or a JSON payload keyed
groundTruthVotes/gt/gold/verdictVotes); ordinary prose mentioning
groundTruthVotes without an assignment or marker does not trip it,
so the committed notes stay clean.

The default trees are docs/evidence/records-full (committed here) and
labels/sentinel3/records (the bench-repo tree this repo publishes
from). An explicitly passed --records-full-dir / --labels-dir or
positional dir that does not exist is a refusal (exit 2 naming the
directory), and a run that finds zero .label.json files anywhere is
likewise a refusal (exit 2) rather than a vacuous pass. The one
exception is the default labels tree absent on a fresh clone: it
stays covered by the committed records-full siblings and is named in
one REQUIRED-or-covered line. Pass --records-full-dir /
--labels-dir, LABELS_DIR / RECORDS_FULL_DIR, or positional dirs to
override, as the red control does. The script only reads files; it
never writes to the trees.

Run it alone:

    make check-labelkeys
    python3 tools/check_labels_nokey.py
    python3 tools/check_labels_nokey.py /tmp/copy-of-records-full
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

from ec8abench.checks._repo import repo_default

DEFAULT_RECORDS_FULL = repo_default("docs/evidence/records-full")
DEFAULT_LABELS = repo_default("labels/sentinel3/records")

# The seven allowed keys: the canonical row shape (ROW_KEYS).
ALLOWED_KEYS = frozenset(
    ("position", "party", "votes", "state", "bbox", "ink", "note")
)

# Strict whole-file allowlist (rule 2, T907): every dotted key path
# the label schema permits, enumerated from the committed
# records-full tree (65 paths) plus the optional schema properties
# no committed file uses yet. Any path outside this set, at any
# depth, is a hit, so a renamed answer key cannot hide at the top
# level or inside a non-row subtree (T901 finding 1).
ALLOWED_PATHS = frozenset(
    (
        "filename",
        "form_read",
        "form_read.form_code",
        "form_read.header_identified",
        "form_read.read_at",
        "form_read.rows_filled_observed",
        "label_version",
        "sheet_id",
        "created_at",
        "image",
        "image.sha256",
        "image.phash",
        "image.width",
        "image.height",
        "image.bytes",
        "image.mime",
        "image.source_id",
        "image.source_ref",
        "image.retrieved_at",
        "image.redactions",
        "image.redactions.region",
        "image.redactions.reason",
        "context",
        "context.election",
        "context.state",
        "context.lga",
        "context.ward",
        "context.pu_code",
        "context.form_code",
        "context.form_era",
        "context.party_count_observed",
        "context.revision_marker",
        "quality",
        "quality.band",
        "quality.rotation_deg",
        "quality.laplacian_variance",
        "quality.mean_luminance",
        "quality.clipped_fraction",
        "quality.crop_fraction",
        "quality.occlusions",
        "fields",
        "fields.accredited_voters",
        "fields.accredited_voters.value",
        "fields.accredited_voters.value_words",
        "fields.accredited_voters.state",
        "fields.accredited_voters.bbox",
        "fields.accredited_voters.ink",
        "fields.accredited_voters.figure_word_agreement",
        "fields.accredited_voters.note",
        "fields.total_valid",
        "fields.total_valid.value",
        "fields.total_valid.value_words",
        "fields.total_valid.state",
        "fields.total_valid.bbox",
        "fields.total_valid.ink",
        "fields.total_valid.figure_word_agreement",
        "fields.total_valid.note",
        "fields.rejected",
        "fields.rejected.value",
        "fields.rejected.value_words",
        "fields.rejected.state",
        "fields.rejected.bbox",
        "fields.rejected.ink",
        "fields.rejected.figure_word_agreement",
        "fields.rejected.note",
        "fields.total_cast",
        "fields.total_cast.value",
        "fields.total_cast.value_words",
        "fields.total_cast.state",
        "fields.total_cast.bbox",
        "fields.total_cast.ink",
        "fields.total_cast.figure_word_agreement",
        "fields.total_cast.note",
        "rows",
        "rows.position",
        "rows.party",
        "rows.party_printed",
        "rows.votes",
        "rows.state",
        "rows.bbox",
        "rows.ink",
        "rows.note",
        "checks",
        "checks.rows_sum_matches_total_valid",
        "checks.valid_plus_rejected_matches_cast",
        "checks.cast_within_accredited",
        "status",
        "annotations",
        "annotations.annotator_id",
        "annotations.pass",
        "annotations.started_at",
        "annotations.finished_at",
        "annotations.minutes",
        "annotations.tool_version",
        "double_annotated",
        "adjudication",
        "adjudication.required",
        "adjudication.adjudicator_id",
        "adjudication.decided_at",
        "adjudication.final_source",
        "adjudication.disagreements",
        "adjudication.disagreements.item",
        "adjudication.disagreements.pass1",
        "adjudication.disagreements.pass2",
        "adjudication.disagreements.resolution",
        "adjudication.disagreements.reason",
        "transformations",
        "transformations.type",
        "transformations.params",
        "transformations.donor_sheet_id",
        "notes",
    )
)

# transformations.params is a free-form object in the schema, so
# descendants of it are admitted in allowlist_problems(); every
# other path, including fields.<name> leaves, must match exactly.

# Answer-shaped string values (rule 3, T901 finding 2): an explicit
# ANSWER KEY marker, a ground-truth/gt/gold/verdict votes assignment,
# or a JSON-style payload key. Separator form (votes:) and prose
# form (votes 41) both refuse when a number follows the marker phrase
# (T915). Plain prose that merely mentions groundTruthVotes (the
# committed notes do) or a marker phrase without a number matches
# none of these.
_ANSWER_VALUE_RE = re.compile(
    r"answer\s*[-_ ]?key"
    r"|ground\s*[-_ ]?\s*truth\s*(?:votes?)?\s*(?:[:=]|(?=\s+\d))"
    r"|(?:gt|gold|verdict|expected|reference)\s*[-_ ]?\s*votes?\s*(?:[:=]|(?=\s+\d))"
    r"|\"\s*(?:groundTruthVotes|ground_truth_votes|gt_?votes|goldVotes|verdictVotes|expectedVotes|referenceVotes)\s\"\s*:",
    re.IGNORECASE,
)

# Answer-key naming, matched on any key segment of a dotted path.
# groundtruth covers groundTruthVotes, ground_truth and ground truth
# once separators and case are normalised away; gt/gold cover gt_votes,
# gtVotes, goldVotes and gold.
_GROUND_RE = re.compile(r"groundtruth", re.IGNORECASE)
_GT_RE = re.compile(r"(?:^|[._])gt(?:[._]|$)|gt(?=[A-Z_])", re.IGNORECASE)
_GOLD_RE = re.compile(r"(?:^|[._])gold", re.IGNORECASE)


def _segments(path):
    return [seg for seg in path.split(".") if seg and not seg.isdigit()]


def is_answer_key_path(path):
    """True when any segment of a dotted key path names the answer key."""
    for seg in _segments(path):
        compact = re.sub(r"[^A-Za-z0-9]", "", seg)
        if _GROUND_RE.search(compact):
            return True
        if _GT_RE.search(seg) or _GT_RE.search(compact):
            return True
        if _GOLD_RE.search(seg) or _GOLD_RE.search(compact):
            return True
    return False


def key_paths(obj, prefix=""):
    """Distinct dotted key paths in obj, list indices collapsed."""
    paths = set()
    if isinstance(obj, dict):
        for key, value in obj.items():
            path = "%s.%s" % (prefix, key) if prefix else str(key)
            paths.add(path)
            paths |= key_paths(value, path)
    elif isinstance(obj, list):
        for item in obj:
            paths |= key_paths(item, prefix)
    return paths


def allowlist_problems(paths):
    """Rule 2 hits: every key path, at any depth, must be allowlisted.

    transformations.params is the one free-form subtree in the
    schema, so descendants of it are admitted; every other path,
    including a renamed top-level verdictVotes, must match exactly.
    """
    problems = []
    for path in sorted(paths):
        if path in ALLOWED_PATHS:
            continue
        if path.startswith("transformations.params"):
            continue
        problems.append("%s: path outside the allowed key paths" % path)
    return problems


def answer_value_problems(data):
    """Rule 3 hits: answer-shaped string values, with the real path.

    Walks every value (not only note fields) so the marker cannot
    hide in any string. List indices are kept, e.g. rows[0].note.
    """
    problems = []

    def walk(obj, where):
        if isinstance(obj, dict):
            for key, value in obj.items():
                walk(value, "%s.%s" % (where, key) if where else str(key))
        elif isinstance(obj, list):
            for index, item in enumerate(obj):
                walk(item, "%s[%d]" % (where, index))
        elif isinstance(obj, str) and _ANSWER_VALUE_RE.search(obj):
            problems.append(
                "%s: answer-shaped value (answer-key marker)" % where
            )

    walk(data, "")
    return problems


def scan_file(path):
    """Return (key_count, hits) for one .label.json file."""
    data = json.loads(path.read_text(encoding="utf-8"))
    paths = key_paths(data)
    hits = sorted(p for p in paths if is_answer_key_path(p))
    hits.extend(allowlist_problems(paths))
    hits.extend(answer_value_problems(data))
    return len(paths), hits


def find_label_files(directory):
    return sorted(directory.rglob("*.label.json")) if directory.is_dir() else []


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--records-full-dir",
        default=os.environ.get("RECORDS_FULL_DIR") or None,
        help="first tree (default docs/evidence/records-full in a checkout)",
    )
    parser.add_argument(
        "--labels-dir",
        default=os.environ.get("LABELS_DIR") or None,
        help="second tree (default labels/sentinel3/records in a checkout)",
    )
    parser.add_argument(
        "dirs",
        nargs="*",
        help="optional positional trees overriding both defaults",
    )
    args = parser.parse_args(argv)

    # Explicitness tracks provenance: a value from the command line or
    # RECORDS_FULL_DIR / LABELS_DIR is REQUIRED (exit 2 when missing);
    # the built-in defaults are covered when absent, but see the
    # zero-file refusal below. Positional dirs are always explicit.
    # The parser defaults already fold the env vars in, matching the
    # patch semantics where env is explicit too.
    explicit_records = args.records_full_dir is not None
    explicit_labels = args.labels_dir is not None

    covered = []
    trees = []
    if args.dirs:
        trees = [(Path(d), True) for d in args.dirs]
    else:
        first = args.records_full_dir or (str(DEFAULT_RECORDS_FULL) if DEFAULT_RECORDS_FULL else None)
        second = args.labels_dir or (str(DEFAULT_LABELS) if DEFAULT_LABELS else None)
        if first:
            trees.append((Path(first), explicit_records))
        if second:
            trees.append((Path(second), explicit_labels))
        if not trees:
            print("check-labelkeys: error: no tree given and no committed tree found (installed wheel); pass a positional DIR or --records-full-dir DIR", file=sys.stderr)
            return 2

    # Refuse an explicitly named tree that cannot be read before any
    # scanning. Exit 2 matches check_c3/check_c4/check_trees.
    for tree, is_required in trees:
        if is_required and not tree.is_dir():
            print(
                "check-labelkeys: error: required directory does not "
                "exist: %s" % tree,
                file=sys.stderr,
            )
            return 2

    files = 0
    hits_total = 0
    for tree, is_required in trees:
        if not tree.is_dir():
            covered.append(tree)
            continue
        for path in find_label_files(tree):
            files += 1
            try:
                count, hits = scan_file(path)
            except (OSError, ValueError) as exc:
                hits_total += 1
                print("%s keys=unreadable HIT unreadable: %s" % (path, exc))
                continue
            hits_total += len(hits)
            if hits:
                print(
                    "%s keys=%d HIT %s"
                    % (path, count, "; ".join(hits))
                )
            else:
                print("%s keys=%d OK" % (path, count))

    if covered:
        for tree in covered:
            print(
                "REQUIRED-or-covered %s (no such directory; the %d "
                "records-full siblings were checked instead)"
                % (tree, files)
            )

    if files == 0:
        checked = ", ".join(str(t) for t, _ in trees) or "(no trees)"
        print(
            "check-labelkeys: error: no .label.json files found in any "
            "checked directory: %s" % checked,
            file=sys.stderr,
        )
        return 2

    print("SUMMARY files=%d hits=%d" % (files, hits_total))
    return 1 if hits_total else 0


if __name__ == "__main__":
    sys.exit(main())
