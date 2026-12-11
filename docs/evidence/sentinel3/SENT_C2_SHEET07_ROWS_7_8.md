# T613: sheet_07 rows 7 and 8 read, and the C2 pass block closed

Ticket: T613. Date: 2026-12-09 (WAT, UTC+01:00). Author: Pierce Anda.
Repo: `/home/pierce/work/naijaocr-bench`.
Scope: positions 7 (APGA) and 8 (APM) of
`labels/sentinel3/records/SENT3-07.json`, the C2 pass block for `sheet_07`, and
the checks the ticket named: the C2 contract test and the record check. No model
call ran.

## 1. Result

Rows 7 and 8 were read from `labels/sentinel3/img/sheet_07.jpg` by two pixel
passes that share no code, both read a written zero, both agreed on the value and
on the box, and both rows were written with the same per-row field set T578, T582
and T593 used. The record now holds **15 of 15 rows** and the single annotation
pass is closed over them.

`sheet_07` now passes C2 and still fails C3, so it is Rejected with C3 as the
first failure. Before this ticket C2 failed with "no annotation pass recorded"
and "15 of 15 transcribed values carry no bbox", both because `label_view` had no
pass block and projected the record from `groundTruthVotes`. With one pass block
on the record, the same checker reads the record's own rows and reports 15 of 15
boxed.

| `sheet_07` measure | Before T613 | After T613 |
|---|---:|---:|
| C1p / C1f / C2 / C3 | PASS / PASS / FAIL / FAIL | PASS / PASS / PASS / FAIL |
| Verdict, first failure | Rejected, C2 | Rejected, C3 |
| Rows in record | 13, positions 1-6 and 9-15 | 15, positions 1-15 |
| Transcribed values with a bbox | 0 of 15 judged | 15 of 15 |
| Complete annotation passes | 0 | 1, closed over 15 rows |
| Transcribed sum | 314 | 314, still equal to the T414 page read |
| Record sha256 | `51bfc136…471d` | `843adced…4e46` |
| Record bytes | 9,178 | 11,405 |
| CLI manifest sha256 | `7baeb07a…f9dd` | `f4a53e5b…00bf` |

## 2. Method

The rule is the one `sheet_05` used: a row enters the record only when two reads
that share no code agree on the value and on the box. This ticket adds no model
call, so neither pass is a vision read, which is the same ruling T593 recorded
for rows 9 to 15 of this page. Both passes are integer arithmetic on the local
JPEG with the blue-minus-red mask this bench has used since T508
(`(B-R) > 12`, `(B-G) > 8`, luminance < 185).

Pass 1, `docs/evidence/t613_measure_pass1.py`. One wide window per row, 8-connected
components, the flat ones dropped (the printed dashes are 5 to 12 rows tall where
a written digit is 38 to 68), and the tallest component kept. Its own extent is
the box, so nothing outside the figure can enter it. Identity is a 32 by 32
bilinear bitmap compared with the glyphs rows 1 to 6 already carry, by
intersection over union.

Pass 2, `docs/evidence/t613_measure_pass2.py`, written separately. It labels
4-connected components, takes the one with the most ink, and then re-derives the
box by trimming empty rows and columns from that component's edges. Identity is
a 12 by 12 area-averaged bitmap compared by L1 (city-block) distance, and holes
are counted with 4-connected union-find instead of an 8-connected flood fill.

`docs/evidence/t613_agree.py` compares the two outputs and refuses to emit a row
unless the value and the box are identical. It exits non-zero on disagreement.
The admitted rows are in `docs/evidence/t613_measured_rows_7_8.json`, and the
write script reads that file rather than either pass.

Two calibration runs are part of the evidence, because an instrument that cannot
reproduce known rows should not be trusted on new ones:

- both passes re-measure rows 9 to 15, whose values and boxes are already on the
  record;
- pass 2 re-trims every recorded box from its own edges, which finds a padded or
  clipped box.

## 3. Evidence table for the two rows

