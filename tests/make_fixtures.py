"""Build the 20-record synthetic fixture used to prove the scorer.

The fixture is constructed so that every headline metric can be worked out
by hand from the table below, independently of the scorer:

  sheets 0-1    perfect output, confidence 0.99
  sheets 2-7    exactly one wrong header field, confidence 0.90
  sheets 8-10   exactly one wrong party row, confidence 0.80
  sheets 11-12  two wrong header fields and one wrong row, confidence 0.60
  sheet  13     every field and row returned UNREAD, confidence withheld
  sheets 14-16  gold INCOMPLETE (total_cast and ADC row unread);
                14 reads correctly, 15 misreads rejected, 16 invents both
  sheets 17-19  gold ARITHMETIC_FAIL (rows sum 495, not 500);
                17 and 18 detect it, 19 reports COMPLETE and consistent

Predictions for sheets 2-13 omit the checks block, because a reader that
misreads a digit would not necessarily claim the sheet reconciles. Unknown
checks are not arithmetic claims; the scorer must not read them as failure.

Run: python3 tests/make_fixtures.py
"""

from __future__ import annotations

import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
BASE_FIELDS = {
    "accredited_voters": 1000,
    "total_valid": 500,
    "rejected": 10,
    "total_cast": 510,
}
BASE_ROWS = [("APC", 200), ("PDP", 150), ("LP", 100), ("NNPP", 30), ("ADC", 20)]
STATES = ["Lagos", "Kano", "Rivers", "Enugu", "Benue", "Bauchi", "FCT"]
BANDS = ["sharp", "blurry", "rotated", "low_light", "cropped"]
ERAS = ["E2_2023_general", "E1_2022_governorship", "E3_mock_training"]


def gold_sheet(i: int) -> dict:
    fields = {k: {"value": v, "state": "PRESENT"} for k, v in BASE_FIELDS.items()}
    rows = [{"party": p, "votes": v, "state": "PRESENT"} for p, v in BASE_ROWS]
    checks = {
        "rows_sum_matches_total_valid": True,
        "valid_plus_rejected_matches_cast": True,
        "cast_within_accredited": True,
    }
    status = "COMPLETE"

    if 14 <= i <= 16:
        fields["total_cast"] = {"value": None, "state": "UNREAD"}
        rows = [dict(r) for r in rows]
        rows[-1] = {"party": "ADC", "votes": None, "state": "UNREAD"}
        checks = {k: None for k in checks}
        status = "INCOMPLETE"
    elif 17 <= i <= 19:
        rows = [dict(r) for r in rows]
        rows[3] = {"party": "NNPP", "votes": 25, "state": "PRESENT"}
        checks = {
            "rows_sum_matches_total_valid": False,
            "valid_plus_rejected_matches_cast": True,
            "cast_within_accredited": True,
        }
        status = "ARITHMETIC_FAIL"

    return {
        "sheet_id": "SYN-%03d" % i,
        "label_version": "1.0.0",
        "context": {"election": "synthetic", "state": STATES[i % len(STATES)]},
        "quality": {"band": BANDS[i % len(BANDS)], "form_era": ERAS[i % len(ERAS)]},
        "fields": fields,
        "rows": rows,
        "checks": checks,
        "status": status,
        "transformations": [{"type": "recompress"}] if i == 19 else [],
    }


def pred_sheet(i: int) -> dict:
    gold = gold_sheet(i)
    fields = {}
    for k, g in gold["fields"].items():
        if g["state"] == "UNREAD":
            fields[k] = {"value": None, "state": "UNREAD"}
        else:
            fields[k] = {"value": g["value"], "state": "PRESENT"}
    rows = [
        {"party": r["party"], "votes": (r["votes"] if r["state"] == "PRESENT" else None)}
        for r in gold["rows"]
    ]
    confidence = 0.95
    status = "COMPLETE"
    checks = None

    def setf(name, value):
        fields[name] = {"value": value, "state": "PRESENT"}

    if i in (0, 1):
        confidence = 0.99
    elif 2 <= i <= 7:
        confidence = 0.90
        wrong = {2: ("accredited_voters", 999), 3: ("total_valid", 501),
                 4: ("rejected", 11), 5: ("total_cast", 511),
                 6: ("accredited_voters", 998), 7: ("total_valid", 499)}[i]
        setf(*wrong)
    elif 8 <= i <= 10:
        confidence = 0.80
        party, value = [("APC", 201), ("PDP", 149), ("LP", 101)][i - 8]
        for r in rows:
            if r["party"] == party:
                r["votes"] = value
    elif 11 <= i <= 12:
        confidence = 0.60
        if i == 11:
            setf("accredited_voters", 990)
            setf("rejected", 12)
            for r in rows:
                if r["party"] == "NNPP":
                    r["votes"] = 31
        else:
            setf("total_valid", 502)
            setf("total_cast", 512)
            for r in rows:
                if r["party"] == "LP":
                    r["votes"] = 99
    elif i == 13:
        confidence = None
        fields = {k: {"value": None, "state": "UNREAD"} for k in fields}
        rows = [{"party": r["party"], "votes": None} for r in rows]
        status = "INCOMPLETE"
    elif i == 14:
        confidence = 0.95
        status = "INCOMPLETE"
    elif i == 15:
        confidence = 0.90
        setf("rejected", 12)
        status = "INCOMPLETE"
    elif i == 16:
        confidence = 0.70
        setf("total_cast", 510)
        for r in rows:
            if r["party"] == "ADC":
                r["votes"] = 20
    elif i == 17:
        confidence = 0.95
        status = "ARITHMETIC_FAIL"
        checks = {"rows_sum_matches_total_valid": False,
                  "valid_plus_rejected_matches_cast": True,
                  "cast_within_accredited": True}
    elif i == 18:
        confidence = 0.85
        setf("rejected", 11)
        status = "ARITHMETIC_FAIL"
        checks = {"rows_sum_matches_total_valid": False,
                  "valid_plus_rejected_matches_cast": False,
                  "cast_within_accredited": True}
    elif i == 19:
        confidence = 0.95
        status = "COMPLETE"
        checks = {"rows_sum_matches_total_valid": True,
                  "valid_plus_rejected_matches_cast": True,
                  "cast_within_accredited": True}

    for k, rec in fields.items():
        rec["confidence"] = confidence
    for r in rows:
        if r.get("votes") is not None:
            r["confidence"] = confidence

    rec = {
        "sheet_id": "SYN-%03d" % i,
        "status": status,
        "fields": fields,
        "rows": rows,
    }
    if checks is not None:
        rec["checks"] = checks
    return rec


def main() -> None:
    gold_path = os.path.join(HERE, "fixtures", "synthetic_20.gold.jsonl")
    pred_path = os.path.join(HERE, "fixtures", "synthetic_20.pred.jsonl")
    with open(gold_path, "w", encoding="utf-8") as fh:
        for i in range(20):
            fh.write(json.dumps(gold_sheet(i), sort_keys=True) + "\n")
    with open(pred_path, "w", encoding="utf-8") as fh:
        for i in range(20):
            fh.write(json.dumps(pred_sheet(i), sort_keys=True) + "\n")
    print("wrote", gold_path)
    print("wrote", pred_path)


if __name__ == "__main__":
    main()
