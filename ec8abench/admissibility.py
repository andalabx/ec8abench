"""Admissibility checks for EC8A-Sentinel sheet manifests.

Codifies, as executable rules, the four admissibility conditions fixed in
``docs/LABEL_INVENTORY.md`` section 1 and applied by hand in
``docs/SENTINEL_ADMISSIBILITY.md`` (T355):

    C1p  real photograph or scan: image bytes in hand
    C1f  ... of a completed INEC EC8A form: the page actually read
    C2   values transcribed by a human from that image
    C3   full label record
    C4   not a copy of a sheet already counted (set-level, T368)

Each ``check_*`` function takes one sheet record and returns a ``CheckResult``:
pass/fail plus a reason string naming exactly what was, or was not, found. The
decision rule is the one T355 fixed: a condition that cannot be evidenced is not
met. A URL is not an image, a filename is not a reading, and a third-party
assertion is not an annotation pass.

Conditions are judged in the order C1p, C1f, C2, C3. C4 is the one set-level
condition -- it needs every row at once -- so it is not part of
``evaluate_row``; call ``check_c4(rows)`` over the whole set. It returns the same
``CheckResult`` shape, with ``condition == "C4"``.

C4's decisive keys are the ones that name a sheet or a polling unit:
``sheet_id``, ``filename``, ``imageUrl``, ``puCode`` and the
file. A collision on any of them means two records describe
the same page. When image bytes are in hand (``img_dir``), the SHA-256 of the
bytes is a sixth key, which catches one file stored twice under two names.
Equality of the vote vector alone is *not* decisive: two different polling units
can record identical counts -- on a 15-party ballot, many small units tie -- so a
vote-vector tie across distinct PU codes is reported as a notice, not as a
duplicate. A genuine copy shares the PU identity as well, because the PU code is
printed on the page it copied.

Read-only: opens local image files, reads EXIF, hashes bytes, validates against
``schema/sheet_label.schema.json``. No download, no model call, no OCR, no
network request.

Record contract (every key optional; absence is a failure, never a crash):

    filename          str   local image basename, resolved under the image dir
    imageUrl          str   provenance pointer only; never evidence for C1p
    groundTruthVotes  dict  party -> int
    form_read         dict  {"form_code": "EC8A", "header_identified": true,
                            "rows_filled_observed": true, "read_at": <iso>}
    label             dict  a full sheet_label record, validated as-is by C3

A record that carries label keys at the top level (``label_version``,
``image``, ``annotations``, ...) is itself read as a label. Otherwise C2 and C3
read a faithful projection of the manifest row: sheet_id from the filename
stem, context.pu_code, and one row per party vote. That projection is what T355
validated to 43 schema errors per sheet.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
from pathlib import Path
from typing import Any, Dict, List, NamedTuple, Optional, Tuple

try:
    from PIL import Image
    from PIL.ExifTags import TAGS
except ImportError:  # pragma: no cover - Pillow is an optional extra
    Image = None
    TAGS = {}

try:
    import jsonschema
except ImportError:  # pragma: no cover - exercised only on a broken install
    jsonschema = None

__all__ = [
    "CheckResult",
    "check_c1p",
    "check_c1f",
    "check_c2",
    "check_c3",
    "check_c4",
    "duplicate_report",
    "evaluate_row",
    "evaluate_manifest",
    "label_view",
    "summarise",
    "main",
]

def _default_schema_path() -> Path:
    """Resolve the bundled schema, keeping the source-tree path as a fallback.

    The schema ships inside the ``ec8abench`` package at
    ``schema/sheet_label.schema.json`` so an installed wheel can validate
    without a source checkout. ``importlib.resources`` is the primary
    resolution; the repository-root ``schema/`` tree is kept as a fallback
    for a checkout that predates the bundled copy.
    """
    try:
        from importlib import resources

        bundled = resources.files(__package__ or "ec8abench") / "schema" / "sheet_label.schema.json"
        if bundled.is_file():
            return Path(str(bundled))
    except Exception:  # pragma: no cover - importlib.resources is stdlib on py39+
        pass
    return Path(__file__).resolve().parent.parent / "schema" / "sheet_label.schema.json"


DEFAULT_SCHEMA = _default_schema_path()

LABEL_KEYS = (
    "label_version", "created_at", "image", "quality", "fields",
    "checks", "status", "annotations",
)
ANNOTATION_REQUIRED = ("annotator_id", "pass", "started_at", "finished_at", "tool_version")

# The canonical row shape, fixed by T777. One row is one party line transcribed
# from the page: where it sits (position), what it names (party), the count
# (votes), whether the cell was read (state), where on the page it was read
# (bbox), what made the mark (ink) and how it was read (note). A row that lacks
# one of these, or carries a key outside them, came from another file rather
# than from a reading of this page -- ``ink_hand`` folded out of a source sheet,
# a ``ground_truth_position_*`` copied along with it -- and C2 must not pass it.
ROW_KEYS = ("position", "party", "votes", "state", "bbox", "ink", "note")

# ``party_printed`` is the party name as printed on the form: a key the
# published schema declares (schema/sheet_label.schema.json, rows.items) and the
# canonical example uses (docs/examples/example_label.json, all five rows). It is
# tolerated but not required, so the seven above are the shape and this key is
# not an extra one.
ROW_KEYS_TOLERATED = ("party_printed",)

# A row the annotator did not read -- state UNREAD, ABSENT or CONFLICT -- has no
# mark on the page, so it has no box and no ink medium to name. Demanding
# ``bbox``/``ink`` of it forces a blank cell to carry coordinates it does not
# have, which is the same error as reading a blank as zero, and the published
# schema already makes ``bbox`` required only for PRESENT. The two keys are
# therefore required of a transcribed row and optional otherwise; ``note`` stays
# required everywhere, because the reason a cell went unread is evidence too.
ROW_KEYS_BLANK = tuple(key for key in ROW_KEYS if key not in ("bbox", "ink"))

# Any key named for the ground truth, at row or record level. Matched on the key
# name, case-insensitively, anywhere in the name: ``groundTruthVotes``,
# ``ground_truth_position_1`` and ``ground truth`` all count, because all three
# are the answer key arriving in the record.
GROUND_TRUTH_KEY_RE = re.compile(r"ground[_ ]?truth", re.IGNORECASE)


class CheckResult(NamedTuple):
    """One condition's verdict for one sheet."""

    condition: str
    passed: bool
    reason: str

    @property
    def status(self) -> str:
        return "PASS" if self.passed else "FAIL"


