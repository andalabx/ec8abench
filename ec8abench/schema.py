"""Minimal structural validator for NaijaOCR-Bench sheet labels.

This is not a general JSON Schema engine. It enforces the rules that matter for
the benchmark and that a schema file alone cannot enforce: state and value must
agree, every present value needs a bounding box, arithmetic checks must be
consistent with the status, and a double-annotated sheet must carry two
independent passes.

The JSON Schema at schema/sheet_label.schema.json is the published contract.
This module is the executable subset used by the labelling tool and the tests.
"""

from __future__ import annotations

import re
from typing import Any, Dict, List

FIELDS = ("accredited_voters", "total_valid", "rejected", "total_cast")
STATES = ("PRESENT", "UNREAD", "ABSENT", "CONFLICT")
BANDS = ("sharp", "blurry", "rotated", "low_light", "cropped")
ERAS = ("E1_2022_governorship", "E2_2023_general", "E3_mock_training")
SOURCES = ("S1", "S2", "S3", "S4", "S5", "S6", "S7")
STATUSES = ("COMPLETE", "INCOMPLETE", "ARITHMETIC_FAIL")
CHECKS = ("rows_sum_matches_total_valid", "valid_plus_rejected_matches_cast", "cast_within_accredited")

SHEET_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{2,63}$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")


class LabelError(ValueError):
    pass


def _require(cond: bool, msg: str, errors: List[str]) -> None:
    if not cond:
        errors.append(msg)


def _check_bbox(bbox: Any, where: str, errors: List[str]) -> None:
    _require(isinstance(bbox, list) and len(bbox) == 4, "%s: bbox must be [x,y,w,h]" % where, errors)
    if isinstance(bbox, list) and len(bbox) == 4:
        _require(all(isinstance(v, int) and v >= 0 for v in bbox), "%s: bbox must be non-negative ints" % where, errors)
        _require(bbox[2] > 0 and bbox[3] > 0, "%s: bbox must have positive width and height" % where, errors)


