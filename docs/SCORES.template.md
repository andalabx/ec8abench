# Published scores: synthetic-20

Ticket T539. EC8ABench {{PACKAGE_VERSION}}, fixture set `{{FIXTURE_SET}}` v{{FIXTURE_VERSION}}, published {{PUBLISH_DATE}}.
Author: Pierce Anda. Metrics defined in `docs/SCORING_SPEC.md`.

These are the numbers the package computes on a clean install of `main` at commit
`{{INSTALL_COMMIT}}`. The twenty sheets are synthetic fixtures that ship inside the package;
they test the scorer and are not a measurement of any OCR model.

## 1. Where the numbers come from

A fresh virtualenv on Python {{INSTALL_PYTHON}}, outside the repository, one pip install,
then the bundled command with no arguments:

```
python3 -m venv clean1
./clean1/bin/pip install --no-cache-dir "git+https://github.com/andalabx/ec8abench"
cd elsewhere && ../clean1/bin/ec8abench score --out report.json -q > /dev/null
sha256sum report.json
```

Resolved commit, from the installed metadata: `{{INSTALL_COMMIT}}`.
The full install transcript is `docs/SCORES_INSTALL_LOG.txt`.

## 2. Aggregate, all 20 sheets

| Metric | Value |
|---|---|
| Sheets scored | {{N_SHEETS}} |
| Field exact match (micro) | {{FIELDS_CORRECT}}/{{FIELDS_N}} = {{FIELD_MICRO}} |
| All four fields correct (sheet-level) | {{ALL_FIELDS_SHEETS}}/{{N_SHEETS}} = {{ALL_FIELDS_RATE}} |
| Row F1 | {{ROW_F1}} (TP {{ROW_TP}}, FP {{ROW_FP}}, FN {{ROW_FN}}) |
| Row precision / recall | {{ROW_PRECISION}} / {{ROW_RECALL}} |
| Output completeness | {{COMPLETENESS_SHEETS}}/{{N_SHEETS}} = {{COMPLETENESS_RATE}} |
| Status accuracy | {{STATUS_ACC}} (95% CI {{STATUS_CI_LO}} to {{STATUS_CI_HI}}) |
| Arithmetic F1 | {{ARITH_F1}} (TP {{ARITH_TP}}, FP {{ARITH_FP}}, FN {{ARITH_FN}}, TN {{ARITH_TN}}) |
| Arithmetic precision / recall | {{ARITH_PRECISION}} / {{ARITH_RECALL}} |
| Silent-repair sheets | {{SILENT_REPAIR}} |
| ECE (10 bins, n={{ECE_N}}) | {{ECE}} |
| Brier | {{BRIER}} (uninformative reference {{BRIER_REF}}) |
| Report sha256 | `{{SHA256}}` |

{{PARTY_LINE}}

## 3. Per sheet

Each row is that sheet scored on its own by the same installed CLI
(`ec8abench score -g <sheet>.gold.jsonl -p <sheet>.pred.jsonl --json`).

| Sheet | State | Band | Gold status | Pred status | Fields | Row TP | Row FP | Row FN | Row F1 | Arith | ECE (n) |
|---|---|---|---|---|---|---|---|---|---|---|---|
{{PER_SHEET_TABLE}}
{{TOTAL_ROW}}

Arith is the arithmetic-detection outcome for that sheet: TP, FP, FN or TN.

## 4. The per-sheet rows reconcile with the aggregate

Scoring each sheet alone and summing gives exactly the set-level report, which
is the check that the two views come from one implementation:

| Quantity | Sum of 20 single-sheet runs | Aggregate report |
|---|---|---|
| Field items correct / total | {{RECON_FIELDS}} | {{FIELDS_CORRECT}}/{{FIELDS_N}} |
| Row TP / FP / FN | {{RECON_ROW}} | {{ROW_TP}} / {{ROW_FP}} / {{ROW_FN}} |
| All four fields correct (sheets) | {{RECON_ALL_FIELDS}} | {{ALL_FIELDS_SHEETS}} |
| Output-complete sheets | {{RECON_COMPLETE}} | {{COMPLETENESS_SHEETS}} |
| Status accuracy | {{RECON_STATUS}} | {{STATUS_ACC}} |
| Calibration items | {{RECON_CAL_N}} | {{ECE_N}} |
| Arithmetic TP / FP / FN / TN | {{RECON_ARITH}} | {{ARITH_TP}} / {{ARITH_FP}} / {{ARITH_FN}} / {{ARITH_TN}} |

## 5. The hash assertion

The aggregate run must reproduce the report recorded with the fixture set. The
scorer prints the hash and exits 1 on drift; `ec8abench verify` checks the same
bytes against the bundled recorded file:

```
$ sha256sum report.json
{{SHA256}}  report.json
$ ec8abench verify
{{VERIFY_BLOCK}}
```

Expected: `{{EXPECTED_SHA256}}`. Observed on this install: `{{SHA256}}`. Equal.

## 6. Limits

- The fixtures are synthetic. This measures the scorer, not an OCR model.
- Per-sheet ECE and row F1 are computed on one sheet, so they are noisy by
  construction; the aggregate is the number to quote. Sheet `{{NO_ECE_SHEET}}` has no
  confident item, so its ECE is undefined rather than zero.
- A wrong row value is counted as both a false positive and a false negative,
  per section 3.2 of the scoring spec. The convention is published, not implied.
- One host, one interpreter. `docs/PUBLISH_EVIDENCE.md` records the earlier
  cross-interpreter check on Python {{EARLIER_PYTHON}}.