| Position | Party | Pass 1 value, best / next | Pass 1 holes (8-conn) | Pass 1 box | Pass 2 value, best / next L1 | Pass 2 holes (4-conn) | Pass 2 box |
|---:|---|---|---|---|---|---|---|
| 7 | APGA | 0 at IoU 0.656, next 1 at 0.404 | 0 | 1174, 1757, 45, 38 | 0 at L1 0.194, next 6 at 0.405 | 0 | 1174, 1757, 45, 38 |
| 8 | APM | 0 at IoU 0.602, next 1 at 0.311 | 1 | 1168, 1840, 50, 41 | 0 at L1 0.204, next 2 at 0.440 | 1 | 1168, 1840, 50, 41 |

Both passes also agree on the ink weight: 860 px at fraction 0.503 inside row 7's
box and 868 px at 0.423 inside row 8's.

Row 7's loop does not close. The lower right stroke stops short, so the component
has no enclosed hole under an 8-connected flood fill and none under a
4-connected union-find, while the closed zeros on this page have one under both.
That is a property of the handwriting, not a doubt about the value: a zero that
does not quite meet at the bottom is still a zero, and the template margin (0.656
against 0.404 under pass 1, 0.194 against 0.405 under pass 2) is wide.

Row 8 is a closed loop with one hole under both tests and the same wide margin.

The nearest ink outside each box is a printed dash. For row 7 the left dash ends
at x 1154 and the right dash starts at x 1240, against a box that spans 1174 to
1218. For row 8 the left dash ends 21 px before the box and the right dash starts
9 px after it. No dash is inside either box, which is the failure T593 documented
on row 9 and which does not occur here.

## 4. Calibration

Both passes re-measured rows 9 to 15 and re-trimmed all fifteen recorded boxes.

| Check | Result |
|---|---|
| Values on rows 9-15, pass 1 | 6 of 7 agree with the record, row 9 reads 1 |
| Values on rows 9-15, pass 2 | 7 of 7 agree with the record |
| Boxes on rows 9-15, both passes | 6 of 7 agree exactly, row 9 differs |
| Every recorded box re-trimmed from its edges | 15 of 15 tight, none padded or clipped |

Row 9 is the one exception and the cause is on the page, not in the code. Its
right dash is fused to the loop. Columns carrying ink taller than 8 rows end at
x 1233, and from x 1234 to x 1286 a stroke 5 to 7 px tall at y 1941-1947
continues to the right of the loop. The record's box ends at x 1235, the point
T593 clipped at. The measuring window stops at x 1269, so both passes return a
94 px wide component where the record carries 60 px. Under pass 1's IoU the extra
dash lowers the zero's score enough to flip the vote to 1 (0.297 against 0.242).
Under pass 2's L1 grid the same box still reads 0, but narrowly (0.441 against
0.453). Rows 7 and 8 have no fused dash and no such ambiguity. Row 9 is not this
ticket's row and its record is unchanged. The column measurements behind this
paragraph are printed by `docs/evidence/t613_fusion_check.py`.

The third independent read of rows 7 and 8 is T593's probe script, written under
a different ticket. Re-running `docs/evidence/t593_rows_7_8_probe.py` today
returns the same two boxes and the same two zeros, which is a cross-ticket
reproduction rather than a third method.

## 5. Party identity

Which party sits on rows 7 and 8 is a count on the printed acronym column at
x 805-945, not a read of handwriting. `docs/evidence/t613_party_check.py` counts
separate printed letter groups per row and compares with the length of each
party's name in the manifest order.

| Row | Party | Letter groups counted | Letters in the name |
|---:|---|---:|---:|
| 4 | ADC | 3 | 3 |
| 5 | ADP | 3 | 3 |
| 6 | APC | 3 | 3 |
| 7 | APGA | 4 | 4 |
| 8 | APM | 3 | 3 |
| 9 | APP | 3 | 3 |
| 10 | BP | 2 | 2 |
| 11 | NNPP | 4 | 4 |
| 12 | PRP | 3 | 3 |
| 13 | SDP | 3 | 3 |
| 14 | YPP | 3 | 3 |
| 15 | ZLP | 3 | 3 |

