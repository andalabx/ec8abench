# EC8ABench

A scoring harness for Nigerian polling-unit result sheets, Form EC8A.

It turns one JSONL of predicted sheets and one JSONL of gold labels into one
JSON report: field exact match, row F1, sheet completeness and status,
arithmetic-consistency detection, calibration (ECE, Brier), with Wilson 95%
intervals and per-state, per-party, per-quality-band slices. Standard library
only. No model call, no network, no GPU.

Twenty frozen synthetic fixtures ship inside the package, so the benchmark
scores itself from a clean install with one command and no arguments. The
published per-sheet and aggregate table is `docs/SCORES.md`; the clean-install
transcript behind it is `docs/SCORES_INSTALL_LOG.txt`.
- Published sentinel3 gold file (T868): `docs/evidence/gold/sentinel3.gold.jsonl`, 11 sheets (SENT3-05, SENT3-07, SENT3-08, SENT3-09, SENT3-10, SENT3-11, SENT3-15, SENT3-16, SENT3-17, SENT3-19, SENT3-20), sha256 `a5e0182ee1293dfb75d37036a8a00e9d20c2bb2f642d5b06dd84cb1809e849ba`.

## Install

    pip install git+https://github.com/andalabx/ec8abench

Python 3.9 or newer. The install builds with setuptools and pulls nothing at
runtime.

## Development

`requirements-dev.txt` covers `make test` as well as `make wheel`. Install
it from a clean venv, then run either target:

    pip install -r requirements-dev.txt
    make test
    make wheel

The first command installs `build==1.6.1`, the version recorded for the
T876 proof, plus the `jsonschema` and `Pillow` pins that `make test`
needs. `make test` runs eight steps: the unittest suite and then
`check-c3`, `check-c3-full`, `check-c4`, `check-trees`,
`check-labelkeys`, `check-scores` and `check-sync` in that order;
`check-c3` fails without
`jsonschema`, so a file with only `build` in it cannot run `make test`
on a clean host. The `make wheel` command writes both distributions to
`dist/`. The build backend in `pyproject.toml` (`setuptools>=77`) is
fetched into an isolated build environment by `build` itself, so it is
not listed in `requirements-dev.txt`.

## Score the 20 fixtures

    ec8abench score

Output on a clean machine, Python 3.14.9, from a directory outside the repo:

    EC8ABench synthetic-20, 20 sheets (bundled fixture set v1.0.0)

      sheets scored              20
      field exact match (micro)  61/77 = 0.792208
      row F1                     0.915789  (TP 87, FP 6, FN 10)
      row precision / recall     0.935484 / 0.896907
      status accuracy            0.850000
      arithmetic F1              0.800000
      ECE (10 bins, n=165)       0.039879
      report sha256              f5e8f22001e956d93fa55064b83119c25e7933d236b49d103ca84fa63ae1d2b6

      per-party F1  ADC 0.941  APC 0.923  NNPP 0.923  PDP 0.923  LP 0.872

The `report sha256` line is the check that matters. It is the SHA-256 of the
JSON report the run produced. It must equal
`f5e8f22001e956d93fa55064b83119c25e7933d236b49d103ca84fa63ae1d2b6`, the hash
of the report recorded with the fixture set. If it does not, the score is not
the published score and the command exits 1.

`ec8abench verify` prints the byte-for-byte check and the headline numbers:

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

## Score your own run

    ec8abench score --gold labels.jsonl --pred predictions.jsonl --out report.json

| Flag | Meaning |
|---|---|
| `-g, --gold` | gold labels: a `.jsonl` file, or a directory |
| `-p, --pred` | predictions: a `.jsonl` file, or a directory |
| `--out` | write the JSON report to this path |
| `--json` | print the JSON report to stdout instead of the table |
| `--bins` | calibration bins, at least 2 (default 10) |
| `--no-strict` | do not fail when a prediction has no gold sheet |
| `-q, --quiet` | print only the JSON report |
| `-v, --verbose` | list the gold and prediction files read |

A directory argument reads every `*.jsonl` below it, recursively, in sorted
path order. If any file name contains the role token (`gold` or `pred`), only
those files are read, so one directory can hold both roles without mixing.
Records are concatenated in that order. Duplicate sheet ids are an error.

One gold record per line, one line per sheet:

    {"sheet_id": "S-1", "status": "COMPLETE",
     "fields": {"total_cast": {"value": 10, "state": "PRESENT"}},
     "rows": [{"party": "APC", "votes": 10, "state": "PRESENT"}]}

One prediction record per line, in the plan's output-contract shape:

    {"sheet_id": "S-1", "status": "COMPLETE",
     "fields": {"total_cast": {"value": 10, "confidence": 0.9}},
     "rows": [{"party": "APC", "votes": 10, "confidence": 0.9}],
     "checks": {"rows_sum_matches_total_valid": true,
                "valid_plus_rejected_matches_cast": true,
                "cast_within_accredited": true}}

Gold `state` is `PRESENT` or `UNREAD`. A gold row with no `state` key is read
as UNREAD and any predicted value on it counts as a hallucination, so write
`state` explicitly. Optional gold keys `quality.band`, `quality.form_era`,
`context.state` and `transformations[].type` add the slices in the report.

Other commands: `ec8abench fixtures` prints the bundled file paths and their
hashes, `ec8abench version` prints the version.

## The fixture set

`synthetic-20` is 20 synthetic sheets, frozen 2026-12-08, version 1.0.0. The
files are `ec8abench/data/synthetic_20.gold.jsonl` and
`ec8abench/data/synthetic_20.pred.jsonl`, one record per line, 20 lines each.
They are generated data that imitates the shape of Form EC8A and is correct by
construction, with a known result counted by hand before the fixtures existed.

