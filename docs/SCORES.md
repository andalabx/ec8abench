# Published scores: synthetic-20

Ticket T539. EC8ABench 1.0.0, fixture set `synthetic-20` v1.0.0, published 2026-12-09.
Author: Pierce Anda. Metrics defined in `docs/SCORING_SPEC.md`.

These are the numbers the package computes on a clean install of `main` at commit
`77ab3efaac4f6111958ff81f190b8fcef3eaa7f4`. The twenty sheets are synthetic fixtures that ship inside the package;
they test the scorer and are not a measurement of any OCR model.

## 1. Where the numbers come from

A fresh virtualenv on Python 3.14.9, outside the repository, one pip install,
then the bundled command with no arguments:

```
python3 -m venv clean1
./clean1/bin/pip install --no-cache-dir "git+https://github.com/andalabx/ec8abench"
cd elsewhere && ../clean1/bin/ec8abench score --out report.json -q > /dev/null
sha256sum report.json
```

Resolved commit, from the installed metadata: `77ab3efaac4f6111958ff81f190b8fcef3eaa7f4`.
The full install transcript is `docs/SCORES_INSTALL_LOG.txt`.

## 2. Aggregate, all 20 sheets

| Metric | Value |
|---|---|
| Sheets scored | 20 |
| Field exact match (micro) | 61/77 = 0.792208 |
| All four fields correct (sheet-level) | 8/20 = 0.400000 |
| Row F1 | 0.915789 (TP 87, FP 6, FN 10) |
| Row precision / recall | 0.935484 / 0.896907 |
| Output completeness | 5/20 = 0.250000 |
| Status accuracy | 0.850000 (95% CI 0.639577 to 0.947632) |
| Arithmetic F1 | 0.800000 (TP 2, FP 0, FN 1, TN 17) |
| Arithmetic precision / recall | 1.000000 / 0.666667 |
| Silent-repair sheets | 1 |
| ECE (10 bins, n=165) | 0.039879 |
| Brier | 0.089496 (uninformative reference 0.092415) |
| Report sha256 | `f5e8f22001e956d93fa55064b83119c25e7933d236b49d103ca84fa63ae1d2b6` |

Per-party row F1: ADC 0.941, APC 0.923, NNPP 0.923, PDP 0.923, LP 0.872.

## 3. Per sheet

Each row is that sheet scored on its own by the same installed CLI
(`ec8abench score -g <sheet>.gold.jsonl -p <sheet>.pred.jsonl --json`).

