# T578: sheet_07 rows 1-4 read, and the C2 per-row field set written

Ticket T578. Date 2026-12-09 (UTC). Author: Pierce Anda.
Repo: `/home/pierce/work/naijaocr-bench`.
Scope: read positions 1-4 of `labels/sentinel3/img/sheet_07.jpg` (A, AA, AAC,
ADC) and add them to `labels/sentinel3/records/SENT3-07.json` with the same
per-row field set SENT3-05 carries (position, party, votes, state, bbox, ink,
note). `groundTruthVotes` untouched, no annotation pass block, no other sheet.
Proof required: `python3 -m unittest tests.test_c2_contract` still passes.

## 1. Result

Four party rows were read from the page and written. The record now carries
`rows` with four entries, each boxed. It has **no** `annotations` block, because
the ticket withheld the pass block.

| Position | Party | Votes | State | Ink | bbox [x, y, w, h] | Ink fraction |
|---:|---|---:|---|---|---|---:|
| 1 | A | 243 | PRESENT | hand | 1133, 1250, 191, 68 | 0.199 |
| 2 | AA | 2 | PRESENT | hand | 1219, 1335, 46, 50 | 0.413 |
| 3 | AAC | 0 | PRESENT | hand | 1212, 1422, 43, 45 | 0.477 |
| 4 | ADC | 1 | PRESENT | hand | 1198, 1495, 10, 49 | 0.727 |

The record grew from 1,379 B to 3,479 B. Its sha256 changed from
`521a25e71a819f298b792d6eb48cd4c3ed67e51cfa4072f7ba1a8926350f361f` to
`6b79fd6aead9516d640dd1bf420697d3b17be0941efbf1a2461c76e52aa7b60a`.
`groundTruthVotes` is byte-equal to before; the only keys that changed are
`rows` (added) and `notes` (one sentence appended).

**The C2 verdict on this record did not change, and this is the honest headline.**
Before and after, `check_c2` returns FAIL and the admissibility CLI prints the
same line for `sheet_07`. The reason is not the four rows: it is the missing
pass block, plus a checker behaviour described in section 5. The rows are on
disk and boxed; what C2 wants is a pass, and the ticket said not to write one.

## 2. The four record blocks, as written

Extracted from the record, not retyped: `docs/evidence/t578_rows_1_4.json`
(1,306 B, sha256 `f364af03c249ee4823ae55c23ee1589107cdad9d6584edb1c7b8cff861ecda6b`).

```json
[
 {
  "bbox": [1133, 1250, 191, 68],
  "ink": "hand",
  "note": "IN FIGURES 243, a dash at the left, no leading zero; IN WORDS 'TWO HUNDRED AND FORTY' with 'THREE' inserted after it, i.e. TWO HUNDRED AND FORTY THREE. A separate tall mark sits to the right of the 3, rising above the digit line; it is not a fourth digit and is outside the bbox.",
  "party": "A",
  "position": 1,
  "state": "PRESENT",
  "votes": 243
 },
 {
  "bbox": [1219, 1335, 46, 50],
  "ink": "hand",
  "note": "IN FIGURES a single 2 with a dash at each side, no leading zero; IN WORDS 'Two' followed by a trailing dash. Written figure, not a blank.",
  "party": "AA",
  "position": 2,
  "state": "PRESENT",
  "votes": 2
 },
 {
  "bbox": [1212, 1422, 43, 45],
  "ink": "hand",
  "note": "IN FIGURES a written 0 with a dash at each side; IN WORDS 'ZERO' between dashes. A transcribed written zero, so PRESENT with votes 0; an empty cell would be UNREAD.",
  "party": "AAC",
  "position": 3,
  "state": "PRESENT",
  "votes": 0
 },
 {
  "bbox": [1198, 1495, 10, 49],
  "ink": "hand",
  "note": "IN FIGURES 1 with a dash at each side, no leading zero; IN WORDS 'ONE' followed by a trailing dash.",
  "party": "ADC",
  "position": 4,
  "state": "PRESENT",
  "votes": 1
 }
]
```

The sentence appended to `notes`, verbatim:

> T578 read positions 1-4 (A, AA, AAC, ADC) from labels/sentinel3/img/sheet_07.jpg
> and added them as rows with a measured bbox on each. The four boxes are
> blue-minus-red ink extents measured from the JPEG
> (docs/evidence/t578_measure_boxes.py), not drawn by eye, and each window holds
> the figure only: the flanking dashes, the printed rules and the tall mark right
> of the 243 are excluded. AAC is a written 0, not a blank. Positions 5-15 are not
> annotated by this ticket, and no annotation pass block was written because the
> ticket withheld it, so C2 stays FAIL on this record: the four rows are
> transcribed and boxed, and the pass block is what is missing. groundTruthVotes
> was not touched and was compared only after the write.