This is a test of the scorer, not a measurement of any OCR model. It answers
one question: does this install compute the published numbers. No real INEC
sheet is in this package. Real-sheet collection is blocked on a written IReV
licence, and no image bytes, no annotator identity and no bounding box is read
by the scorer in any case.

Builds are reproducible because the fixture bytes are versioned and the report
is serialised with sorted keys and fixed rounding. Two machines running the
same version produce the same report hash.

## Metrics

The full definitions are in `docs/SCORING_SPEC.md`. In short:

- Field exact match, micro over gold-present fields, with abstention on
  gold-unread fields scored separately. `"1,000"` and `"1000"` both normalise
  to 1000. A hallucinated number on a gold-unread field is an error.
- Row F1 over (party, votes) pairs, with precision and recall, counted across
  the whole set rather than averaged per sheet.
- Completeness: status accuracy against COMPLETE, INCOMPLETE,
  ARITHMETIC_FAIL, and output completeness, which requires every gold-present
  value correct and every gold-unread item marked unread.
- Arithmetic: fail if the predicted status is ARITHMETIC_FAIL or if a check is
  explicitly false. A null check is unknown, not a failure. Silent repair, a
  failing sheet reported as COMPLETE, is counted and reported separately.
- Calibration: one item per confident field and row, ECE over equal-width
  bins, Brier score against the uninformative reference.

## Run the evidence checks from an installed wheel

The eight `make test` checks ship in the wheel as `ec8abench.checks`
modules, reachable with `python3 -m`. They need the `test` extra for
`check-c3` (`jsonschema`) only.

    pip install "ec8abench[test]"
    python3 -m ec8abench.checks.check_c3 --records-dir DIR
    python3 -m ec8abench.checks.check_c3 --records-dir DIR_FULL
    python3 -m ec8abench.checks.check_c4 --records-dir DIR
    python3 -m ec8abench.checks.check_trees --records-dir A --records-full-dir B
    python3 -m ec8abench.checks.check_labels DIR
    python3 -m ec8abench.checks.check_sync --manifest FILE --records-dir DIR
    python3 -m ec8abench.checks.gen_scores --check

`check-c3` and `check-c3-full` are the same module pointed at two
trees. In a checkout every module defaults to the committed evidence
trees. An installed wheel ships no committed trees, so pass the tree
explicitly. `check_sync` needs the T862 manifest file. `gen_scores
--check` in an install runs the aggregate-hash gate on the bundled
fixtures; the full table and sentinel-gold gates need a checkout, or
`--template`, `--target` and `--sentinel-gold` paths.

## Test

    make test

`make test` runs eight steps in the order the Makefile defines them. The
first step runs `python3 -m unittest discover -s tests -v`. The second step
runs `make check-c3`. The third step runs `make check-c3-full`. The fourth
step runs `make check-c4`. The fifth step runs `make check-trees`. The sixth
step runs `make check-labelkeys`. The seventh step runs `make check-scores`.
The eighth step runs `make check-sync`. `make check-labelkeys` refuses a
published label sibling that carries an answer key, meaning a groundtruth,
gt or gold key path, or a row keyed outside the seven allowed keys
(position, party, votes, state, bbox, ink, note), and it exits 1 naming
the first offending path. The
`make check-sync` step runs `tools/check_sync_hashes.sh` from the repository
root and re-checks the 31 evidence files pinned in
`docs/evidence/T862_SHA_MANIFEST.md` in both records trees, so a stale pin
fails the test run instead of shipping silently.

    python3 -m unittest discover -s tests

The unit test count is whatever `make test` prints, and this README does not
state a literal count. Ten image-byte checks skip unless the optional extra
is installed:

    pip install "ec8abench[test] @ git+https://github.com/andalabx/ec8abench"

## Check C3 on the sentinel3 records

`make check-c3` prints one C3 verdict line for every base record and every
`.label.json` sibling in the records directory. It exits non-zero when a
canonical artifact fails C3 or is stale against its base record. The checker
needs the `jsonschema` package. Install it with `pip install jsonschema` if
your interpreter does not have it, or pass an interpreter that has it with
`PYTHON=<path>`.

    make check-c3

The default records directory is `docs/evidence/records-full` in this
repository, so a fresh clone needs no outside path. To check a different
records directory instead, pass it explicitly:

    make check-c3 RECORDS_DIR=<path>

You can also set the environment variable instead of the make variable:

    EC8ABENCH_RECORDS_DIR=<path> make check-c3

A passing run over the current bench records ends with these two lines. They
are quoted from a real run:

    SUMMARY files=31 base=20 labels=11 canonical=20 canonical_failed=0
    PASS 20/20 canonical artifacts pass C3

## Layout

    ec8abench/            package: cli, scoring, schema, admissibility
    ec8abench/data/       the frozen synthetic-20 fixture set
    schema/               sheet label JSON Schema
    docs/SCORING_SPEC.md  metric definitions
    tests/                unit tests
    tools/                check scripts make test runs
    docs/evidence/records/ 31 synced evidence files, plus LABELS.md
    docs/evidence/records-full/ 31 synced evidence files; check-c3 reads this tree by default
    Makefile              make test and wheel targets
    requirements-dev.txt  pinned development installs make test and make wheel need

## Citation

    Pierce Anda. EC8ABench: scoring harness for Form EC8A result sheets.
    AndaLabX, 2026. https://github.com/andalabx/ec8abench

Co-authored with Anda Usman <anda@andalabx.com>.

## Licence

Apache-2.0. See `LICENSE`.
