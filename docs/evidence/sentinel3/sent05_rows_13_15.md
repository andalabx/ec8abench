# T565: sheet_05 rows 13 to 15 annotated, and the C2 pass block closed

Ticket T565. Date 2026-12-09 (WAT). Author: Pierce Anda.
Repo: `/home/pierce/work/naijaocr-bench`.
Scope: read rows 13, 14 and 15 of `sheet_05.jpg` (SDP, YPP, ZLP) from the image,
write the three record blocks into `labels/sentinel3/records/SENT3-05.json` before
any narrative, then close the C2 pass block for `sheet_05`. No fetch, no bench
model call, no other sheet. Artifact: this note, the record, and
`docs/SENT_C2_SHEET05_R13_15.md`.

## 1. Result

All three rows were read from `labels/sentinel3/img/sheet_05.jpg` and appended at
positions 13 to 15. None of the three holds a figure or a word: each figures cell
is blank and each words cell is blank, and the only blue ink in the three rows is
the diagonal cancellation stroke that runs down the unused rows of the table,
crossing cell and row boundaries. All three are recorded `UNREAD` with
`votes: null`, no `bbox`, and a note that states the measurement. That is the same
treatment T553 gave positions 7 and 8 and T564 gave positions 9 to 12.

The record now holds 15 rows, up from 12, and grew from 7,889 B to 11,069 B. Its
sha256 changed from `725d21d97a2f1cdea50365f08c92fcf857a7803cc02c1c62773ba4676679c6e6`
to `40791e6e3886537c8dcb39cbc52547c7e61c471ea29aa0a9883fdf6181aafa1e`.

With fifteen of fifteen rows on the record, the single annotation pass was closed:
`finished_at` moved from `2026-12-09T11:09:23Z` to `2026-12-09T12:30:09Z` and
`minutes` from 60.4 to 141.2. `annotator_id`, `pass`, `started_at` and
`tool_version` are unchanged and no second pass block was added. One sentence was
appended to `notes`.

C2 reads PASS before and after, on the same count: 6 of 6 transcribed values carry
a bbox. It does not move because a blank cell is not a transcribed value. C3 still
fails on the same ten schema errors, so `sheet_05` is still Rejected with C3 as the
first failure and this ticket does not make it admissible.

| `sheet_05` measure | Before T565 | After T565 |
|---|---:|---:|
| Rows in record | 12 | 15 |
| Rows 13-15 | absent | 3, all UNREAD |
| PRESENT rows with a bbox | 6 of 6 | 6 of 6 |
| Transcribed value count (C2) | 6 of 6 boxed | 6 of 6 boxed |
| Complete annotation passes | 1 | 1, closed |
| `finished_at` / `minutes` | 11:09:23Z / 60.4 | 12:30:09Z / 141.2 |
| C1p / C1f / C2 / C3 | PASS / PASS / PASS / FAIL | PASS / PASS / PASS / FAIL |
| Verdict | Rejected (C3) | Rejected (C3) |
| Record sha256 | `725d21d9…c6e6` | `40791e6e…fa1e` |
| Record bytes | 7,889 | 11,069 |

## 2. The three rows, as written

Image: 3,072 x 4,096, 4,591,574 B, sha256
`4d41db4453827fcd8031180b354e77f4537fd6f0857b5478585968072251a89b`.

The cells are fixed from the printed rulings, not from a row pitch. Horizontal
rules were measured at y2325-2333, 2437-2444, 2550-2557, 2664-2671, 2778-2785,
2892-2899, 3008-3015, 3125-3131, 3239-3249 and 3357-3365. That yields cells
2333-2437 (row 7) through 3249-3357 (row 15). The printed row numbers in those
cells read 7 to 15 and the printed acronyms read APGA, APM, APP, BP, NNPP, PRP,
SDP, YPP, ZLP, one per cell.

| Position | Party | Cell (y) | IN FIGURES | IN WORDS | Votes | State | bbox |
|---:|---|---|---|---|---:|---|---|
| 13 | SDP | 3015-3125 | blank, stroke only | blank, stroke crosses | null | UNREAD | none |
| 14 | YPP | 3131-3239 | blank, stroke only | blank, stroke crosses | null | UNREAD | none |
| 15 | ZLP | 3249-3357 | blank, stroke only | blank | null | UNREAD | none |