## 3. How the four rows were read

The image was opened from disk: 3,072 x 4,096 RGB, 3,680,566 B, sha256
`26c22242af3528d3dca93093067cfaa2de511d7833b2548df870e9f6e30671d4`. The page is
upright with a slight tilt and perspective skew; no rotation was needed.

The party table was located from the printed horizontal rules, found as
row-wide dark bands in x 400-1800 at `lum < 175`: 1220-1228, 1297-1307,
1380-1387, 1461-1467, 1542-1548, then the same pitch down the page. Rows 1-4
therefore sit in the bands y 1229-1297, 1308-1380, 1388-1461 and 1468-1542. The
row numbering was confirmed against the printed S/N and party acronym in the left
column, not assumed from the manifest order.

Reading was local crops of the local JPEG, progressively zoomed: a four-row band
at 1.9x, then per-row cells at 3.2x-7x, then the row-1 figure cell at 10x to
settle the digits.

| Position | Party | IN FIGURES | IN WORDS | Record |
|---:|---|---|---|---:|
| 1 | A | 243, dash at the left, no leading zero | TWO HUNDRED AND FORTY with THREE inserted after it | 243 |
| 2 | AA | single 2, dash each side | "Two" and a trailing dash | 2 |
| 3 | AAC | written 0, dash each side | ZERO between dashes | 0 |
| 4 | ADC | 1, dash each side | ONE and a trailing dash | 1 |

Two rows needed a second look and the notes record both:

- **Row 1** has a separate tall mark immediately right of the `3`, rising above
  the digit line and not sitting on the baseline. At 7x and 10x it is not a
  fourth digit and not a dash; it reads as an annotation or check mark. The value
  is 243, and the mark is excluded from the bbox.
- **Row 3** is a written `0`, not a blank cell. It is therefore PRESENT with
  votes 0. This is the opposite call from SENT3-05 rows 7-15, where the cells
  held no figure and only a diagonal cancellation stroke; that rule is unchanged,
  it just does not apply here.

**Disclosure, and one honest weakness.** The digits and words were read through
this host's vision tool on local crops, not by unaided eye. No OCR package ran,
no bench model was invoked and no network request was made; the reading step is
a model, as it was for T520, T524, T548 and T565, and a reviewer should judge
whether that meets the bar. The weakness is this: I read `SENT3-07.json` (and
therefore its `groundTruthVotes`) before I read the image. The values were not
copied from that block — they came from the crops, and the agreement was computed
after the write by `t578_write_rows.py` — but the read was not blind, so
agreement on these four rows is weaker evidence than it would be on a sheet whose
manifest I had not seen. The boxes are not affected: they are pixel extents.

The four transcribed values agree with `groundTruthVotes` on all four rows
(A 243, AA 2, AAC 0, ADC 1), and they sum to 246. The manifest's own note says the
figures on the page sum to 314, and `groundTruthVotes` sums to 314, so 68 votes
sit in positions 5-15. That is an arithmetic check on the read, not a source for
it, and it cannot detect a swap between two rows.

## 4. How the boxes were measured

Every box is an ink extent computed from pixels:

- mask: `(B-R) > 12`, `(B-G) > 8`, luminance < 185 — the T508/T520/T524/T548/
  T556/T564/T565 parameter set, unchanged;
- a fixed window per row that contains the figure and excludes the flanking
  dashes, the printed rules and, on row 1, the trailing mark;
- the box is the union extent of the mask inside that window.

Windows: row 1 x 1128-1324, y 1250-1322; row 2 x 1212-1270, y 1330-1390;
row 3 x 1206-1260, y 1417-1472; row 4 x 1193-1213, y 1490-1549.

The script is `docs/evidence/t578_measure_boxes.py`; its output is
`docs/evidence/t578_measure_boxes.txt`; rerunning it reproduces the four boxes
exactly. `docs/evidence/t578_qc_rows_1_4.jpg` draws the windows and the measured
boxes on the page at 3x. A visual check of that overlay found each red box
covering its figure and no flanking dash, printed rule or the row-1 trailing mark.

Two notes on the boxes:

- Row 4's box is 10 px wide because the value is a bare vertical `1`. That is the
  full ink of the value, so it is boxed as such, and the mask is 0.727 dense
  inside it.
- Row 1's box top edge (y 1250) includes a small terminal above the `3` that is
  part of the same handwritten cluster. The window was not tuned to exclude it;
  the script reproduces the number as written.

## 5. Verification

`python3 -m unittest tests.test_c2_contract -v`: **10 tests, OK, exit 0**
(`docs/evidence/t578_c2_contract_tests.txt`). The plain ticket form
`python3 -m unittest tests.test_c2_contract` also returns exit 0.
That test is the C2 contract itself — six required items, both directions — and
it builds its records synthetically, so it proves the contract is intact, not
that `sheet_07` passes it. It would go red only if the six-item contract or the
published schema were bent, which this ticket did not touch.

