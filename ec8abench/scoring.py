"""Scoring for NaijaOCR-Bench.

Implements the five measures named in the plan, section 7:

  1. per-field exact match
  2. row-level F1
  3. sheet-level completeness
  4. arithmetic-detection precision and recall
  5. a calibration score for confidence

Design rules:

  * No third-party dependencies. Standard library only, so the harness runs
    on the CPU box and in CI without a lockfile.
  * Deterministic. No sampling, no randomness. Same inputs give the same
    bytes of output.
  * A refusal is scored, not excused. A prediction of UNREAD where the gold
    sheet is readable is an error, and a value where the gold sheet is
    unreadable is a hallucination.
  * Unknown is not failure. A missing arithmetic check is null, not false,
    so an INCOMPLETE sheet does not count as an arithmetic false alarm.

Entry point: score(predictions, golds) -> report dict.
"""

from __future__ import annotations

import json
import math
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple

FIELDS: Tuple[str, ...] = (
    "accredited_voters",
    "total_valid",
    "rejected",
    "total_cast",
)

STATUSES = ("COMPLETE", "INCOMPLETE", "ARITHMETIC_FAIL")
CHECKS = (
    "rows_sum_matches_total_valid",
    "valid_plus_rejected_matches_cast",
    "cast_within_accredited",
)

VALID_STATES = ("PRESENT", "UNREAD", "ABSENT")


# --------------------------------------------------------------------------
# Input helpers
# --------------------------------------------------------------------------

def normalise_int(value: Any) -> Optional[int]:
    """Return an int, or None for unread/absent.

    Accepts int, float with an integral value, and strings with commas or
    spaces (OCR and CSV both produce those). Rejects anything that is not a
    whole number, rather than coercing it: a value of "41O" is unread, not 410.
    """
    if value is None or value is False:
        return None
    if isinstance(value, bool):
        return int(value)
    if isinstance(value, int):
        return value
    if isinstance(value, float):
        if math.isfinite(value) and value.is_integer():
            return int(value)
        raise ValueError("non-integral numeric value: %r" % (value,))
    if isinstance(value, str):
        s = value.strip().replace(",", "").replace(" ", "").replace("\u00a0", "")
        if s == "" or s.upper() in {"UNREAD", "NULL", "NONE", "N/A", "-"}:
            return None
        if s.startswith("+"):
            s = s[1:]
        if s.isdigit():
            return int(s)
        raise ValueError("unparseable vote value: %r" % (value,))
    raise ValueError("unparseable vote value: %r" % (value,))


def _state_of(record: Dict[str, Any], default_from_value: bool = True) -> str:
    state = record.get("state")
    if state is None:
        if not default_from_value:
            return "MISSING"
        return "PRESENT" if normalise_int(record.get("value")) is not None else "UNREAD"
    state = str(state).upper()
    if state not in VALID_STATES:
        raise ValueError("unknown state: %r" % (state,))
    return state


def _confidence_of(record: Dict[str, Any]) -> Optional[float]:
    c = record.get("confidence")
    if c is None:
        return None
    c = float(c)
    if not 0.0 <= c <= 1.0:
        raise ValueError("confidence outside [0,1]: %r" % (c,))
    return c