Measured blue ink, mask `(B-R)>12`, `(B-G)>8`, `lum<185`, figures cell x930-1385
and words cell x1385-1900, both taken from the printed vertical rules:

| Position | Blue-mask px, figures cell | Ink extent there `[x, y, w, h]` | Largest component | Blue-mask px, words cell | Stroke extent there |
|---:|---:|---|---:|---:|---|
| 13 | 1,116 | 1142, 3015, 243, 110 | 87 x 104 px in a 110 px cell | 79 | 1385, 3015, 11, 16 |
| 14 | 2,090 | 1069, 3131, 316, 108 | 213 x 108 px in a 108 px cell | 1,656 | 1385, 3170, 515, 54 |
| 15 | 1,361 | 1037, 3249, 151, 108 | 93 x 108 px in a 108 px cell | 0 | none |

A written digit on this sheet is 60 to 78 px tall and sits clear of the rules
(rows 1, 3, 4, 5 and 6 measure 75, 72, 69, 60 and 78 px). In rows 13 to 15 the
largest component fills the cell height and continues past the cell boundary,
which is what a stroke crossing the row looks like and is not what a glyph looks
like. There is no closed loop and no horizontal bar in any of the three figures
cells.

The three blocks as written are also on their own at
`docs/evidence/t565_rows_13_15.json`, extracted from the record and not retyped.

## 3. How the rows were read

The page was read from the local JPEG as a row reader, in the same way T520, T524,
T548, T553, T556 and T564 read this sheet: one crop per row, figures cell and words
cell visible together, at 1.4x to 3x, read on the host vision tool, then confirmed
by pixel geometry that shares no code with it. No OCR package ran and nothing was
fetched. There is no separate "row-read tool" binary in the repository; the row
reader is this crop-and-read procedure, recorded in each of those tickets.

Binding the band to the party was done from the printed row number and printed
acronym in the left columns, not from the manifest and not from the row pitch. A
crop of x280-1900 over each cell was read, and returned 13 SDP, 14 YPP, 15 ZLP.

Two independent readings agree that the three figures cells are blank:

1. Pixel geometry, no model: the component census in the figures cell finds only
   stroke fragments that cross the cell boundary, as tabulated in section 2.
2. Host vision on local crops: the row strips return "blank, only a diagonal
   stroke" for all three rows, and the wider crop of the block x860-1620,
   y2980-3390 returns "long continuous strokes through several rows; no digit or
   word fully contained inside one row's cell".

One reading disagreed and is recorded because it happened. The first pass at 1x on
the row 15 strip returned "IN FIGURES: 7". Two higher-magnification reads of the
same cell (3x) and the mask geometry both rejected it: there is no top bar and no
closed loop, the component is 108 px tall in a 108 px cell, and a 7 would make the
transcribed rows sum to 213 against a printed TOTAL VALID VOTES of 206. The
structure the 1x read saw is the point where the descending stroke turns back on
itself at the bottom of its run.

Arithmetic that corroborates the three nulls without supplying them: the six
PRESENT rows sum to 109 + 0 + 1 + 5 + 1 + 90 = 206, which is the value handwritten
on the TOTAL VALID VOTES row, read at 2x on the same page. If any of rows 13 to 15
carried a figure, the printed total would not hold. `groundTruthVotes` agrees that
SDP, YPP and ZLP are 0, and was compared only after the read; it was not the
source, and the record's copy of it is byte-equal to the pre-ticket state.

## 4. The pass block

The block is written, not merely described. It is the block T548 opened at
`10:09:00Z`, closed here because the record now holds all fifteen contract rows:

```json
[
 {
  "annotator_id": "pierce",
  "finished_at": "2026-12-09T12:30:09Z",
  "minutes": 141.2,
  "pass": 1,
  "started_at": "2026-12-09T10:09:00Z",
  "tool_version": "handlabel-sentinel3/0.3.0"
 }
]
```