def validate_label(label: Dict[str, Any], strict: bool = True) -> List[str]:
    """Return a list of errors. Empty list means the label is valid."""
    errors: List[str] = []

    _require(isinstance(label, dict), "label must be an object", errors)
    if not isinstance(label, dict):
        return errors

    sheet_id = label.get("sheet_id")
    _require(isinstance(sheet_id, str) and bool(SHEET_ID_RE.match(sheet_id or "")),
             "sheet_id missing or malformed", errors)
    _require(isinstance(label.get("label_version"), str), "label_version missing", errors)

    image = label.get("image") or {}
    _require(isinstance(image.get("sha256"), str) and bool(SHA256_RE.match(image.get("sha256", ""))),
             "image.sha256 must be 64 lowercase hex characters", errors)
    _require(image.get("width") is None or isinstance(image.get("width"), int), "image.width must be int", errors)
    _require(image.get("source_id") in SOURCES, "image.source_id must be one of %s" % (SOURCES,), errors)

    context = label.get("context") or {}
    _require(context.get("form_era") in ERAS, "context.form_era must be one of %s" % (ERAS,), errors)
    _require(isinstance(context.get("state"), str) and context.get("state"), "context.state missing", errors)

    quality = label.get("quality") or {}
    _require(quality.get("band") in BANDS, "quality.band must be one of %s" % (BANDS,), errors)

    fields = label.get("fields") or {}
    for name in FIELDS:
        rec = fields.get(name)
        if not isinstance(rec, dict):
            errors.append("fields.%s missing" % name)
            continue
        state = rec.get("state")
        _require(state in STATES, "fields.%s.state invalid: %r" % (name, state), errors)
        value = rec.get("value")
        if state == "PRESENT":
            _require(isinstance(value, int) and not isinstance(value, bool) and value >= 0,
                     "fields.%s: PRESENT requires a non-negative int value" % name, errors)
            _check_bbox(rec.get("bbox"), "fields.%s" % name, errors)
        elif state in ("UNREAD", "ABSENT"):
            _require(value is None, "fields.%s: %s requires value null" % (name, state), errors)
        elif state == "CONFLICT":
            _require(value is None, "fields.%s: CONFLICT requires value null" % name, errors)
            _require(isinstance(rec.get("value_words"), str) and rec.get("value_words"),
                     "fields.%s: CONFLICT requires value_words" % name, errors)
            _check_bbox(rec.get("bbox"), "fields.%s" % name, errors)

    rows = label.get("rows")
    _require(isinstance(rows, list), "rows must be a list", errors)
    seen = set()
    if isinstance(rows, list):
        for i, row in enumerate(rows):
            where = "rows[%d]" % i
            _require(isinstance(row, dict), "%s must be an object" % where, errors)
            if not isinstance(row, dict):
                continue
            party = row.get("party")
            _require(isinstance(party, str) and party and party == party.upper(),
                     "%s.party must be an uppercase string" % where, errors)
            if isinstance(party, str):
                _require(party not in seen, "%s.party duplicated: %s" % (where, party), errors)
                seen.add(party)
            state = row.get("state")
            _require(state in STATES, "%s.state invalid" % where, errors)
            if state == "PRESENT":
                _require(isinstance(row.get("votes"), int) and not isinstance(row.get("votes"), bool)
                         and row.get("votes") >= 0, "%s: PRESENT requires non-negative int votes" % where, errors)
                _require("bbox" in row, "%s.bbox missing: C2 admits no transcribed row without a box" % where, errors)
                _check_bbox(row.get("bbox"), where, errors)
            elif state in ("UNREAD", "ABSENT"):
                _require(row.get("votes") is None, "%s: %s requires votes null" % (where, state), errors)

    checks = label.get("checks") or {}
    for c in CHECKS:
        _require(c in checks and (checks.get(c) is None or isinstance(checks.get(c), bool)),
                 "checks.%s must be true, false or null" % c, errors)

    status = label.get("status")
    _require(status in STATUSES, "status invalid", errors)

    if status in STATUSES and isinstance(fields, dict):
        any_unread = any((fields.get(f) or {}).get("state") == "UNREAD" for f in FIELDS)
        any_conflict = any((fields.get(f) or {}).get("state") == "CONFLICT" for f in FIELDS)
        row_unread = isinstance(rows, list) and any(r.get("state") == "UNREAD" for r in rows if isinstance(r, dict))
        if status == "COMPLETE":
            _require(not any_unread and not any_conflict and not row_unread,
                     "status COMPLETE contradicts an UNREAD or CONFLICT item", errors)
            _require(all(checks.get(c) is True for c in CHECKS),
                     "status COMPLETE requires all three checks true", errors)
        if status == "INCOMPLETE":
            _require(any_unread or any_conflict or row_unread,
                     "status INCOMPLETE requires at least one UNREAD or CONFLICT item", errors)
            _require(all(checks.get(c) is None for c in CHECKS),
                     "status INCOMPLETE requires null checks", errors)
        if status == "ARITHMETIC_FAIL":
            _require(not any_unread and not row_unread and not any_conflict,
                     "status ARITHMETIC_FAIL requires every item readable", errors)
            _require(any(checks.get(c) is False for c in CHECKS),
                     "status ARITHMETIC_FAIL requires at least one false check", errors)

    annotations = label.get("annotations")
    _require(isinstance(annotations, list) and len(annotations) >= 1,
             "annotations must list at least one pass", errors)
    if isinstance(annotations, list):
        passes = [a.get("pass") for a in annotations if isinstance(a, dict)]
        _require(len(passes) == len(set(passes)), "annotations contain a duplicate pass number", errors)
        for a in annotations:
            if not isinstance(a, dict):
                errors.append("annotation entry must be an object")
                continue
            _require(isinstance(a.get("annotator_id"), str) and a.get("annotator_id"),
                     "annotation annotator_id missing", errors)
            if "pass" not in a:
                errors.append("annotation pass missing")
            else:
                _require(a.get("pass") in (1, 2), "annotation pass must be 1 or 2", errors)
            for key in ("started_at", "finished_at", "tool_version"):
                _require(isinstance(a.get(key), str) and a.get(key),
                         "annotation %s missing" % key, errors)

    double = label.get("double_annotated")
    if double is True:
        passes = [a.get("pass") for a in (annotations or []) if isinstance(a, dict)]
        _require(1 in passes and 2 in passes, "double_annotated requires pass 1 and pass 2", errors)
        adjudication = label.get("adjudication") or {}
        _require(isinstance(adjudication.get("adjudicator_id"), str) and adjudication.get("adjudicator_id"),
                 "double_annotated requires adjudication.adjudicator_id", errors)
        _require(len({a.get("annotator_id") for a in (annotations or []) if isinstance(a, dict)}) == 2,
                 "double_annotated requires two distinct annotators", errors)
        _require(adjudication.get("adjudicator_id") not in
                 {a.get("annotator_id") for a in (annotations or []) if isinstance(a, dict)},
                 "adjudicator must not be one of the two annotators", errors)

    if strict:
        _require(isinstance(label.get("created_at"), str), "created_at missing", errors)

    return errors


def assert_valid(label: Dict[str, Any], strict: bool = True) -> None:
    errors = validate_label(label, strict=strict)
    if errors:
        raise LabelError("; ".join(errors))