def load_jsonl(path: str) -> List[Dict[str, Any]]:
    out: List[Dict[str, Any]] = []
    with open(path, "r", encoding="utf-8") as fh:
        for lineno, line in enumerate(fh, 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise ValueError("%s:%d: %s" % (path, lineno, exc)) from exc
    return out


# --------------------------------------------------------------------------
# Degenerate-input guard (T339)
# --------------------------------------------------------------------------

# A prediction file that repeats one field-value tuple on every sheet is not a
# set of predictions. T329 found the input behind the stale ppocr 0/77 report to
# be exactly that: 20 records, every field UNREAD, no rows, no checks. The
# fixture gold is itself near-constant, so a copy-paste of one record can score
# 1.0 on field exact match. Refuse the file rather than score it.
MIN_SHEETS_FOR_VARIATION = 2


def _field_signature(record: Dict[str, Any]) -> Tuple[Tuple[str, Optional[int]], ...]:
    """The four field states and values that must vary between sheets."""
    signature: List[Tuple[str, Optional[int]]] = []
    for field in FIELDS:
        rec = (record.get("fields") or {}).get(field) or {}
        state = _state_of(rec, default_from_value=True) if rec else "MISSING"
        value = normalise_int(rec.get("value")) if state == "PRESENT" else None
        signature.append((state, value))
    return tuple(signature)


def assert_varied_predictions(preds: Dict[str, Dict[str, Any]]) -> None:
    """Raise ValueError if every sheet carries the same field values.

    Two sheets are the minimum that can show variation, so a single-sheet input
    is passed through: it cannot be tested and is not the failure mode here.
    """
    if len(preds) < MIN_SHEETS_FOR_VARIATION:
        return

    signatures = {_field_signature(rec) for rec in preds.values()}
    if len(signatures) > 1:
        return

    signature = next(iter(signatures))
    shown = ", ".join(
        "%s=%s" % (field, state if value is None else value)
        for field, (state, value) in zip(FIELDS, signature)
    )
    raise ValueError(
        "refusing degenerate prediction file: all %d sheets carry the same field "
        "values (%s). This is the T329 placeholder fingerprint (one record "
        "repeated, e.g. every field UNREAD). A constant prediction cannot be "
        "told apart from a copy-paste or template artefact, so it is not scored. "
        "Re-run the extractor or drop the placeholder file."
        % (len(preds), shown)
    )


def index_by_sheet(records: Iterable[Dict[str, Any]], kind: str) -> Dict[str, Dict[str, Any]]:
    idx: Dict[str, Dict[str, Any]] = {}
    for rec in records:
        sheet_id = rec.get("sheet_id")
        if not sheet_id:
            raise ValueError("%s record without sheet_id" % kind)
        if sheet_id in idx:
            raise ValueError("duplicate %s record for sheet %s" % (kind, sheet_id))
        idx[sheet_id] = rec
    return idx


# --------------------------------------------------------------------------
# Small statistics helpers
# --------------------------------------------------------------------------

def _safe_div(a: float, b: float) -> Optional[float]:
    return None if b == 0 else a / b


def _f1(tp: int, fp: int, fn: int) -> Optional[float]:
    if tp == 0:
        return 0.0 if (fp or fn) else None
    return 2 * tp / (2 * tp + fp + fn)


def _wilson(k: int, n: int, z: float = 1.96) -> Optional[List[float]]:
    """95% Wilson interval. Reported so a 20-sheet smoke test cannot be
    mistaken for a precise number."""
    if n == 0:
        return None
    p = k / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return [max(0.0, centre - half), min(1.0, centre + half)]


# --------------------------------------------------------------------------
# 1. Per-field exact match
# --------------------------------------------------------------------------

def field_metrics(preds: Dict[str, Dict[str, Any]],
                  golds: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    per_field: Dict[str, Dict[str, Any]] = {}
    micro_items = micro_correct = 0
    all_exact_sheets = all_exact_denom = 0

    for field in FIELDS:
        items = correct = abstain_ok = abstain_n = false_unread = hallucinated = 0
        missing = 0

        for sheet_id, gold in golds.items():
            g = (gold.get("fields") or {}).get(field) or {}
            g_state = _state_of(g)
            if g_state == "ABSENT":
                continue

            pred = preds.get(sheet_id, {})
            p = (pred.get("fields") or {}).get(field) or {}
            p_state = _state_of(p, default_from_value=True) if p else "MISSING"

            if g_state == "PRESENT":
                items += 1
                if p_state == "MISSING":
                    missing += 1
                elif p_state == "UNREAD" or normalise_int(p.get("value")) is None:
                    false_unread += 1
                elif normalise_int(p.get("value")) == normalise_int(g.get("value")):
                    correct += 1
            elif g_state == "UNREAD":
                abstain_n += 1
                if p_state == "UNREAD" or normalise_int(p.get("value")) is None:
                    abstain_ok += 1
                else:
                    hallucinated += 1

        per_field[field] = {
            "n_gold_present": items,
            "correct": correct,
            "exact_match": _round(_safe_div(correct, items)),
            "exact_match_ci95": _round_ci(_wilson(correct, items)),
            "false_unread": false_unread,
            "false_unread_rate": _round(_safe_div(false_unread, items)),
            "missing_from_output": missing,
            "n_gold_unread": abstain_n,
            "abstention_recall": _round(_safe_div(abstain_ok, abstain_n)),
            "hallucinated_on_unread": hallucinated,
        }
        micro_items += items
        micro_correct += correct

    # A sheet counts as all-fields-exact only if every gold-present field is
    # present and correct and every gold-unread field is marked unread.
    for sheet_id, gold in golds.items():
        present = [f for f in FIELDS if _state_of((gold.get("fields") or {}).get(f) or {}) == "PRESENT"]
        unread = [f for f in FIELDS if _state_of((gold.get("fields") or {}).get(f) or {}) == "UNREAD"]
        if not present:
            continue
        all_exact_denom += 1
        pred = preds.get(sheet_id, {})
        ok = True
        for field in present:
            p = (pred.get("fields") or {}).get(field) or {}
            g = (gold.get("fields") or {}).get(field) or {}
            if _state_of(p) != "PRESENT" or normalise_int(p.get("value")) != normalise_int(g.get("value")):
                ok = False
                break
        if ok:
            for field in unread:
                p = (pred.get("fields") or {}).get(field) or {}
                if _state_of(p) != "UNREAD":
                    ok = False
                    break
        all_exact_sheets += int(ok)

    return {
        "per_field": per_field,
        "micro": {
            "n": micro_items,
            "correct": micro_correct,
            "exact_match": _round(_safe_div(micro_correct, micro_items)),
            "exact_match_ci95": _round_ci(_wilson(micro_correct, micro_items)),
        },
        "all_fields_exact": {
            "n_sheets": all_exact_denom,
            "sheets": all_exact_sheets,
            "rate": _round(_safe_div(all_exact_sheets, all_exact_denom)),
        },
    }


# --------------------------------------------------------------------------
# 2. Row-level F1
# --------------------------------------------------------------------------

def row_metrics(preds: Dict[str, Dict[str, Any]],
                golds: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    tp = fp = fn = 0
    per_party: Dict[str, Dict[str, int]] = {}
    unread_hallucinations = 0
    duplicate_parties = 0

    def bump(party: str, key: str, n: int = 1) -> None:
        rec = per_party.setdefault(party, {"tp": 0, "fp": 0, "fn": 0})
        rec[key] += n

    for sheet_id, gold in golds.items():
        pred = preds.get(sheet_id, {})

        gold_rows: Dict[str, Dict[str, Any]] = {}
        for row in gold.get("rows") or []:
            party = str(row.get("party", "")).strip().upper()
            if not party:
                continue
            if party in gold_rows:
                raise ValueError("duplicate gold party %s in sheet %s" % (party, sheet_id))
            gold_rows[party] = row

        pred_rows: Dict[str, Dict[str, Any]] = {}
        for row in pred.get("rows") or []:
            party = str(row.get("party", "")).strip().upper()
            if not party:
                continue
            if party in pred_rows:
                duplicate_parties += 1
                prev = normalise_int(pred_rows[party].get("votes"))
                now = normalise_int(row.get("votes"))
                if now is not None and now != prev:
                    fp += 1
                    bump(party, "fp")
                continue
            pred_rows[party] = row

        for party, grow in gold_rows.items():
            g_state = _state_of(grow)
            g_votes = normalise_int(grow.get("votes")) if g_state == "PRESENT" else None
            prow = pred_rows.get(party)
            p_votes = normalise_int(prow.get("votes")) if prow else None

            if g_state == "PRESENT":
                if p_votes is None:
                    fn += 1
                    bump(party, "fn")
                elif p_votes == g_votes:
                    tp += 1
                    bump(party, "tp")
                else:
                    fn += 1
                    fp += 1
                    bump(party, "fn")
                    bump(party, "fp")
            else:  # gold UNREAD: emitting a value is a hallucination
                if p_votes is not None:
                    fp += 1
                    bump(party, "fp")
                    unread_hallucinations += 1

        # Rows invented for a party that is not on the gold sheet at all.
        for party, prow in pred_rows.items():
            if party in gold_rows:
                continue
            if normalise_int(prow.get("votes")) is not None:
                fp += 1
                bump(party, "fp")

    party_f1 = {}
    for party, c in sorted(per_party.items()):
        party_f1[party] = {
            "tp": c["tp"], "fp": c["fp"], "fn": c["fn"],
            "precision": _round(_safe_div(c["tp"], c["tp"] + c["fp"])),
            "recall": _round(_safe_div(c["tp"], c["tp"] + c["fn"])),
            "f1": _round(_f1(c["tp"], c["fp"], c["fn"])),
        }

    macro = [v["f1"] for v in party_f1.values() if v["f1"] is not None]

    return {
        "tp": tp, "fp": fp, "fn": fn,
        "precision": _round(_safe_div(tp, tp + fp)),
        "recall": _round(_safe_div(tp, tp + fn)),
        "f1": _round(_f1(tp, fp, fn)),
        "macro_f1_over_parties": _round(sum(macro) / len(macro) if macro else None),
        "per_party": party_f1,
        "hallucinated_on_unread_rows": unread_hallucinations,
        "duplicate_prediction_rows": duplicate_parties,
    }


# --------------------------------------------------------------------------
# 3. Sheet-level completeness
# --------------------------------------------------------------------------

def completeness_metrics(preds: Dict[str, Dict[str, Any]],
                         golds: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    complete = 0
    n = 0
    status_correct = 0
    confusion = {g: {p: 0 for p in STATUSES + ("MISSING",)} for g in STATUSES}
    label_noise = 0

    for sheet_id, gold in golds.items():
        pred = preds.get(sheet_id, {})
        n += 1

        g_status = str(gold.get("status", "")).upper()
        p_status = str(pred.get("status", "")).upper() or "MISSING"
        if g_status in confusion and p_status in confusion[g_status]:
            confusion[g_status][p_status] += 1
        status_correct += int(g_status == p_status)

        ok = True
        for field in FIELDS:
            g = (gold.get("fields") or {}).get(field) or {}
            p = (pred.get("fields") or {}).get(field) or {}
            g_state = _state_of(g)
            if g_state == "PRESENT":
                if _state_of(p) != "PRESENT" or normalise_int(p.get("value")) != normalise_int(g.get("value")):
                    ok = False
                    break
            elif g_state == "UNREAD":
                if _state_of(p) != "UNREAD":
                    ok = False
                    break
        if ok:
            for grow in gold.get("rows") or []:
                if _state_of(grow) != "PRESENT":
                    continue
                party = str(grow.get("party", "")).strip().upper()
                match = None
                for prow in pred.get("rows") or []:
                    if str(prow.get("party", "")).strip().upper() == party:
                        match = prow
                        break
                if match is None or normalise_int(match.get("votes")) != normalise_int(grow.get("votes")):
                    ok = False
                    break
        complete += int(ok)

    # A gold sheet is internally inconsistent if its status contradicts its
    # own fields. Counted, not corrected: it means the label needs adjudication.
    for sheet_id, gold in golds.items():
        g_status = str(gold.get("status", "")).upper()
        any_unread = any(_state_of((gold.get("fields") or {}).get(f) or {}) == "UNREAD" for f in FIELDS)
        if g_status == "COMPLETE" and any_unread:
            label_noise += 1

    return {
        "n_sheets": n,
        "output_completeness": {
            "sheets": complete,
            "rate": _round(_safe_div(complete, n)),
            "definition": "all gold-present fields and rows correct, all gold-unread items marked unread",
        },
        "status_accuracy": _round(_safe_div(status_correct, n)),
        "status_accuracy_ci95": _round_ci(_wilson(status_correct, n)),
        "status_confusion": confusion,
        "gold_label_inconsistencies": label_noise,
    }


# --------------------------------------------------------------------------
# 4. Arithmetic-detection precision and recall
# --------------------------------------------------------------------------

def _gold_fails(gold: Dict[str, Any]) -> bool:
    if str(gold.get("status", "")).upper() == "ARITHMETIC_FAIL":
        return True
    checks = gold.get("checks") or {}
    return any(checks.get(c) is False for c in CHECKS)


def _pred_fails(pred: Dict[str, Any]) -> bool:
    if str(pred.get("status", "")).upper() == "ARITHMETIC_FAIL":
        return True
    checks = pred.get("checks") or {}
    return any(checks.get(c) is False for c in CHECKS)


def arithmetic_metrics(preds: Dict[str, Dict[str, Any]],
                       golds: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    tp = fp = fn = tn = 0
    silent_repair = 0
    false_alarm_sheets: List[str] = []
    missed: List[str] = []

    for sheet_id, gold in golds.items():
        pred = preds.get(sheet_id, {})
        g = _gold_fails(gold)
        p = _pred_fails(pred)
        if g and p:
            tp += 1
        elif g and not p:
            fn += 1
            missed.append(sheet_id)
            checks = pred.get("checks") or {}
            if str(pred.get("status", "")).upper() == "COMPLETE" and all(checks.get(c) is True for c in CHECKS):
                silent_repair += 1
        elif not g and p:
            fp += 1
            false_alarm_sheets.append(sheet_id)
        else:
            tn += 1

    return {
        "tp": tp, "fp": fp, "fn": fn, "tn": tn,
        "precision": _round(_safe_div(tp, tp + fp)),
        "recall": _round(_safe_div(tp, tp + fn)),
        "f1": _round(_f1(tp, fp, fn)),
        "false_alarm_rate": _round(_safe_div(fp, fp + tn)),
        "silent_repair_sheets": silent_repair,
        "missed_sheets": missed,
        "false_alarm_sheets": false_alarm_sheets,
        "rule": "fail if status == ARITHMETIC_FAIL or any check is explicitly false; null checks are unknown, not failure",
    }


# --------------------------------------------------------------------------
# 5. Calibration
# --------------------------------------------------------------------------

def _calibration_items(pred: Dict[str, Any], gold: Dict[str, Any]) -> List[Tuple[float, int]]:
    items: List[Tuple[float, int]] = []
    for field in FIELDS:
        g = (gold.get("fields") or {}).get(field) or {}
        if _state_of(g) != "PRESENT":
            continue
        p = (pred.get("fields") or {}).get(field) or {}
        conf = _confidence_of(p)
        if conf is None:
            continue
        correct = int(_state_of(p) == "PRESENT" and normalise_int(p.get("value")) == normalise_int(g.get("value")))
        items.append((conf, correct))

    gold_rows = {str(r.get("party", "")).strip().upper(): r for r in gold.get("rows") or []}
    for party, g in gold_rows.items():
        if _state_of(g) != "PRESENT":
            continue
        match = None
        for row in pred.get("rows") or []:
            if str(row.get("party", "")).strip().upper() == party:
                match = row
                break
        if match is None:
            continue
        conf = _confidence_of(match)
        if conf is None:
            continue
        correct = int(normalise_int(match.get("votes")) == normalise_int(g.get("votes")))
        items.append((conf, correct))
    return items


def calibration_metrics(preds: Dict[str, Dict[str, Any]],
                        golds: Dict[str, Dict[str, Any]],
                        bins: int = 10) -> Dict[str, Any]:
    pairs: List[Tuple[float, int]] = []
    for sheet_id, gold in golds.items():
        pairs.extend(_calibration_items(preds.get(sheet_id, {}), gold))

    if not pairs:
        return {"n": 0, "ece": None, "brier": None, "bins": bins, "reliability": []}

    buckets: List[List[Tuple[float, int]]] = [[] for _ in range(bins)]
    for conf, correct in pairs:
        idx = min(int(conf * bins), bins - 1)
        buckets[idx].append((conf, correct))

    ece = 0.0
    reliability = []
    for i, bucket in enumerate(buckets):
        lo, hi = i / bins, (i + 1) / bins
        if not bucket:
            reliability.append({"lo": lo, "hi": hi, "n": 0, "mean_confidence": None,
                                "accuracy": None, "gap": None})
            continue
        mean_conf = sum(c for c, _ in bucket) / len(bucket)
        acc = sum(y for _, y in bucket) / len(bucket)
        gap = acc - mean_conf
        ece += (len(bucket) / len(pairs)) * abs(gap)
        reliability.append({
            "lo": lo, "hi": hi, "n": len(bucket),
            "mean_confidence": _round(mean_conf),
            "accuracy": _round(acc),
            "gap": _round(gap),
        })

    brier = sum((c - y) ** 2 for c, y in pairs) / len(pairs)
    mean_conf = sum(c for c, _ in pairs) / len(pairs)
    acc = sum(y for _, y in pairs) / len(pairs)

    selective = []
    for t in (0.5, 0.7, 0.8, 0.9, 0.95, 0.99):
        kept = [(c, y) for c, y in pairs if c >= t]
        selective.append({
            "threshold": t,
            "coverage": _round(_safe_div(len(kept), len(pairs))),
            "n": len(kept),
            "accuracy": _round(sum(y for _, y in kept) / len(kept)) if kept else None,
        })

    return {
        "n": len(pairs),
        "bins": bins,
        "ece": _round(ece),
        "brier": _round(brier),
        "mean_confidence": _round(mean_conf),
        "accuracy": _round(acc),
        "overconfidence": _round(mean_conf - acc),
        "reliability": reliability,
        "selective": selective,
        "brier_reference_uninformative": _round(acc * (1 - acc)),
        "definition": "one item per gold-present field and row that carries a confidence",
    }


# --------------------------------------------------------------------------
# Slices
# --------------------------------------------------------------------------

def _slice_key(gold: Dict[str, Any], name: str) -> str:
    if name == "state":
        return str((gold.get("context") or {}).get("state") or "unknown")
    if name == "form_era":
        return str((gold.get("quality") or {}).get("form_era") or "unknown")
    if name == "quality_band":
        return str((gold.get("quality") or {}).get("band") or "unknown")
    if name == "transform":
        tx = gold.get("transformations") or []
        return str(tx[0].get("type")) if tx else "none"
    return "unknown"


def slice_metrics(preds: Dict[str, Dict[str, Any]],
                  golds: Dict[str, Dict[str, Any]],
                  name: str,
                  bins: int) -> Dict[str, Any]:
    groups: Dict[str, List[str]] = {}
    for sheet_id, gold in golds.items():
        groups.setdefault(_slice_key(gold, name), []).append(sheet_id)

    out: Dict[str, Any] = {}
    for key, ids in sorted(groups.items()):
        p = {i: preds[i] for i in ids if i in preds}
        g = {i: golds[i] for i in ids}
        fm = field_metrics(p, g)
        rm = row_metrics(p, g)
        cm = completeness_metrics(p, g)
        am = arithmetic_metrics(p, g)
        cal = calibration_metrics(p, g, bins=bins)
        out[key] = {
            "n_sheets": len(ids),
            "field_exact_match": fm["micro"]["exact_match"],
            "row_f1": rm["f1"],
            "status_accuracy": cm["status_accuracy"],
            "output_completeness": cm["output_completeness"]["rate"],
            "arithmetic_f1": am["f1"],
            "ece": cal.get("ece"),
        }
    return out


# --------------------------------------------------------------------------
# Top level
# --------------------------------------------------------------------------

def _round(x: Optional[float], nd: int = 6) -> Optional[float]:
    return None if x is None else round(float(x), nd)


def _round_ci(ci: Optional[List[float]]) -> Optional[List[float]]:
    return None if ci is None else [round(ci[0], 6), round(ci[1], 6)]


def score(predictions: Sequence[Dict[str, Any]],
          golds: Sequence[Dict[str, Any]],
          bins: int = 10,
          slices: Sequence[str] = ("state", "form_era", "quality_band", "transform"),
          strict: bool = True) -> Dict[str, Any]:
    preds = index_by_sheet(predictions, "prediction")
    gold_idx = index_by_sheet(golds, "gold")

    if strict:
        extra = sorted(set(preds) - set(gold_idx))
        if extra:
            raise ValueError("predictions for sheets with no gold: %s" % (extra[:10],))

    missing = sorted(set(gold_idx) - set(preds))
    scored_preds = {k: v for k, v in preds.items() if k in gold_idx}

    assert_varied_predictions(scored_preds)

    report: Dict[str, Any] = {
        "meta": {
            "n_gold_sheets": len(gold_idx),
            "n_prediction_sheets": len(preds),
            "n_scored_sheets": len(scored_preds),
            "missing_prediction_sheets": missing,
            "metric_version": "1.0.0",
        },
        "field_exact_match": field_metrics(scored_preds, gold_idx),
        "rows": row_metrics(scored_preds, gold_idx),
        "completeness": completeness_metrics(scored_preds, gold_idx),
        "arithmetic": arithmetic_metrics(scored_preds, gold_idx),
        "calibration": calibration_metrics(scored_preds, gold_idx, bins=bins),
    }
    report["slices"] = {
        name: slice_metrics(scored_preds, gold_idx, name, bins) for name in slices
    }
    return report


def to_json(report: Dict[str, Any]) -> str:
    return json.dumps(report, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