All five C2 items are present, and this is the shape `docs/SENT_C2_SHEET03_R9_15.md`
records for `sheet_03`: one entry, `pass` 1, one annotator, a start and a finish,
a tool version. `double_annotated` is absent and not claimed; no second reader
exists for this sheet.

The condition is code, not a sentence: `docs/evidence/t565_write_rows.py` asserts
fifteen rows, positions 1 to 15 in order, the fifteen contract parties in order, a
bbox on every PRESENT row, `votes: null` and a note on every UNREAD row, and a
transcribed sum of 206 before it touches `finished_at`.
`docs/evidence/t565_gate.py` runs the same rule in both directions:

```
before T565 (12 rows)            WITHHOLD          12 of 15 rows: the pass block is withheld
after T565 (15 rows)             WRITE PASS BLOCK  15 of 15 rows, box on every PRESENT row, transcribed sum 206
control: row 13 note removed     WITHHOLD          an UNREAD row carries a vote or no note (row 13)
control: YPP read as PRESENT 7   WITHHOLD          a PRESENT row carries no bbox (row 14)
```

`minutes` is wall clock from `10:09:00Z` to `12:30:09Z`. It spans T548, T553,
T556, T564 and this ticket, not one sitting, and should be read as an upper bound.

## 5. Verification, with the numbers that came back

`docs/evidence/t565_checks.txt`, 26 of 26 pass: fifteen rows, positions in order,
the fifteen contract parties in order, rows 1 to 12 byte-identical to the
pre-ticket record, rows 13 to 15 the parties, field set, state and votes above, no
bbox on any UNREAD row, a bbox on every PRESENT row, transcribed sum 206, one
annotation pass, the five contract items present, four of them unchanged,
`finished_at` later than `started_at` and later than the T564 write, `minutes`
consistent with the two timestamps, `groundTruthVotes` and every other original key
byte-equal, `notes` the old text plus one sentence, only `rows`, `annotations` and
`notes` changed, and every existing box inside 3,072 x 4,096.

| Check | Before | After | Evidence |
|---|---|---|---|
| Rows in record | 12 | 15 | `t565_checks.txt` |
| `check_c2(record)` | PASS, 6 of 6 boxed | PASS, 6 of 6 boxed | `t565_checks.txt` |
| `check_c3(record)` | FAIL, 10 schema errors, 9 of 11 blocks absent | identical | `t565_checks.txt` |
| `schema.validate_label` | 16 errors | 16 errors, same lines | `t565_checks.txt` |
| Admissibility CLI, `sheet_05` only | `PASS PASS PASS FAIL Rejected C3` | identical | `t565_cli_before.txt`, `t565_cli_after.txt` |
| `tests.test_c2_contract`, python3 3.14.9 | 10 tests, OK | 10 tests, OK | `t565_c2_contract_before.txt`, `t565_c2_contract_after.txt` |
| Full suite, python3.12 | - | 81 tests, OK | `t565_unittest.txt` |
| Other 19 records | untouched; only `SENT3-05.json` has a modification time after 12:00Z | - | `find labels/sentinel3/records -newermt 2026-12-09T12:00:00` |

CLI before, `sheet_05` only:

    MANIFEST .../t565/sheet05_before.json  rows=1  sha256=c4fb44507f3f…c063
    sheet_05.jpg  PASS  PASS  PASS  FAIL  Rejected  C3  schema-invalid: 10 error(s); …
    SUMMARY sheets=1 admissible=0 rejected=1 first_fail:C1p=0 first_fail:C1f=0 first_fail:C2=0 first_fail:C3=1

CLI after, same sheet:

    MANIFEST .../t565/sheet05_after.json  rows=1  sha256=40500bc0822f…c1e
    sheet_05.jpg  PASS  PASS  PASS  FAIL  Rejected  C3  schema-invalid: 10 error(s); …
    SUMMARY sheets=1 admissible=0 rejected=1 first_fail:C1p=0 first_fail:C1f=0 first_fail:C2=0 first_fail:C3=1

The two transcripts differ only in the manifest path and the manifest sha256. The
twenty-sheet set was not run, because the instruction limits the run to `sheet_05`.

## 6. Two findings outside this ticket's row scope