def _fail(condition: str, reason: str) -> CheckResult:
    return CheckResult(condition, False, reason)


def _pass(condition: str, reason: str) -> CheckResult:
    return CheckResult(condition, True, reason)


def _nonempty_str(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def label_view(row: Dict[str, Any]) -> Dict[str, Any]:
    """Return the label-shaped view of one record, without inventing evidence."""
    nested = row.get("label")
    if isinstance(nested, dict):
        return nested
    if any(key in row for key in LABEL_KEYS):
        return row
    votes = row.get("groundTruthVotes")
    if not isinstance(votes, dict):
        votes = {}
    filename = row.get("filename")
    sheet_id = str(filename).rsplit(".", 1)[0] if _nonempty_str(filename) else str(row.get("id", ""))
    return {
        "sheet_id": sheet_id,
        "context": {"pu_code": row.get("puCode")},
        "rows": [{"party": party, "votes": count} for party, count in votes.items()],
    }


def _bbox(value: Any) -> bool:
    return (
        isinstance(value, list)
        and len(value) == 4
        and all(isinstance(v, int) and not isinstance(v, bool) and v >= 0 for v in value)
        and value[2] > 0
        and value[3] > 0
    )


# ---------------------------------------------------------------------------
# C1p: real photograph or scan, image bytes in hand
# ---------------------------------------------------------------------------


def check_c1p(row: Dict[str, Any], img_dir: Any = ".") -> CheckResult:
    """Pass only when a local image file exists, opens, and carries camera EXIF."""
    filename = row.get("filename")
    if not _nonempty_str(filename):
        return _fail("C1p", "no filename in the record, so no local image bytes can be resolved")

    path = Path(img_dir) / filename
    if not path.is_file():
        url_note = ""
        if _nonempty_str(row.get("imageUrl")):
            url_note = "; the imageUrl is a URL, not image bytes in hand"
        return _fail("C1p", "no image bytes: %s is not present under %s%s" % (filename, Path(img_dir), url_note))

    try:
        with Image.open(path) as image:
            width, height = image.size
            exif = image.getexif()
            top = {TAGS.get(key, key): value for key, value in exif.items()}
            sub = {TAGS.get(key, key): value for key, value in exif.get_ifd(0x8769).items()}
    except Exception as exc:  # unreadable or not an image
        return _fail("C1p", "image at %s could not be decoded: %s: %s" % (path, type(exc).__name__, exc))

    if width < 1 or height < 1:
        return _fail("C1p", "image at %s has no usable pixel dimensions (%dx%d)" % (path, width, height))

    make = str(top.get("Make") or "").strip("\x00").strip()
    model = str(top.get("Model") or "").strip("\x00").strip()
    captured = sub.get("DateTimeOriginal") or top.get("DateTime")
    device = " ".join(part for part in (make, model) if part) or "unknown device"

    if not _nonempty_str(captured):
        return _fail(
            "C1p",
            "image at %s is readable (%dx%d) but carries no EXIF DateTimeOriginal; "
            "a camera capture cannot be evidenced" % (path, width, height),
        )
    if not (make or model):
        return _fail(
            "C1p",
            "image at %s is readable (%dx%d, captured %s) but names no camera Make or "
            "Model in EXIF; a photograph cannot be evidenced" % (path, width, height, captured),
        )

    return _pass(
        "C1p",
        "image bytes in hand: %s, %dx%d, %s, DateTimeOriginal %s, sha256 %s"
        % (path, width, height, device, captured, _sha256(path)),
    )


# ---------------------------------------------------------------------------
# C1f: ... of a completed INEC EC8A form
# ---------------------------------------------------------------------------


def check_c1f(row: Dict[str, Any], photo_in_hand: bool = False) -> CheckResult:
    """Pass only when the record shows the page was read, identified and filled."""
    record = row.get("form_read")
    if not isinstance(record, dict):
        if photo_in_hand:
            return _fail(
                "C1f",
                "no page reading recorded: the image is in hand but the form header was never "
                "identified as EC8A and row completion was never observed",
            )
        return _fail(
            "C1f",
            "no page reading recorded: the page was never read, so EC8A identity and "
            "completion are unverified; a filename and an imageUrl are not a reading",
        )

    problems: List[str] = []
    form_code = record.get("form_code")
    if form_code != "EC8A":
        if _nonempty_str(form_code):
            problems.append("form_code is %r, not exactly 'EC8A'" % form_code)
        else:
            problems.append("form_code absent")
    if record.get("header_identified") is not True:
        problems.append("header_identified is not true")
    if record.get("rows_filled_observed") is not True:
        problems.append("rows_filled_observed is not true")
    if not _nonempty_str(record.get("read_at")):
        problems.append("read_at absent")

    if problems:
        return _fail("C1f", "form_read incomplete: " + "; ".join(problems))

    return _pass(
        "C1f",
        "page read: EC8A header identified, filled rows observed, read_at %s" % record["read_at"],
    )


# ---------------------------------------------------------------------------
# C2: values transcribed by a human from that image
# ---------------------------------------------------------------------------
#
# The contract, fixed by T426 and tested in tests/test_c2_contract.py: every
# annotation pass carries annotator_id, pass, started_at, finished_at and
# tool_version, and every transcribed value -- field or party row -- carries a
# bbox. A record missing any one of the six fails here and names the item.


def _annotation_label(entry: Dict[str, Any]) -> str:
    who = entry.get("annotator_id")
    number = entry.get("pass")
    return "%s pass %s" % (who, number)


def _unboxed_values(label: Dict[str, Any]) -> Tuple[int, int, List[str]]:
    """Return (total transcribed values, boxed count, unboxed locations)."""
    total = 0
    boxed = 0
    unboxed: List[str] = []

    fields = label.get("fields")
    if isinstance(fields, dict):
        for name, entry in fields.items():
            if not isinstance(entry, dict):
                continue
            if entry.get("state") == "ABSENT":
                continue
            if entry.get("value") is None:
                continue
            total += 1
            if _bbox(entry.get("bbox")):
                boxed += 1
            else:
                unboxed.append("fields.%s.bbox" % name)

    rows = label.get("rows")
    if isinstance(rows, list):
        for index, entry in enumerate(rows):
            if not isinstance(entry, dict):
                continue
            if entry.get("state") == "ABSENT":
                continue
            if entry.get("votes") is None:
                continue
            total += 1
            if _bbox(entry.get("bbox")):
                boxed += 1
            else:
                unboxed.append("rows[%d].bbox" % index)

    return total, boxed, unboxed


def _render_positions(entries: List[Tuple[int, Any]]) -> str:
    """Name rows the way the sheet numbers them, runs of positions collapsed.

    ``[(0, 1), (1, 2), (2, 3)]`` reads as ``position 1-3``. A row with no usable
    ``position`` is named by its index, so nothing is silently skipped.
    """
    numbers: List[int] = []
    unnamed: List[str] = []
    for index, position in entries:
        if isinstance(position, int) and not isinstance(position, bool):
            numbers.append(position)
        else:
            unnamed.append("rows[%d] (no position)" % index)

    runs: List[str] = []
    ordered = sorted(set(numbers))
    start = previous = None
    for number in ordered:
        if start is None:
            start = previous = number
            continue
        if number == previous + 1:
            previous = number
            continue
        runs.append(str(start) if start == previous else "%d-%d" % (start, previous))
        start = previous = number
    if start is not None:
        runs.append(str(start) if start == previous else "%d-%d" % (start, previous))

    shown = runs[:8]
    if len(runs) > 8:
        shown.append("...")
    shown.extend(unnamed[:8])
    if len(unnamed) > 8:
        shown.append("...")
    count = len(numbers) + len(unnamed)
    head = "position " if count == 1 else "positions "
    return head + ", ".join(shown)


def _row_shape_problems(label: Dict[str, Any]) -> List[str]:
    """Return one reason per distinct way the rows depart from the canonical shape."""
    rows = label.get("rows")
    if rows is None:
        return []
    if not isinstance(rows, list):
        return ["rows is %s, not a list of row objects" % type(rows).__name__]

    allowed = ROW_KEYS + ROW_KEYS_TOLERATED
    problems: List[str] = []
    groups: Dict[Tuple[Tuple[str, ...], Tuple[str, ...]], List[Tuple[int, Any]]] = {}
    for index, entry in enumerate(rows):
        if not isinstance(entry, dict):
            problems.append("rows[%d] is not an object" % index)
            continue
        required = ROW_KEYS if entry.get("state") == "PRESENT" else ROW_KEYS_BLANK
        missing = tuple(key for key in required if key not in entry)
        extra = tuple(key for key in entry if key not in allowed)
        if missing or extra:
            groups.setdefault((missing, extra), []).append((index, entry.get("position")))

    for (missing, extra), entries in groups.items():
        detail: List[str] = []
        if missing:
            detail.append("missing " + ", ".join(missing))
        if extra:
            detail.append("carries %s, not a canonical key" % ", ".join(extra))
        problems.append("%s: %s" % (_render_positions(entries), "; ".join(detail)))
    return problems


def _ground_truth_key_problems(record: Dict[str, Any], label: Dict[str, Any]) -> List[str]:
    """Return every key whose name says it came from the answer key, not the page."""
    problems: List[str] = []
    seen = set()
    containers = [("record", record)]
    if label is not record:
        containers.append(("label", label))
    for where, container in containers:
        if not isinstance(container, dict):
            continue
        for key in container:
            if not GROUND_TRUTH_KEY_RE.search(str(key)):
                continue
            text = "%s-level key %r names ground truth" % (where, key)
            if text not in seen:
                seen.add(text)
                problems.append(text)

    rows = label.get("rows")
    if isinstance(rows, list):
        for index, entry in enumerate(rows):
            if not isinstance(entry, dict):
                continue
            hits = [key for key in entry if GROUND_TRUTH_KEY_RE.search(str(key))]
            if hits:
                problems.append(
                    "%s: key %s names ground truth"
                    % (_render_positions([(index, entry.get("position"))]),
                       ", ".join(repr(key) for key in hits))
                )
    return problems


def check_c2(row: Dict[str, Any]) -> CheckResult:
    """Pass only on canonical transcription rows, a complete human pass, and a bbox everywhere.

    Three gates, in this order: no key may name the ground truth at row or record
    level; every row must carry exactly the canonical shape (``ROW_KEYS``, plus
    the tolerated ``party_printed``); every annotation pass must be complete and
    every transcribed value boxed. The first two are provenance gates -- they ask
    where the values came from, not only whether they are boxed -- because a row
    folded out of a source file can carry a plausible bbox and still not be a
    transcription of this page.
    """
    label = label_view(row)
    annotations = label.get("annotations")

    problems: List[str] = []
    problems.extend(_ground_truth_key_problems(row, label))
    problems.extend(_row_shape_problems(label))

    passes = 0
    if not isinstance(annotations, list) or not annotations:
        problems.append(
            "no annotation pass recorded (no annotator_id, pass number, start/finish "
            "timestamps or tool_version)"
        )
    else:
        for index, entry in enumerate(annotations):
            if not isinstance(entry, dict):
                problems.append("annotations[%d] is not an object" % index)
                continue
            missing = [key for key in ANNOTATION_REQUIRED if not _is_present(entry.get(key))]
            if "pass" not in missing and entry.get("pass") not in (1, 2):
                missing.append("pass (must be 1 or 2)")
            if missing:
                problems.append("annotations[%d] missing %s" % (index, ", ".join(missing)))
            else:
                passes += 1

    total, boxed, unboxed = _unboxed_values(label)
    if unboxed:
        sample = ", ".join(unboxed[:3])
        if len(unboxed) > 3:
            sample += ", ..."
        problems.append(
            "%d of %d transcribed values carry no bbox (e.g. %s)" % (len(unboxed), total, sample)
        )

    if problems:
        return _fail("C2", "; ".join(problems))

    names = ", ".join(_annotation_label(entry) for entry in annotations)
    return _pass(
        "C2",
        "human transcription evidenced: %d complete annotation pass(es) (%s); "
        "%d of %d transcribed values carry a bbox" % (passes, names, boxed, total),
    )


def _is_present(value: Any) -> bool:
    if isinstance(value, str):
        return bool(value.strip())
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return True
    return value is not None


# ---------------------------------------------------------------------------
# C3: full label record
# ---------------------------------------------------------------------------


def _validator(schema_path: Any = None):
    if jsonschema is None:
        raise RuntimeError("jsonschema is required for C3; install jsonschema")
    path = Path(schema_path) if schema_path else DEFAULT_SCHEMA
    with open(path, encoding="utf-8") as fh:
        schema = json.load(fh)
    return schema, jsonschema.Draft202012Validator(schema)


def check_c3(
    row: Dict[str, Any],
    schema_path: Any = None,
    validator: Any = None,
    schema: Optional[Dict[str, Any]] = None,
) -> CheckResult:
    """Pass only when the label view validates against the published schema."""
    if validator is None or schema is None:
        schema, validator = _validator(schema_path)

    label = label_view(row)
    errors = sorted(validator.iter_errors(label), key=lambda err: list(err.path))
    if not errors:
        return _pass("C3", "full label record: schema-valid against %s (0 errors)" % _schema_label(schema_path))

    required = schema.get("required") or []
    missing = [key for key in required if key not in label]
    if missing:
        detail = "%d of %d required blocks absent (%s)" % (
            len(missing), len(required), ", ".join(missing),
        )
    else:
        first = errors[0]
        where = "/".join(str(part) for part in first.path) or "<root>"
        detail = "first error at %s: %s" % (where, first.message[:160])

    return _fail("C3", "schema-invalid: %d error(s); %s" % (len(errors), detail))


def _schema_label(schema_path: Any = None) -> str:
    if schema_path:
        return str(schema_path)
    return str(DEFAULT_SCHEMA)


# ---------------------------------------------------------------------------
# C4: not a copy of a sheet already counted (set-level)
# ---------------------------------------------------------------------------

IDENTITY_KEYS = ("sheet_id", "filename", "puCode", "imageUrl", "pu_identity")
BYTE_KEY = "image_sha256"
KEY_LABELS = {
    "sheet_id": "sheet_id",
    "filename": "filename",
    "puCode": "puCode",
    "imageUrl": "imageUrl",
    "pu_identity": "(lga, ward, puName)",
    BYTE_KEY: "image sha256",
}
VOTE_KEY = "votes"


def _text(value: Any) -> Optional[str]:
    return value.strip() if _nonempty_str(value) else None


def _vote_vector(row: Dict[str, Any], label: Dict[str, Any]) -> Optional[Tuple[Tuple[str, int], ...]]:
    """Return the recorded counts as a sorted tuple, or None if none are recorded."""
    pairs: List[Tuple[str, int]] = []
    entries = label.get("rows")
    if isinstance(entries, list):
        for entry in entries:
            if not isinstance(entry, dict):
                continue
            count = entry.get("votes")
            if isinstance(count, bool) or not isinstance(count, int):
                continue
            pairs.append((str(entry.get("party")), count))
    if not pairs:
        votes = row.get("groundTruthVotes")
        if isinstance(votes, dict):
            for party, count in votes.items():
                if isinstance(count, bool) or not isinstance(count, int):
                    continue
                pairs.append((str(party), count))
    return tuple(sorted(pairs)) if pairs else None


def _sheet_keys(
    row: Dict[str, Any], img_dir: Any = None, hashes: Optional[Dict[str, str]] = None
) -> Dict[str, Any]:
    """Return the C4 identity keys of one record; an absent key is None, not a guess."""
    label = label_view(row)
    sheet_id = _text(label.get("sheet_id")) or _text(row.get("sheet_id")) or _text(row.get("id"))
    pu = tuple(_text(row.get(name)) for name in ("lga", "ward", "puName"))
    filename = _text(row.get("filename"))
    digest = None
    if img_dir is not None and filename:
        path = Path(img_dir) / filename
        if path.is_file():
            if hashes is not None and str(path) in hashes:
                digest = hashes[str(path)]
            else:
                try:
                    digest = _sha256(path)
                except OSError as exc:
                    raise ValueError(
                        "image at %s exists but could not be hashed for C4: %s" % (path, exc)
                    )
                if hashes is not None:
                    hashes[str(path)] = digest
    return {
        "sheet_id": sheet_id,
        "filename": filename,
        "puCode": _text(row.get("puCode")),
        "imageUrl": _text(row.get("imageUrl")),
        "pu_identity": pu if all(part is not None for part in pu) else None,
        BYTE_KEY: digest,
        VOTE_KEY: _vote_vector(row, label),
    }


def _row_name(index: int, row: Dict[str, Any]) -> str:
    for key in ("filename", "sheet_id", "id"):
        if _nonempty_str(row.get(key)):
            return "row %d (%s)" % (index, row[key])
    return "row %d" % index


def duplicate_report(
    rows: List[Dict[str, Any]], prior_ids: Any = (), img_dir: Any = None
) -> Dict[str, Any]:
    """Return the structured C4 evidence for a whole set of records.

    ``prior_ids`` are the ``sheet_id`` values already counted in other label sets
    (``docs/LABEL_INVENTORY.md`` section 3). A sentinel id matching one of them is
    a cross-set duplicate even if the set is internally unique.

    ``img_dir`` is optional. When given, any row whose image is on disk is also
    keyed on the SHA-256 of the bytes, which catches one file stored twice under
    two names. Rows without bytes get no byte key and are not penalised for it.
    """
    if not isinstance(rows, list):
        raise ValueError("C4 needs the whole set: pass a list of sheet records")

    key_names = IDENTITY_KEYS + (BYTE_KEY,)
    hashes: Dict[str, str] = {}
    keys = [_sheet_keys(row, img_dir, hashes) for row in rows]
    names = [_row_name(index, row) for index, row in enumerate(rows)]

    groups: Dict[Tuple[str, Any], List[int]] = {}
    for index, keymap in enumerate(keys):
        for name in key_names:
            value = keymap[name]
            if value is None:
                continue
            groups.setdefault((name, value), []).append(index)

    duplicates = [
        {"key": name, "value": value, "rows": indices,
         "names": [names[index] for index in indices]}
        for (name, value), indices in groups.items()
        if len(indices) > 1
    ]
    duplicates.sort(key=lambda item: (item["rows"], item["key"]))

    vote_groups: Dict[Tuple[Tuple[str, int], ...], List[int]] = {}
    for index, keymap in enumerate(keys):
        if keymap[VOTE_KEY] is not None:
            vote_groups.setdefault(keymap[VOTE_KEY], []).append(index)
    vote_ties = [
        {"rows": indices, "names": [names[index] for index in indices]}
        for indices in vote_groups.values()
        if len(indices) > 1
    ]
    vote_ties.sort(key=lambda item: item["rows"])

    prior = {_text(value) for value in (prior_ids or ())}
    prior.discard(None)
    cross_set = [
        {"sheet_id": keymap["sheet_id"], "row": index, "name": names[index]}
        for index, keymap in enumerate(keys)
        if keymap["sheet_id"] is not None and keymap["sheet_id"] in prior
    ]

    key_counts = {}
    for name in key_names + (VOTE_KEY,):
        present = [keymap[name] for keymap in keys if keymap[name] is not None]
        key_counts[name] = {"present": len(present), "distinct": len(set(present))}

    unidentified = [names[index] for index, keymap in enumerate(keys)
                    if all(keymap[name] is None for name in IDENTITY_KEYS)]

    return {
        "sheets": len(rows),
        "names": names,
        "keys": keys,
        "duplicates": duplicates,
        "cross_set": cross_set,
        "vote_ties": vote_ties,
        "key_counts": key_counts,
        "prior_ids": len(prior),
        "unidentified": unidentified,
    }


def check_c4(
    rows: List[Dict[str, Any]], prior_ids: Any = (), img_dir: Any = None
) -> CheckResult:
    """Pass only when no record in the set copies another, or an already-counted sheet."""
    try:
        report = duplicate_report(rows, prior_ids, img_dir)
    except ValueError as exc:
        return _fail("C4", "set-level check could not run: %s" % exc)

    if not report["sheets"]:
        return _fail("C4", "no records in the set, so uniqueness cannot be evidenced")

    if report["unidentified"]:
        return _fail(
            "C4",
            "uniqueness cannot be evidenced: %s carries no sheet_id, filename, puCode "
            "or PU name" % ", ".join(report["unidentified"]),
        )

    problems: List[str] = []
    for group in report["duplicates"]:
        value = group["value"]
        if group["key"] == BYTE_KEY:
            value = str(value)[:16] + "..."
        problems.append(
            "%s share %s %r" % (" and ".join(group["names"]), KEY_LABELS[group["key"]], value)
        )
    for entry in report["cross_set"]:
        problems.append(
            "%s reuses sheet_id %r, which is already counted in another label set"
            % (entry["name"], entry["sheet_id"])
        )

    if problems:
        sample = "; ".join(problems[:5])
        if len(problems) > 5:
            sample += "; ... (%d more)" % (len(problems) - 5)
        return _fail(
            "C4",
            "copy counted twice: %d duplicate group(s) and %d cross-set collision(s) "
            "over %d record(s): %s"
            % (len(report["duplicates"]), len(report["cross_set"]), report["sheets"], sample),
        )

    counts = report["key_counts"]
    return _pass(
        "C4",
        "no copy in the set: %d of %d distinct on %s; image bytes hashed for %d, "
        "%d distinct; no collision with %d already-counted id(s); %d vote-vector "
        "tie(s) across distinct polling units"
        % (
            counts["sheet_id"]["distinct"], report["sheets"],
            ", ".join(
                "%s %d/%d" % (KEY_LABELS[name], counts[name]["distinct"], report["sheets"])
                for name in IDENTITY_KEYS
            ),
            counts[BYTE_KEY]["present"], counts[BYTE_KEY]["distinct"],
            report["prior_ids"],
            len(report["vote_ties"]),
        ),
    )


# ---------------------------------------------------------------------------
# Row, manifest and summary
# ---------------------------------------------------------------------------


def evaluate_row(
    row: Dict[str, Any],
    img_dir: Any = ".",
    schema_path: Any = None,
    validator: Any = None,
    schema: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """Judge one record against C1p, C1f, C2 and C3, in that order."""
    c1p = check_c1p(row, img_dir)
    checks = [
        c1p,
        check_c1f(row, photo_in_hand=c1p.passed),
        check_c2(row),
        check_c3(row, schema_path=schema_path, validator=validator, schema=schema),
    ]
    first = next((check for check in checks if not check.passed), None)
    return {
        "sheet": row.get("filename") or row.get("sheet_id") or row.get("id"),
        "checks": checks,
        "verdict": "Rejected" if first else "Admissible",
        "first_fail": first.condition if first else None,
        "reason": first.reason if first else "all four conditions met",
    }


def evaluate_manifest(
    manifest_path: Any,
    img_dir: Any = None,
    schema_path: Any = None,
) -> Tuple[List[Dict[str, Any]], Dict[str, Any]]:
    """Evaluate every row of a JSON manifest. Returns (rows, summary)."""
    path = Path(manifest_path)
    with open(path, encoding="utf-8") as fh:
        rows = json.load(fh)
    if not isinstance(rows, list):
        raise ValueError("manifest must be a JSON list of sheet records: %s" % path)

    images = Path(img_dir) if img_dir else path.parent / "img"
    schema, validator = _validator(schema_path)
    results = [
        evaluate_row(row, images, schema_path=schema_path, validator=validator, schema=schema)
        for row in rows
    ]

    summary = summarise(results)
    summary["manifest"] = str(path)
    summary["image_dir"] = str(images)
    summary["schema"] = _schema_label(schema_path)
    summary["manifest_sha256"] = _sha256(path)
    return results, summary


def summarise(results: List[Dict[str, Any]]) -> Dict[str, Any]:
    first = {"C1p": 0, "C1f": 0, "C2": 0, "C3": 0}
    failures = {"C1p": 0, "C1f": 0, "C2": 0, "C3": 0}
    for result in results:
        if result["first_fail"]:
            first[result["first_fail"]] += 1
        for check in result["checks"]:
            if not check.passed:
                failures[check.condition] += 1
    admissible = sum(1 for result in results if result["verdict"] == "Admissible")
    return {
        "sheets": len(results),
        "admissible": admissible,
        "rejected": len(results) - admissible,
        "first_fail": first,
        "failures": failures,
    }


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def _print_table(results: List[Dict[str, Any]], summary: Dict[str, Any]) -> None:
    header = ("SHEET", "C1p", "C1f", "C2", "C3", "VERDICT", "FIRST", "REASON")
    rows = []
    for result in results:
        statuses = {check.condition: check.status for check in result["checks"]}
        rows.append((
            str(result["sheet"]),
            statuses["C1p"], statuses["C1f"], statuses["C2"], statuses["C3"],
            result["verdict"],
            result["first_fail"] or "-",
            result["reason"],
        ))

    widths = [len(header[index]) for index in range(len(header))]
    for row in rows:
        for index in range(len(header) - 1):
            widths[index] = max(widths[index], len(row[index]))

    def line(cells):
        parts = [cells[index].ljust(widths[index]) for index in range(len(header) - 1)]
        parts.append(cells[-1])
        return "  ".join(parts)

    print(line(header))
    for row in rows:
        print(line(row))

    first = summary["first_fail"]
    failures = summary["failures"]
    print(
        "SUMMARY sheets=%(sheets)d admissible=%(admissible)d rejected=%(rejected)d "
        "first_fail:C1p=%(c1p)d first_fail:C1f=%(c1f)d first_fail:C2=%(c2)d "
        "first_fail:C3=%(c3)d fail:C1p=%(fc1p)d fail:C1f=%(fc1f)d "
        "fail:C2=%(fc2)d fail:C3=%(fc3)d"
        % {
            "sheets": summary["sheets"],
            "admissible": summary["admissible"],
            "rejected": summary["rejected"],
            "c1p": first["C1p"], "c1f": first["C1f"], "c2": first["C2"], "c3": first["C3"],
            "fc1p": failures["C1p"], "fc1f": failures["C1f"],
            "fc2": failures["C2"], "fc3": failures["C3"],
        }
    )


def main(argv: Optional[List[str]] = None) -> int:
    import argparse

    parser = argparse.ArgumentParser(
        prog="admissibility",
        description=(
            "Rule sheet records against the EC8A admissibility conditions C1p, C1f, "
            "C2 and C3, and print one row per sheet."
        ),
    )
    parser.add_argument("manifest", help="JSON manifest: a list of sheet records")
    parser.add_argument("--img-dir", default=None,
                        help="directory holding local images (default: <manifest dir>/img)")
    parser.add_argument("--schema", default=None,
                        help="label JSON Schema (default: schema/sheet_label.schema.json)")
    parser.add_argument("--c4", action="store_true",
                        help="also run the set-level C4 duplicate check over all rows")
    parser.add_argument("--prior-ids", nargs="*", default=(),
                        help="sheet_id values already counted in other label sets (for C4)")
    args = parser.parse_args(argv)

    if not os.path.isfile(args.manifest):
        parser.error("manifest does not exist: %s" % args.manifest)

    try:
        results, summary = evaluate_manifest(args.manifest, args.img_dir, args.schema)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))

    print(
        "MANIFEST %s  rows=%d  sha256=%s  images=%s  schema=%s"
        % (summary["manifest"], summary["sheets"], summary["manifest_sha256"],
           summary["image_dir"], summary["schema"])
    )
    _print_table(results, summary)
    if args.c4:
        with open(args.manifest, encoding="utf-8") as fh:
            records = json.load(fh)
        img_dir = args.img_dir or str(Path(args.manifest).parent / "img")
        c4 = check_c4(records, prior_ids=args.prior_ids, img_dir=img_dir)
        report = duplicate_report(records, prior_ids=args.prior_ids, img_dir=img_dir)
        print("C4 %s  sheets=%d  duplicates=%d  cross_set=%d  vote_ties=%d  %s"
              % (c4.status, report["sheets"], len(report["duplicates"]),
                 len(report["cross_set"]), len(report["vote_ties"]), c4.reason))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