Record-level checks, `docs/evidence/t578_checks.py`, output in
`docs/evidence/t578_checks.txt`, exit 0:

    before T578            rows in record  0   rows C2 judges 15   boxed 0 of 15
                           C2 FAIL  no annotation pass recorded ...; 15 of 15 transcribed values carry no bbox
                           C3 FAIL  schema-invalid: 43 error(s); 8 of 11 required blocks absent

    after T578             rows in record  4   rows C2 judges 15   boxed 0 of 15
                           C2 FAIL  no annotation pass recorded ...; 15 of 15 transcribed values carry no bbox
                           C3 FAIL  schema-invalid: 43 error(s); 8 of 11 required blocks absent

    after + pass (memory)  rows in record  4   rows C2 judges  4   boxed 4 of 4
                           C2 PASS  human transcription evidenced: 1 complete annotation pass(es) (pierce pass 1); 4 of 4 transcribed values carry a bbox
                           C3 FAIL  schema-invalid: 10 error(s); 9 of 11 required blocks absent

    probe minus AA bbox    rows in record  4   rows C2 judges  4   boxed 3 of 4
                           C2 FAIL  1 of 4 transcribed values carry no bbox (e.g. rows[1].bbox)

    STRUCT OK  rows=4  A/AA/AAC/ADC  243/2/0/1  all PRESENT, ink hand, boxed in 3072x4096;
               no annotations key; groundTruthVotes equal; key set = before + rows; notes preserved as a prefix

The CLI before/after transcripts are `docs/evidence/t578_cli_sheet07_before.txt`
and `..._after.txt`. They are identical, and the reason is the middle block above:

    SHEET         C1p   C1f   C2    C3    VERDICT   FIRST  REASON
    sheet_07.jpg  PASS  PASS  FAIL  FAIL  Rejected  C2     no annotation pass recorded ...;
                                                           15 of 15 transcribed values carry no bbox ...
    SUMMARY sheets=1 admissible=0 rejected=1 first_fail:C2=1 fail:C2=1 fail:C3=1

**Why the four rows do not show up in that line.** `label_view()` in
`naijaocr_bench/admissibility.py` returns the record itself only when it carries
at least one label key (`label_version`, `created_at`, `image`, `quality`,
`fields`, `checks`, `status`, `annotations`). SENT3-07 carries none of those, so
the view falls back to a projection of `groundTruthVotes`: fifteen rows, no bbox,
no pass. C2 therefore judges the projection and never looks at `record["rows"]`.
SENT3-05 escapes this because it has the `annotations` key. Adding any one label
key changes the view; the only legitimate one to add is the pass block, which is
withheld here. The memory-only probe shows the consequence: with a pass block the
view returns the record, C2 counts the four rows, and the result is `4 of 4` PASS.
The negative control confirms the boxes are load-bearing: dropping the AA bbox
turns that PASS into `1 of 4 transcribed values carry no bbox`.

No other record, manifest, schema, test or image byte changed. The only file
modified under `labels/` is `SENT3-07.json` (mtime 14:07:51 local); SENT3-05.json
is still sha256 `40791e6e3886537c8dcb39cbc52547c7e61c471ea29aa0a9883fdf6181aafa1e`
and `manifest.json` still `75ac609a39000a2ef0b0a195c67a60bdeeb910177eac66475bd25e33ad9ebc9d`.

`t578_write_rows.py` opens with a guard: the record on disk must still equal the
saved before-copy, or it stops. Rerunning it now therefore ends at
`AssertionError: record changed on disk since the backup` with the record
untouched (sha256 still `6b79fd6a…b60a`), so the write cannot be applied twice.

## 6. Limitations and open questions

1. **C2 still fails on sheet_07, by instruction.** The ticket said no pass block,
   so no pass block was written. The record is therefore four transcribed rows
   that C2 cannot see. This is a deliberate stop, not an oversight, and the next
   ticket closes it by writing the pass block over rows 1-4 (or 1-15).
2. **The "no pass block" instruction has a side effect worth fixing separately.**
   Because the view projects `groundTruthVotes` when no label key is present, a
   record can carry boxed rows and still be scored as fifteen unboxed ones. The
   checker cannot distinguish "row not annotated" from "row annotated but not
   visible". A one-line fix in `label_view` — prefer a present `rows` list — or an
   explicit projection warning would remove the false reading. Not done here: it
   is outside this ticket and would change checker behaviour mid-sequence.
3. **The pass is partial.** Rows 5-15 are not in `rows[]`, so C3 can never pass
   and completeness is unenforced (no `minItems` on `rows`, the same gap T548
   recorded).
4. **One reader, not double-annotated.** `double_annotated` is not asserted; no
   second pass exists on this sheet.