Rows 2 and 3 do not fit the count (AA prints as one group because the two A's
touch, AAC as two for the same reason), so the check is a count with a known
merge, not a letter-by-letter read. It is still enough to separate the row 7
case: APGA and NNPP are the only four-letter parties on the form, NNPP is row 11
and prints four groups, so a four-group row at position 7 is APGA. Row 8 prints
three groups, and APM is the only three-letter party left unassigned at
position 8 in the manifest order.

The S/N column was tried and dropped. It is printed over a ruled band that fills
the column with ink at any threshold that catches the digits, so a component
count there measures the ruling. Nothing in this ticket rests on it.

## 6. The C2 pass block

Written to the record, verbatim:

```json
[
 {
  "annotator_id": "pierce",
  "finished_at": "2026-12-09T16:21:41Z",
  "minutes": 198.2,
  "pass": 1,
  "started_at": "2026-12-09T13:03:26Z",
  "tool_version": "handlabel-sentinel3/0.3.0"
 }
]
```

The start is the mtime of the first row measurement on this sheet, T578's
`docs/evidence/t578_measure_boxes.txt` at 14:03:26 local. The pass therefore
spans four tickets (T578, T582, T593, T613) and 198.2 minutes of wall clock. It
is an upper bound, not one sitting, in the same way T565 stated its own
`minutes`. `double_annotated` is absent and not claimed: one reader made one
pass. A second entry would either claim a pass nobody made or record pass 1
twice.

Row count and failing-field list, which is what the ticket asked the block to
carry:

| Item | State | Detail |
|---|---|---|
| Rows in the record | 15 of 15 | positions 1-15 in order |
| `annotator_id` | present | `pierce` |
| `pass` | present | `1` |
| `started_at` | present | `2026-12-09T13:03:26Z` |
| `finished_at` | present | `2026-12-09T16:21:41Z`, later than the start |
| `tool_version` | present | `handlabel-sentinel3/0.3.0` |
| `rows[].bbox` on every PRESENT row | present | 15 of 15 boxed |
| Transcribed sum | 314 | equals the T414 page read and `groundTruthVotes` |
| **C2 failing fields** | **none** | all six contract items present |
| C3 blocks absent | 9 of 11 | `label_version`, `sheet_id`, `created_at`, `image`, `context`, `quality`, `fields`, `checks`, `status` |
| JSON Schema messages on the record | 16 | listed in `docs/evidence/t613_checks.txt` |

`docs/evidence/t613_gate.py` runs the rule that decides whether the block may be
written, in both directions and under four controls:

```
before T613 (13 rows)                WITHHOLD          13 of 15 rows, position(s) 7,8 absent: the pass block is withheld
after T613 (15 rows, 1 pass)         WRITE PASS BLOCK  15 of 15 rows, box on every PRESENT row, transcribed sum 314
control A: row 7 bbox removed        WITHHOLD          a PRESENT row carries no bbox (row 7)
control B: ZLP read as 3 (sum 315)   WITHHOLD          transcribed rows sum to 315, not the printed 314
control C: APGA/APM swapped          WITHHOLD          parties are not the 15 contract parties in order
control D: pass block removed        WITHHOLD          expected exactly one pass block covering the sheet
```

The gate is not counting rows. Removing one box, moving one vote by three, or
swapping two parties each refuses the block for its own reason.

## 7. Verification

C2 contract test, verbatim from the repo root:

```
$ python3 -m unittest tests.test_c2_contract
..........
----------------------------------------------------------------------
Ran 10 tests in 0.026s

OK
exit 0
```

Full suite: `python3 -m unittest discover -s tests`, 81 tests, OK, exit 0
(`docs/evidence/t613_unittest.txt`). The contract test is the same ten tests
T426 wrote; it proves the six required items are enforced on synthetic records
and says nothing about this sheet.

Record check, `docs/evidence/t613_checks.py`, exit 0. It runs `check_c2`,
`check_c3`, `label_view`, `_unboxed_values` and `validate_label` on the record
before and after, then asserts the structure:

| Check | Before | After |
|---|---|---|
| Rows in record | 13 | 15 |
| Rows C2 judges | 15, projected from `groundTruthVotes` | 15, from the record |
| `check_c2` | FAIL, no pass, 15 of 15 unboxed | PASS, 15 of 15 boxed |
| `check_c3` | FAIL, 43 schema errors, 8 blocks absent | FAIL, 10 schema errors, 9 blocks absent |
| `validate_label` | 17 messages | 16 messages, all C3 blocks |
| Rows 1-6 and 9-15 | - | byte-equal to before |
| Changed keys | - | `rows`, `notes`, `annotations` |
| `groundTruthVotes` | - | byte-equal to before and to `manifest.json` row 7 |

Two probes in the same run keep the PASS honest. Removing row 7's bbox turns C2
into `1 of 15 transcribed values carry no bbox (e.g. rows[6].bbox)`. Removing the
pass block returns the old failure, `no annotation pass recorded`, with 15 of 15
unboxed. The PASS depends on both, and neither is decoration.

`docs/evidence/t613_row_facts.py` re-derives what the notes claim: every box
carries the width and height its note states, no two boxes overlap, every box
lies inside 3072 by 4096, and the transcribed sum is 314 against a
`groundTruthVotes` sum of 314.

CLI, before and after, `sheet_07` only:

```
sheet_07.jpg  PASS  PASS  FAIL  FAIL  Rejected  C2  no annotation pass recorded (no annotator_id, pass number, start/finish timestamps or tool_version); 15 of 15 transcribed values carry no bbox (e.g. rows[0].bbox, rows[1].bbox, rows[2].bbox, ...)
sheet_07.jpg  PASS  PASS  PASS  FAIL  Rejected  C3  schema-invalid: 10 error(s); 9 of 11 required blocks absent (label_version, sheet_id, created_at, image, context, quality, fields, checks, status)
```

The runs differ in the manifest path and hash, the C2 column, the first-failure
column, and one C4 counter. That last difference is real and is section 8.

## 8. What changed, and one side effect

- `labels/sentinel3/records/SENT3-07.json`: two rows inserted at positions 7 and
  8, one annotation entry, and a T613 paragraph appended to `notes`. Every other
  key is byte-equal, including `groundTruthVotes`.
- The image, `manifest.json`, the schema, the checker and every other record are
  untouched. `SENT3-05.json` is still `40791e6e…fa1e`, `SENT3-03.json` still
  `b89fc31f…4f54`, `SENT3-08.json` still `df59645d…b777`.
- The side effect is in C4's report line. Before, `label_view` projected the
  record and derived `sheet_id` from the filename, so C4 printed "1 of 1 distinct
  on sheet_id". After, C2 reads the record itself, which carries no `sheet_id`
  key, so the same line prints "0 of 1 distinct on sheet_id". C4 still passes and
  still de-duplicates on filename, `puCode`, `imageUrl` and the polling-unit
  triple, so no key was lost. The counter is now measuring a record that has no
  `sheet_id`, which is the C3 gap showing through a C4 line. It is recorded here
  rather than left for someone to find in a diff.

## 9. Limitations and uncertainty

- **The words column was not read.** Both rows carry ink in `IN WORDS` and this
  ticket read neither, because it may not use a vision model and has no OCR
  engine. On this form the words are the only independent check on the figures,
  and that check was given up to keep the no-model rule. The values rest on the
  figures cell alone, and the row notes say so.
- **The read was not blind.** `SENT3-07.json`, and so its `groundTruthVotes`, was
  open before the image, because thirteen rows had to survive the write.
  Agreement with `groundTruthVotes`, 15 of 15, is not independent corroboration.
  The agreement that means something is between the two passes, and the
  arithmetic: rows 1 to 6 sum to 311, rows 9 to 15 to 3, the page read says 314,
  which leaves 0 and 0 for rows 7 and 8.
- **One annotator, one pass.** `double_annotated` stays false. A genuine second
  pass needs a different reader.
- **C2 checks the shape of a human claim, not its truth.** The evidence for these
  two readings is section 3, not the PASS.