Both are recorded, neither is edited, because a correction has to be a versioned
change with its own measurement.

1. The figures cell is x930-1385, not x930-1225. The vertical rule between the
   figures and words columns sits at x1375-1394, and the words column runs from
   there. T564 measured rows 9 to 12 against the narrower window x930-1225, so the
   notes on rows 9 to 12 say the figures cell "carries 0 blue-mask pixels" when the
   true figures cell carries the cancellation stroke at its right edge: 198 px at
   row 11, 386 px at row 12, both part of the same stroke that crosses the divider.
   The readings on rows 9 to 12 are unaffected, because a stroke is not a digit at
   either boundary; the sentence that measures them is.
2. The bands T563 used for positions 7 and 8 straddle the row boundary, as T564
   already reported. Measured on the cells the printed rules name (row 7
   2333-2437, row 8 2444-2550), row 8's figures cell holds 0 blue-mask pixels and
   row 7's holds 1,868 px of stroke with no glyph component contained in the cell.
   The two `UNREAD` blocks stand on this measurement; the boxes T563 reported
   still do not sit on the cells they name.

## 7. What changed

- `labels/sentinel3/records/SENT3-05.json`: three rows appended at positions 13
  to 15, the single annotation block closed with `finished_at` and `minutes`, and
  one sentence appended to `notes`. Rows 1 to 12, `groundTruthVotes`, `form_read`
  and every manifest key are byte-identical to the pre-T565 state.
- `docs/evidence/sent05_rows_13_15.md`: this note.
- `docs/SENT_C2_SHEET05_R13_15.md`: the sheet-level C2 pass note.
- `docs/evidence/t565_rows_13_15.json`, `t565_measure_boxes.py`, `t565_measure.txt`,
  `t565_write_rows.py`, `t565_write.txt`, `t565_gate.py`, `t565_gate.txt`,
  `t565_checks.py`, `t565_checks.txt`, `t565_qc_rows_13_15.jpg`,
  `t565_cli_before.txt`, `t565_cli_after.txt`, `t565_c2_contract_before.txt`,
  `t565_c2_contract_after.txt`, `t565_unittest.txt`: supporting evidence.

No image, schema, fixture, manifest or other record was edited. No network request
was made and no bench model was invoked.

## 8. Limits and uncertainty

- Three `UNREAD` rows are a finding about legibility, not a reading. If a reviewer
  decides that a cancelled row on this form means zero, these blocks need a
  versioned correction rather than an in-place edit.
- The ticket asked for a bbox on each row. There is nothing to box, because no
  value was transcribed and C2 item 6 requires a box only on a PRESENT row. The
  measured extent of the only ink is in each row's note and in `t565_measure.txt`,
  so the measurement is not lost.
- The read is a human judgement assisted by this host's vision tool, which is a
  multimodal model outside the bench pipeline. T520, T524 and T564 made the same
  disclosure. Whether that step meets "no model call" is a reviewer's judgement;
  the geometric read and the arithmetic stand without it.
- One reader, one pass. There is no second opinion on these three rows and no
  inter-annotator agreement, so `double_annotated` stays false.
- The pass block is now closed over fifteen rows, but two of those rows (7 and 8)
  were measured on bands that straddle a row boundary, and one comment on rows 9
  to 12 uses the wrong cell width. The pass certifies that a human read fifteen
  rows; it does not certify that every note is perfect.
- `minutes` is wall clock across five tickets and is an upper bound, not a stopwatch.
- `groundTruthVotes` agreeing with the read is corroboration, not a source, and a
  shared error between the manifest and this read would not be visible from either.

## 9. What is left

1. A versioned correction to the rows 9 to 12 notes, so their "figures cell"
   sentence names the real cell; and to rows 7 to 8, so the measurement is on the
   cells their printed row numbers name.
2. C3's nine missing blocks (`label_version`, `sheet_id`, `created_at`, `image`,
   `context`, `quality`, `fields`, `checks`, `status`). `sheet_05` cannot be
   admissible without them.
3. A second pass by a different annotator on this sheet, which is the only way
   `double_annotated` can become true.

## 10. Blockers

None for this ticket.