| Sheet | State | Band | Gold status | Pred status | Fields | Row TP | Row FP | Row FN | Row F1 | Arith | ECE (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SYN-000 | Lagos | sharp | COMPLETE | COMPLETE | 4/4 | 5 | 0 | 0 | 1.000 | TN | 0.010 (9) |
| SYN-001 | Kano | blurry | COMPLETE | COMPLETE | 4/4 | 5 | 0 | 0 | 1.000 | TN | 0.010 (9) |
| SYN-002 | Rivers | rotated | COMPLETE | COMPLETE | 3/4 | 5 | 0 | 0 | 1.000 | TN | 0.011 (9) |
| SYN-003 | Enugu | low_light | COMPLETE | COMPLETE | 3/4 | 5 | 0 | 0 | 1.000 | TN | 0.011 (9) |
| SYN-004 | Benue | cropped | COMPLETE | COMPLETE | 3/4 | 5 | 0 | 0 | 1.000 | TN | 0.011 (9) |
| SYN-005 | Bauchi | sharp | COMPLETE | COMPLETE | 3/4 | 5 | 0 | 0 | 1.000 | TN | 0.011 (9) |
| SYN-006 | FCT | blurry | COMPLETE | COMPLETE | 3/4 | 5 | 0 | 0 | 1.000 | TN | 0.011 (9) |
| SYN-007 | Lagos | rotated | COMPLETE | COMPLETE | 3/4 | 5 | 0 | 0 | 1.000 | TN | 0.011 (9) |
| SYN-008 | Kano | low_light | COMPLETE | COMPLETE | 4/4 | 4 | 1 | 1 | 0.800 | TN | 0.089 (9) |
| SYN-009 | Rivers | cropped | COMPLETE | COMPLETE | 4/4 | 4 | 1 | 1 | 0.800 | TN | 0.089 (9) |
| SYN-010 | Enugu | sharp | COMPLETE | COMPLETE | 4/4 | 4 | 1 | 1 | 0.800 | TN | 0.089 (9) |
| SYN-011 | Benue | blurry | COMPLETE | COMPLETE | 2/4 | 4 | 1 | 1 | 0.800 | TN | 0.067 (9) |
| SYN-012 | Bauchi | rotated | COMPLETE | COMPLETE | 2/4 | 4 | 1 | 1 | 0.800 | TN | 0.067 (9) |
| SYN-013 | FCT | low_light | COMPLETE | INCOMPLETE | 0/4 | 0 | 0 | 5 | 0.000 | TN | n/a (0) |
| SYN-014 | Lagos | cropped | INCOMPLETE | INCOMPLETE | 3/3 | 4 | 0 | 0 | 1.000 | TN | 0.050 (7) |
| SYN-015 | Kano | sharp | INCOMPLETE | INCOMPLETE | 2/3 | 4 | 0 | 0 | 1.000 | TN | 0.043 (7) |
| SYN-016 | Rivers | blurry | INCOMPLETE | COMPLETE | 3/3 | 4 | 1 | 0 | 0.889 | TN | 0.300 (7) |
| SYN-017 | Enugu | rotated | ARITHMETIC_FAIL | ARITHMETIC_FAIL | 4/4 | 5 | 0 | 0 | 1.000 | TP | 0.050 (9) |
| SYN-018 | Benue | low_light | ARITHMETIC_FAIL | ARITHMETIC_FAIL | 3/4 | 5 | 0 | 0 | 1.000 | TP | 0.039 (9) |
| SYN-019 | Bauchi | cropped | ARITHMETIC_FAIL | COMPLETE | 4/4 | 5 | 0 | 0 | 1.000 | FN | 0.050 (9) |
| **Total** | | | | | **61/77** | **87** | **6** | **10** | **0.915789** | | **0.039879 (165)** |

Arith is the arithmetic-detection outcome for that sheet: TP, FP, FN or TN.

## 4. The per-sheet rows reconcile with the aggregate

Scoring each sheet alone and summing gives exactly the set-level report, which
is the check that the two views come from one implementation:

| Quantity | Sum of 20 single-sheet runs | Aggregate report |
|---|---|---|
| Field items correct / total | 61/77 | 61/77 |
| Row TP / FP / FN | 87 / 6 / 10 | 87 / 6 / 10 |
| All four fields correct (sheets) | 8 | 8 |
| Output-complete sheets | 5 | 5 |
| Status accuracy | 17/20 = 0.850000 | 0.850000 |
| Calibration items | 165 | 165 |
| Arithmetic TP / FP / FN / TN | 2 / 0 / 1 / 17 | 2 / 0 / 1 / 17 |

## 5. The hash assertion

The aggregate run must reproduce the report recorded with the fixture set. The
scorer prints the hash and exits 1 on drift; `ec8abench verify` checks the same
bytes against the bundled recorded file:

```
$ sha256sum report.json
f5e8f22001e956d93fa55064b83119c25e7933d236b49d103ca84fa63ae1d2b6  report.json
$ ec8abench verify
PASS  gold records                     20
PASS  prediction records               20
PASS  report byte-identical            f5e8f22001e956d9 vs f5e8f22001e956d9
PASS  report sha256 == recorded constant f5e8f22001e956d93fa55064b83119c25e7933d236b49d103ca84fa63ae1d2b6
PASS  row F1                           0.915789
PASS  field exact match                0.792208
PASS  ECE                              0.039879
PASS  field micro count                61/77
PASS  row counts                       TP 87 FP 6 FN 10

ACCEPTANCE PASS: 20 fixtures, row F1 0.915789, field micro 61/77, ECE 0.039879
```

Expected: `f5e8f22001e956d93fa55064b83119c25e7933d236b49d103ca84fa63ae1d2b6`. Observed on this install: `f5e8f22001e956d93fa55064b83119c25e7933d236b49d103ca84fa63ae1d2b6`. Equal.

## 6. Limits

- The fixtures are synthetic. This measures the scorer, not an OCR model.
- Per-sheet ECE and row F1 are computed on one sheet, so they are noisy by
  construction; the aggregate is the number to quote. Sheet `SYN-013` has no
  confident item, so its ECE is undefined rather than zero.
- A wrong row value is counted as both a false positive and a false negative,
  per section 3.2 of the scoring spec. The convention is published, not implied.
- One host, one interpreter. `docs/PUBLISH_EVIDENCE.md` records the earlier
  cross-interpreter check on Python 3.12.3.

## 7. Published-gold identity baseline (sentinel3, T869)

Ticket T869. This section records the shipped scorer run in identity mode on the published sentinel3 gold file. Identity mode means the gold file is passed as both gold and prediction. This is a scorer sanity baseline, not a measurement of any OCR model. Ten sheets return row F1 1.000 in identity mode. SENT3-19 returns row F1 0.888889, for the reason stated in 7.2.

### 7.1 Exact command and inputs

This section is generated by `tools/gen_scores.py` from `docs/evidence/gold/sentinel3.gold.jsonl` in this repository. The generator loads that file with the shipped loader, scores each sheet alone with itself as prediction through `ec8abench.scoring.score`, and sums the per-sheet row counts. The equivalent per-sheet command for one sheet is:

```
PYTHONPATH=. python3 -m ec8abench.cli score -g <sheet>.gold.jsonl -p <sheet>.gold.jsonl --json --out <sheet>.identity.json
```

Gold file: `docs/evidence/gold/sentinel3.gold.jsonl` at commit `1ad6057141164dc98163cebc4af4e2d71e5aa680` (T868; T861 regenerated gold). Gold sha256: `a5e0182ee1293dfb75d37036a8a00e9d20c2bb2f642d5b06dd84cb1809e849ba` (227379 bytes, 11 lines). The generator checks assertion 4 below against that sha256, so a drift in the published gold file fails `gen_scores.py --check` rather than silently moving the table.

### 7.2 Per-sheet identity rows and total

Each row below is that sheet alone, scored with itself as prediction.

| Sheet | State | Row TP | Row FP | Row FN | Row F1 |
|---|---|---|---|---|---|
| SENT3-05 | Osun | 6 | 0 | 0 | 1.000 |
| SENT3-07 | Osun | 15 | 0 | 0 | 1.000 |
| SENT3-08 | Osun | 15 | 0 | 0 | 1.000 |
| SENT3-09 | Osun | 15 | 0 | 0 | 1.000 |
| SENT3-10 | Osun | 15 | 0 | 0 | 1.000 |
| SENT3-11 | Osun | 15 | 0 | 0 | 1.000 |
| SENT3-15 | Osun | 15 | 0 | 0 | 1.000 |
| SENT3-16 | Osun | 15 | 0 | 0 | 1.000 |
| SENT3-17 | Osun | 15 | 0 | 0 | 1.000 |
| SENT3-19 | Osun | 8 | 0 | 2 | 0.889 |
| SENT3-20 | Osun | 3 | 0 | 0 | 1.000 |
| **Total (11 scored sheets)** | | **137** | **0** | **2** | **0.992754** |

SENT3-19 scores row F1 0.888889 with TP 8, FP 0 and FN 2. The cause is in the gold label itself. Two PRESENT rows, AAC and ADC, carry null votes. The scorer counts a PRESENT gold row with no readable prediction value as a missed row, so an identity prediction counts both rows as false negatives even though gold and prediction are the same record. No other sheet has this defect, and the other ten sheets score 1.000. The total is the micro total over the eleven per-sheet runs, computed as 2 x 137 / (2 x 137 + 0 + 2) = 0.992754. Total precision is 1.000000 and total recall is 0.985612 (TP 137, FP 0, FN 2).

### 7.3 Why there is no single aggregate run

The shipped scorer refuses the 11-sheet aggregate with exit 2:

```
ec8abench: refusing degenerate prediction file: all 11 sheets carry the same field
values (accredited_voters=UNREAD, total_valid=UNREAD, rejected=UNREAD, total_cast=UNREAD).
This is the T329 placeholder fingerprint (one record repeated, e.g. every field UNREAD).
A constant prediction cannot be told apart from a copy-paste or template artefact, so it is not scored.
Re-run the extractor or drop the placeholder file.
```

The published sentinel3 gold records all carry UNREAD field values, so a whole-file identity prediction trips the T329 degenerate-prediction guard in `ec8abench/scoring.py`. That guard is correct behavior for a real prediction file. It does not block the per-sheet identity baseline above. The total in 7.2 is therefore the sum of the per-sheet identity runs, and it is labelled as such. No aggregate JSON report exists for this baseline, and none is claimed.

### 7.4 Limits

- This is an identity baseline. It shows what the installed scorer returns when gold is scored against itself, per sheet. It says nothing about OCR accuracy.
- SENT3-19 does not reach F1 1.0 in identity mode because its AAC and ADC rows are PRESENT with null votes in the gold label. Identity scoring cannot fix a gold label inconsistency. Correcting those two rows is a label decision outside this ticket. When the label changes and the gold is republished, this section must be regenerated and the total recomputed.
- The whole-file aggregate cannot be produced from this gold file until either the fields carry values or the degenerate guard gains an explicit identity allowance. That is a scorer change, outside this ticket.