- **Row 7's zero is an open loop.** A reviewer could ask whether it is a 0 at all.
  The instrument cannot score an 8 here, because this page carries no 8 to use as
  a template (its digits are 0, 1, 2, 3, 4 and 6). The structural argument covers
  that case: an 8 has two enclosed holes, row 7 has none under either
  connectivity and row 8 has one. Against the templates that do exist the margin
  is wide: 0 at 0.656 against 6 at 0.392 and 2 at 0.366 under pass 1's IoU, and 0
  at 0.194 against 6 at 0.405 and 2 at 0.426 under pass 2's L1. A 6 or an 8 at
  position 7 would put the page sum at 320 or 322 against a printed 314. The
  template set is 0, 1, 2, 3 and 6, the five glyphs rows 1 to 6 carry and the same
  five T593 used; a 4 also appears on this page, in 243, and was not scored as a
  candidate.
- **Row 9's recorded box is narrower than a wide-window read returns**, because
  T593 clipped at the fused dash. That is T593's row and this ticket did not
  touch it. A versioned correction, if wanted, belongs in its own ticket.
- **The QC overlay was not looked at.** `docs/evidence/t613_qc_rows_7_8.jpg`
  draws both boxes at 3x on the page, but inspecting an image needs the vision
  tool this ticket forbids. The geometric checks stand in for the eye: the two
  pass boxes are identical, the tightness check does not move either box, and no
  ink but the figure is inside them.
- **The pass block's `minutes` is an upper bound** over four tickets, not a
  sitting.

## 10. What remains

1. C3's nine missing blocks on `sheet_07`. The sheet cannot be admissible without
   them, and C3 is now the only failing condition.
2. A second annotation pass by a different reader, which is the only route to
   `double_annotated`.
3. If row 9's fused dash matters to anyone downstream, a versioned correction to
   its box, with the 94 px wide-window measurement in section 4 as the reason.

## 11. Evidence index

| Item | Path or value |
|---|---|
| Artifact (this note) | `docs/SENT_C2_SHEET07_ROWS_7_8.md` |
| Artifact (record) | `labels/sentinel3/records/SENT3-07.json`, 11,405 B, sha256 `843adced…4e46` |
| Record before | `~/.hermes/cache/scratch/t613/SENT3-07.before_t613.json`, 9,178 B, `51bfc136…471d` |
| Pass 1 | `docs/evidence/t613_measure_pass1.py`, output `t613_measure_pass1.txt` |
| Pass 2 | `docs/evidence/t613_measure_pass2.py`, output `t613_measure_pass2.txt` |
| Two-pass agreement | `docs/evidence/t613_agree.py`, `t613_agree.txt`, exit 0 |
| Admitted rows | `docs/evidence/t613_measured_rows_7_8.json`, 186 B |
| Party column check | `docs/evidence/t613_party_check.py`, `t613_party_check.txt` |
| Row 9 fusion, measured | `docs/evidence/t613_fusion_check.py`, `t613_fusion_check.txt` |
| Write | `docs/evidence/t613_write_rows.py`, `t613_write_rows.txt` |
| Gate | `docs/evidence/t613_gate.py`, `t613_gate.txt`, exit 0 |
| Record check | `docs/evidence/t613_checks.py`, `t613_checks.txt`, exit 0 |
| Row facts | `docs/evidence/t613_row_facts.py`, `t613_row_facts.txt` |
| C2 contract test | `t613_c2_contract_tests.txt`, `t613_c2_contract_tests_v.txt`, 10 tests OK |
| Full suite | `t613_unittest.txt`, 81 tests OK |
| CLI before / after | `t613_cli_sheet07_before.txt`, `t613_cli_sheet07_after.txt` |
| One-sheet manifests | `~/.hermes/cache/scratch/t613/sheet07_before.json`, `sheet07_after.json` |
| QC overlay, not inspected | `docs/evidence/t613_qc_rows_7_8.jpg` |
| Image | `labels/sentinel3/img/sheet_07.jpg`, 3,072 x 4,096, 3,680,566 B, sha256 `26c22242…71d4` |
| C2 contract | `docs/C2_CONTRACT.md`; `naijaocr_bench/admissibility.py` |