5. **Not a blind read.** `groundTruthVotes` was visible before the read, as
   disclosed in section 3. The four rows agree with it, but the agreement is not
   independent corroboration.
6. **Row 1's trailing mark is an interpretation.** "Not a fourth digit" is
   supported by shape, height and baseline at 10x, but another reader could want
   it recorded as a correction mark in the note. The note already says what it is
   and that it is excluded from the box.

## 7. Artifacts

| Item | Path or hash |
|---|---|
| Updated record | `labels/sentinel3/records/SENT3-07.json`, 3,479 B, `6b79fd6a…b60a` |
| Record before | `~/.hermes/cache/scratch/t578/SENT3-07.before.json`, 1,379 B, `521a25e7…361f` |
| Rows block | `docs/evidence/t578_rows_1_4.json`, 1,306 B, `f364af03…da6b` |
| Write script (and its transcript) | `docs/evidence/t578_write_rows.py`, `docs/evidence/t578_write_rows.txt` |
| Box measurement (and its output) | `docs/evidence/t578_measure_boxes.py`, `docs/evidence/t578_measure_boxes.txt` |
| QC overlay | `docs/evidence/t578_qc_rows_1_4.jpg` |
| Record checks | `docs/evidence/t578_checks.py`, `docs/evidence/t578_checks.txt` |
| C2 contract tests | `docs/evidence/t578_c2_contract_tests.txt` |
| CLI before / after | `docs/evidence/t578_cli_sheet07_before.txt`, `docs/evidence/t578_cli_sheet07_after.txt` |
| One-sheet manifests | `~/.hermes/cache/scratch/t578/sheet07_only_{before,after}.json` |
| Read crops | `~/.hermes/cache/scratch/t578/` (`rows1_4_band.png`, `row1_digits_10x.png`, `rows234_fig_5x.png`, `rows1_4_words.png`, `mask_rows1_4.png`) |

## 8. Re-verification on the ticket re-issue (2026-12-09T13:46Z)

T578 arrived a second time (`task_id=20261209T144242-2654728`). The record and
this document were already on disk, so nothing was re-written: the section below
is a fresh check of the state that exists, not a new annotation. Re-writing would
have been the wrong move anyway — `t578_write_rows.py` refuses a second run by
design.

Checks run from the repo root; transcript `docs/evidence/t578_reverify.txt`.

| Check | Result |
|---|---|
| `SENT3-07.json` sha256 | `6b79fd6a…b60a`, unchanged from section 1 |
| `sheet_07.jpg` sha256 | `26c22242…71d4`, the image read in section 3 |
| rows | 4, positions 1-4, A/AA/AAC/ADC, votes 243/2/0/1, all PRESENT |
| per-row key set | `bbox, ink, note, party, position, state, votes` — byte-identical set to `SENT3-05.json` |
| `groundTruthVotes` | equal to `manifest.json` row 7, sum 314, untouched |
| pass block | `annotations` absent, as the ticket required |
| other sheets | `SENT3-05.json` `40791e6e…fa1e`, `manifest.json` `75ac609a…bc9d`, both unchanged |
| `python3 -m unittest tests.test_c2_contract` | 10 tests, OK, exit 0 |

Two checks that were not in the first pass, both independent of the scripts above:

1. **The four values, read again from pixels.** A fresh crop of the row band
   (x 100-2000, y 1200-1570, 2x) was read cold: A 243, AA 2, AAC 0 (a written
   zero, not a blank), ADC 1, with the same reading of the row-1 trailing mark.
   The second read agrees with the record on all four rows and does not depend on
   the first reader's crops.
2. **The boxes, measured again.** With an independently written mask (same
   thresholds, own code) the ink extent inside each `bbox` is *exactly* the box on
   all four rows — `tight == bbox` for every one — so no box is padded or
   clipped. Ink fractions 0.201 / 0.413 / 0.484 / 0.753. Row 1 has ink 142 px to
   the right of its box (the trailing mark, plus the words column) and row 4 has
   the flanking dashes 10-14 px outside its 10 px box, which is what the notes
   say.

**Unchanged and still true: C2 FAILs on this record.** `check_c2` returns "no
annotation pass recorded …; 15 of 15 transcribed values carry no bbox", because
without any label key `label_view()` still projects `groundTruthVotes` and never
sees `record["rows"]` (section 5). The ticket form of the test is the contract
test, which passes; it does not certify this sheet. Anyone reading a green test
run as a green `sheet_07` would be wrong, and that distinction is the reason this
section exists.

The prior run's disclosed weaknesses stand unchanged: one reader, not blind to
`groundTruthVotes`, single pass, rows 5-15 absent. The re-read above narrows the
first of those slightly — a second cold read of the same pixels agrees — but it
is still a model reading a crop, not a second human annotator.
