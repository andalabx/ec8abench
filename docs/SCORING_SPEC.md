# Scoring specification

Ticket: T308. Version 1.0.0, 2026-12-08. Author: Pierce Anda.
Code: `ec8abench/scoring.py`, CLI `ec8abench/cli.py`.
Plan reference: section 7, scoring bullet.

## 1. Inputs

Two JSONL files, one record per sheet.

Gold records are the scoring projection of a label: `sheet_id`, `status`,
`fields[name].value`, `fields[name].state`, `rows[].party`, `rows[].votes`,
`rows[].state`, plus optional `quality.band`, `quality.form_era`,
`context.state` and `transformations[].type` for slicing.

Prediction records follow the output contract in section 4 of the plan:
`sheet_id`, `status`, `fields[name].value`, `fields[name].confidence`,
`rows[].party`, `rows[].votes`, `rows[].confidence`, `checks`.

The scorer does not read images, bounding boxes or annotator identity. Those are
the labelling layer's problem. This separation is deliberate: a scoring bug is
then a numbers bug, not a rendering bug.

## 2. Normalisation

| Input | Rule |
|---|---|
| `"1,000"`, `"1 000"`, `"1000"` | 1000 |
| `""`, `"UNREAD"`, `"NULL"`, `"-"`, `null` | None |
| `"41O"` | Error, not 410 |
| float 410.0 | 410 |
| float 410.5 | Error |
| party `"apc"` | `APC` |
| duplicated party row | first kept, later differing values counted as false positives |

Errors are raised rather than coerced. A scorer that silently turns OCR noise
into a number hides exactly the failure the benchmark is meant to expose.

## 3. Metrics

### 3.1 Per-field exact match

For each of the four header fields, over sheets where gold state is PRESENT:

    exact_match = count(pred value == gold value) / count(gold PRESENT)

Reported per field and micro-averaged. Two extra numbers matter for this product:

- `false_unread`: gold readable, prediction said UNREAD. A refusal where the
  sheet was readable is an error, because the tool is supposed to read it.
- `abstention_recall`: gold UNREAD, prediction said UNREAD. This measures the
  refusal behaviour the plan requires, and it is reported separately so it cannot
  be traded off invisibly against accuracy.

`all_fields_exact` is the fraction of sheets where all four header fields are
present and correct. It is a sheet-level all-or-nothing number, not a substitute
for the per-field table.

### 3.2 Row-level F1

Rows are matched by party within a sheet.

| Gold | Prediction | Counted as |
|---|---|---|
| present, correct value | present, same value | TP |
| present | present, different value | FP and FN |
| present | absent or null | FN |
| unread | any value | FP (hallucination) |
| unread | unread or absent | no count |
| no such row | any value | FP |

Micro precision, recall and F1 over all sheets, plus per-party and macro F1. The
micro number is the headline; the per-party table shows whether a model is
systematically bad on small parties, which micro-F1 hides.

A wrong value is counted as both a false positive and a false negative. That is
the strict reading: the model produced a row that should not exist and failed to
produce the row that should. It is not the only defensible convention, and the
dataset card says which one is used.

### 3.3 Sheet-level completeness

Two numbers, because they answer different questions.

- `output_completeness`: fraction of sheets where every gold-present field and
  row is correct and every gold-unread item is marked unread. This is "did the
  tool produce a usable record".
- `status_accuracy`: fraction of sheets where the predicted status equals the
  gold status, with a 3x3 confusion matrix. This is "did the tool classify the
  sheet correctly".

A model can be complete on values and wrong on status, or the reverse. Reporting
one number would let either failure hide.

`gold_label_inconsistencies` counts gold sheets whose status contradicts their
own fields, for example COMPLETE with an unread field. It should be zero. A
non-zero count is a labelling defect, not a model result.

### 3.4 Arithmetic-detection precision and recall

Gold fail: status ARITHMETIC_FAIL, or any of the three checks is false.
Predicted fail: status ARITHMETIC_FAIL, or any check is explicitly false.

A null check is unknown, not a failure. An INCOMPLETE prediction therefore does
not count as a false alarm, and it also does not count as a detection. That is
the conservative choice: a tool that abstains gets no credit for arithmetic.

- `precision` = TP / (TP + FP). How often a claimed failure is real.
- `recall` = TP / (TP + FN). How many real failures were caught.
- `silent_repair_sheets` counts the worst case: gold fails, prediction says
  COMPLETE with all three checks true. Product invariant 3 forbids this.

Recall is reported with the missed sheet ids, because a failure to detect is a
finding about the tool, not an aggregate.

### 3.5 Calibration

One item per gold-present field and row that carries a confidence. Correct means
exact match.

- `ECE` with equal-width bins over [0,1], default 10:

      ECE = sum_b (n_b / N) * |accuracy_b - mean_confidence_b |

- `Brier` = mean((confidence - correct)^2).
- `overconfidence` = mean confidence minus accuracy. Positive means the model
  claims more than it delivers.
- Reliability table: one row per bin with n, mean confidence, accuracy and gap.
- Selective table: accuracy and coverage at confidence thresholds 0.5, 0.7, 0.8,
  0.9, 0.95, 0.99.

Equal-width bins are the primary number because they are comparable across
papers. The selective table is the one a product team should read: it says what
accuracy you get if you only trust values above a threshold.

Known weakness: ECE is bin-sensitive and with small N it is noisy. The fixture
below has 165 items, which is enough to prove the code and not enough to make a
claim about a model.

## 4. Slices

Every aggregate is repeated by `context.state`, `quality.form_era`,
`quality.band` and the first transformation type. This is where the benchmark
earns its keep: a single accuracy number hides the fact that the model is fine on
sharp Lagos sheets and unusable on low-light Bauchi sheets.

## 5. CLI and reproducibility

    python3 -m ec8abench.cli \
        --pred tests/fixtures/synthetic_20.pred.jsonl \
        --gold tests/fixtures/synthetic_20.gold.jsonl \
        --out report.json

Output is sorted JSON, deterministic, no timestamps, no hostname. Two runs on the
same input produce identical bytes. The report carries `metric_version` so a
leaderboard row can be traced to the metric definition that produced it.

Exit code is 0 on success. Unknown sheets in the prediction file are an error
unless `--no-strict` is passed. Missing predictions are listed in
`meta.missing_prediction_sheets` and the scored sheet count drops; the harness
does not silently fill them.

## 6. The 20-record known result

Fixture: `tests/fixtures/synthetic_20.gold.jsonl` and `.pred.jsonl`, generated by
`tests/make_fixtures.py`. The expected numbers were counted from the generator
table before the scorer was run, then checked by a second implementation inside
the test.

| Sheets | Gold | Prediction | Field items | Correct | Row TP | FP | FN |
|---|---|---:|---:|---:|---:|---:|---:|
| 0-1 | COMPLETE | perfect | 8 | 8 | 10 | 0 | 0 |
| 2-7 | COMPLETE | one field wrong | 24 | 18 | 30 | 0 | 0 |
| 8-10 | COMPLETE | one row wrong | 12 | 12 | 12 | 3 | 3 |
| 11-12 | COMPLETE | two fields and one row wrong | 8 | 4 | 8 | 2 | 2 |
| 13 | COMPLETE | everything unread | 4 | 0 | 0 | 0 | 5 |
| 14 | INCOMPLETE | correct, unread marked | 3 | 3 | 4 | 0 | 0 |
| 15 | INCOMPLETE | one field wrong | 3 | 2 | 4 | 0 | 0 |
| 16 | INCOMPLETE | invents total_cast and ADC | 3 | 3 | 4 | 1 | 0 |
| 17 | ARITHMETIC_FAIL | detected | 4 | 4 | 5 | 0 | 0 |
| 18 | ARITHMETIC_FAIL | detected, one field wrong | 4 | 3 | 5 | 0 | 0 |
| 19 | ARITHMETIC_FAIL | missed, silent repair | 4 | 4 | 5 | 0 | 0 |
| **Total** | | | **77** | **61** | **87** | **6** | **10** |

Confidence items, by confidence value:

| Confidence | Sheets | Items | Correct |
|---:|---|---:|---:|
| 0.99 | 0, 1 | 18 | 18 |
| 0.90 | 2-7, 15 | 61 | 54 |
| 0.80 | 8-10 | 27 | 24 |
| 0.60 | 11-12 | 18 | 12 |
| 0.95 | 14, 17, 19 | 25 | 25 |
| 0.70 | 16 | 7 | 7 |
| 0.85 | 18 | 9 | 8 |
| **Total** | | **165** | **148** |

Reliability and ECE:

| Bin | n | Mean confidence | Accuracy | Gap |
|---|---:|---:|---:|---:|
| 0.6-0.7 | 18 | 0.6000 | 0.6667 | +0.0667 |
| 0.7-0.8 | 7 | 0.7000 | 1.0000 | +0.3000 |
| 0.8-0.9 | 36 | 0.8125 | 0.8889 | +0.0764 |
| 0.9-1.0 | 104 | 0.9276 | 0.9327 | +0.0051 |

    ECE = (18/165)(0.0667) + (7/165)(0.3000) + (36/165)(0.0764) + (104/165)(0.0051)
        = 0.039879

Actual output on 2026-12-08:

    sheets=20 field_exact_match=0.792208 row_f1=0.915789 status_acc=0.85 arith_f1=0.8 ece=0.039879

Full expected values are in `tests/fixtures/expected_metrics.json`. The test suite
asserts each one, and a separate recount function recomputes 77/61, 87/6/10,
5/20, 17/20 and 2/0/1 from the raw fixture.

## 7. Limits of this scoring

- Exact match gives no credit for a one-digit error that is closer than a wild
  one. That is intended for a verification tool: 141 and 1410 are both wrong.
- Row F1 depends on the FP+FN convention for wrong values. Changing the
  convention changes the number by design, so the convention is published.
- Arithmetic recall penalises abstention. A tool that marks everything INCOMPLETE
  scores zero on arithmetic and perfect on abstention, which is why both are
  reported.
- ECE with 10 bins is unstable below about 500 items. The benchmark reports n and
  the reliability table so the reader can judge.
- The slices are only as good as the metadata. A mislabelled quality band moves a
  sheet into the wrong slice, and nothing in the scorer can detect that.
- No significance testing at 20 records. For the real release, report bootstrap
  intervals over sheets for each headline metric.

## 8. Reproduce

    cd /home/pierce/work/naijaocr-bench
    python3 tests/make_fixtures.py
    python3 -m unittest discover -s tests -v
    python3 -m ec8abench.cli --pred tests/fixtures/synthetic_20.pred.jsonl \
        --gold tests/fixtures/synthetic_20.gold.jsonl --out /tmp/report.json
