# T593: sheet_07 rows 9-15 read, and the C2 pass block withheld

Ticket: T593. Date: 2026-12-09 (WAT, UTC+01:00). Author: Pierce Anda.
Repo: `/home/pierce/work/naijaocr-bench`.
Scope: rows 9-15 of `labels/sentinel3/records/SENT3-07.json`, the C2 pass block
for `sheet_07`, and the admissibility CLI before and after for `sheet_07` only.
No model calls, as the ticket required.

## 1. Result

Seven party rows were read from `labels/sentinel3/img/sheet_07.jpg` and written
at positions 9 to 15 (APP, BP, NNPP, PRP, SDP, YPP, ZLP). Five are written
zeros, YPP is a 1 and ZLP a 2. Each row carries the full C2 field set
(position, party, votes, state, bbox, ink, note) and a box measured from the
pixels, not drawn by eye.

The record now holds **13 of 15 rows**, not 15. Positions 7 and 8 (APGA, APM)
have never been read: no ticket covers them, T582 stopped at position 6, and
nothing on the board fills the gap. **The C2 pass block is therefore withheld**,
because a sheet-level pass over a record with two unread party rows would certify
a closure that does not exist. This is the same ruling T511 recorded for
`sheet_04`, and the gate that reaches it is `docs/evidence/t593_gate.py`.

The record grew from 4,599 B to 9,178 B, sha256 `a5273fbb…62e9` to
`51bfc136551b27256f3bc45bafb2b78ba47976f41781675b1adb1c40acff471d`.

`sheet_07` still fails C2 and C3 and is Rejected with C2 as the first failure,
before and after, for the reason T578 and T582 recorded: with no label key on
the record, `label_view()` projects `groundTruthVotes` and the thirteen boxed
rows are invisible to the checker. Adding the pass block would change that, and
that is exactly why it is not written (section 4).

| `sheet_07` measure | Before T593 | After T593 |
|---|---:|---:|
| C1p / C1f / C2 / C3 | PASS / PASS / FAIL / FAIL | PASS / PASS / FAIL / FAIL |
| Verdict | Rejected (C2) | Rejected (C2) |
| Rows in record | 6 | 13, positions 1-6 and 9-15 |
| Rows 9-15 with a bbox | 0 of 0, absent | 7 of 7 |
| Transcribed values with a bbox | 0 of 15 judged | 0 of 15 judged, 13 of 13 on the record |
| Complete annotation passes | 0 | 0, pass block withheld |
| Transcribed sum | 311 | 314 |
| Record sha256 | `a5273fbb…62e9` | `51bfc136…471d` |
| Record bytes | 4,599 | 9,178 |
| CLI manifest sha256 | `0f3490b8…f185` | `7baeb07a…f9dd` |

## 2. The seven record blocks

Written to the record, then extracted from it to
`docs/evidence/t593_rows_9_15.json` (3,849 B, sha256
`2ca70c26f3530af20585c3e1886f492626e5e46b3027b0867b99dc6fbf8f8515`). They were
not retyped.

| Position | Party | Votes | State | bbox [x, y, w, h] | Figure measured | Ink fraction |
|---:|---|---:|---|---|---|---:|
| 9 | APP | 0 | PRESENT | 1176, 1922, 60, 46 | closed loop, 1 hole | 0.372 |
| 10 | BP | 0 | PRESENT | 1177, 2000, 55, 48 | closed loop, heavy stroke | 0.528 |
| 11 | NNPP | 0 | PRESENT | 1176, 2096, 50, 40 | closed loop, 1 hole | 0.531 |
| 12 | PRP | 0 | PRESENT | 1149, 2183, 56, 49 | closed loop, 1 hole | 0.411 |
| 13 | SDP | 0 | PRESENT | 1132, 2266, 54, 48 | closed loop, 1 hole | 0.500 |
| 14 | YPP | 1 | PRESENT | 1163, 2355, 12, 59 | bare vertical stroke | 0.725 |
| 15 | ZLP | 2 | PRESENT | 1157, 2443, 60, 68 | arc, shoulder, long descender | 0.316 |

The row bands come from the printed rules found inside the figures column
(x 1150-1310, `lum < 175`), at y 1876, 1962, 2050, 2137, 2226, 2315, 2406 and
2496. Position numbering was checked against the printed S/N column at
x 581-663: rows 1 to 9 print a single digit, rows 10 to 15 print two, and the
component counts match. The party attribution was checked against the printed
acronym column at x 811-933, where the letter counts for rows 9 to 15 are
3, 2, 4, 3, 3, 3 and 3, which is APP, BP, NNPP, PRP, SDP, YPP, ZLP. That is a
count check on the printed acronyms, not a letter-by-letter read of them.

Two details the row notes carry:

- **Row 9's right dash is fused to the loop.** At y 1942-1946 the ink runs from
  the loop's right edge straight into the dash. The window stops at x 1235,
  where the loop's own ink ends, so the box keeps the loop and loses the dash.
  The measurement prints `edge touch` for that row and no other.
- **Row 15 descends past the printed rule.** The `2` is drawn large: its
  diagonal crosses the rule at y 2496 and the ink thins out at y 2510. The box
  follows the ink to 2510, so it is 68 px tall against 40 to 49 px for the five
  zeros at positions 9 to 13. Capping the box at the rule would clip the figure; the note
  says what the box contains.

## 3. How the rows were read, and the two-pass rule

`sheet_05` was read twice by instruments that share no code, and its rows only
entered the record when both agreed. The same rule is applied here, with one
difference the ticket forced: the ticket says no model calls, so neither pass may
use this host's vision tool. Both passes are pixel arithmetic on the local JPEG.
No OCR package ran, no EC8ABench model was invoked, no network request was made.

Pass 1, `docs/evidence/t593_measure_boxes.py`. The blue-minus-red mask is the one
T508, T520, T524, T548, T556, T564, T565, T578 and T582 used unchanged
(`(B-R) > 12`, `(B-G) > 8`, luminance < 185). One fixed window per row holds the
figure and excludes the dashes. The box is the union extent of the mask inside
the window. Identity is a 32x32 bilinear resize against the glyphs rows 1 to 6 of
this page already carry, compared by intersection over union, plus the count of
enclosed background regions.

Pass 2, `docs/evidence/t593_reverify.py`, written separately: the tight extent is
recomputed by trimming empty rows and columns from the window edges instead of
taking a union of coordinates; identity is a 20x20 area-averaged bitmap compared
by L1 (city-block) distance; holes are counted with 4-connected union-find
instead of 8-connected flood fill.

Both passes agree on every value and on every extent. The hole counts
disagree on one row, 10, and that is explained below.

| Position | Party | Pass 1: best IoU | Pass 2: best L1 (lower is better) | Holes, 8-conn / 4-conn | Value |
|---:|---|---:|---|---|---:|
| 9 | APP | 0 at 0.627, next 1 at 0.300 | 0 at 0.209, next 0.490 | 1 / 1 | 0 |
| 10 | BP | 0 at 0.646, next 1 at 0.547 | 0 at 0.205, next 0.379 | 1 / 2 | 0 |
| 11 | NNPP | 0 at 0.741, next 1 at 0.459 | 0 at 0.133, next 0.445 | 1 / 1 | 0 |
| 12 | PRP | 0 at 0.691, next 2 at 0.363 | 0 at 0.173, next 0.400 | 1 / 1 | 0 |
| 13 | SDP | 0 at 0.701, next 2 at 0.444 | 0 at 0.180, next 0.356 | 1 / 1 | 0 |
| 14 | YPP | 1 at 0.899, next 6 at 0.490 | 1 at 0.098, next 0.420 | 0 / 0 | 1 |
| 15 | ZLP | 2 at 0.367, next 1 at 0.258 | 2 at 0.355, next 0.480 | 0 / 0 | 2 |

Row 15 has the narrowest margin of the seven: 0.367 against 0.258 under pass 1.
The cause is visible in the box, not in the digit: the glyph is 60 by 68 px where
the five zeros are 40 to 49 px tall, and squashing a long descender into the 32
by 32 template costs intersection over union. Under the second metric the same
glyph wins by 0.355 against 0.480. A reviewer who wants the 2 re-read should ask
for a third pass rather than move the value.

Row 10 is the one row where the two hole counts differ: the 4-connected count
finds a second, tiny enclosed region inside the heavy top stroke, a pen speck.
The note on the row records it. The zero call rests on the loop plus the
template margin, not on the hole count alone.

Three limits of the reading, stated plainly:

1. **The IN WORDS column was not read.** Every one of the seven words cells
   carries ink, and on the rows read by earlier tickets the words agree with the
   figures. This ticket did not read the words text, because it may not use a
   vision model and has no OCR engine, and the notes say so rather than implying
   a two-column agreement. The votes rest on the figures cell alone.
2. **The read was not blind.** `SENT3-07.json`, and so its `groundTruthVotes`,
   was open before the image, because rows 1 to 6 had to survive the write. The
   values were not copied from that block, and the agreement was computed after
   the write, but agreement here is not independent corroboration.
3. **A zero and a six or a nine differ by one stroke.** The margins above say
   the call is well clear of the next candidate, and the arithmetic in section 5
   says it independently, but a reviewer who disagrees with the loop reading
   should ask for a third read rather than adjust the value in place.

## 4. The C2 pass block: row count 13 of 15, withheld

The ticket asked for the block with the row count and any failing-field list.
The row count is 13. The failing field is the row set itself.

| Item | State | Detail |
|---|---|---|
| `annotator_id`, `pass`, `started_at`, `finished_at`, `tool_version` | available | one reader, one pass, could be written |
| `rows[]` completeness | **fails** | 13 of 15, positions 7 (APGA) and 8 (APM) absent |
| Transcribed values with a bbox | 13 of 13 on the record | every PRESENT row is boxed |
| Transcribed sum | 314 | equals the T414 page read and `groundTruthVotes` |
| C3 required blocks | 9 of 11 absent | `label_version`, `sheet_id`, `created_at`, `image`, `context`, `quality`, `fields`, `checks`, `status` |

`docs/evidence/t593_gate.py` runs the rule that decides this, in both
directions:

```
before T593 (6 rows)                 WITHHOLD          6 of 15 rows, position(s) 7,8,9,10,11,12,13,14,15 absent
after T593 (13 rows, 7-8 absent)     WITHHOLD          13 of 15 rows, position(s) 7,8 absent
control A: 7-8 measured (15 rows)    WRITE PASS BLOCK  15 of 15 rows, box on every PRESENT row, transcribed sum 314
control B: row 10 bbox removed       WITHHOLD          a PRESENT row carries no bbox (row 10)
control C: APGA/APM swapped          WITHHOLD          parties are not the 15 contract parties in order
```

Control A is the point of the whole section. With rows 7 and 8 added from the
measurement in section 5, the gate releases the block and the transcribed sum is
314. Control B and control C show the gate is not just counting rows.

What the block would have done to the checker, had it been written, is in
`docs/evidence/t593_checks.txt`: the memory probe with a pass block reports

    human transcription evidenced: 1 complete annotation pass(es) (pierce pass 1);
    13 of 13 transcribed values carry a bbox

C2 PASS on 13 of 13. A reader would take that for a closed sheet of fifteen
rows. That sentence is the reason the block is withheld, not a side note.

## 5. The two rows that are missing, measured but not written

Positions 7 and 8 were measured with the same mask, windows and template set as
the rows 9-15 script, so the next ticket starts from evidence rather than from
the top. They are **not** in the record: no ticket reads them, and writing them
under this ticket would put two rows in a record that its own ticket never
scoped.

| Position | Party | Measured | bbox [x, y, w, h] | Pass 1 match | Holes (8-conn) |
|---:|---|---|---|---|---|
| 7 | APGA | 0 | 1174, 1757, 45, 38 | 0 at IoU 0.656, next 1 at 0.404 | 0, the bottom stroke leaks by one pixel |
| 8 | APM | 0 | 1168, 1840, 50, 41 | 0 at IoU 0.602, next 1 at 0.311 | 1 |

These two rows got one pass, not two, because they are not being written: a
second read is part of what the ticket that writes them owes. Their measurement
is `docs/evidence/t593_rows_7_8_probe.py`, output `t593_rows_7_8_probe.txt`,
using the same mask, template set and window sizes as the rows 9-15 script.

The arithmetic supports the reading without being its source: rows 1 to 6
transcribe to 311, rows 9 to 15 to 3, the record sums to 314, and the T414 page
read on this sheet says the figures sum to 314. Two zeros at 7 and 8 are what
that leaves. A wrong value on 9 to 15 would have broken the sum, and none did.

## 6. Verification

Required proof, verbatim from the repo root:

    $ python3 -m unittest tests.test_c2_contract
    ..........    Ran 10 tests in 0.025s    OK    exit 0

(`docs/evidence/t593_c2_contract_tests.txt`; verbose form in
`docs/evidence/t593_c2_contract_tests_v.txt`. Full suite,
`python3 -m unittest discover -s tests`, 81 tests, OK,
`docs/evidence/t593_unittest.txt`.)

That test is the C2 contract itself: six required items, both directions, built
on synthetic records. It proves the contract is intact. It does not certify
`sheet_07`, and it would stay green on a record with no rows at all.

Record check, `docs/evidence/t593_checks.py`, output
`docs/evidence/t593_checks.txt`, exit 0:

| Check | Before | After |
|---|---|---|
| `check_c2` | FAIL, no pass, 15 of 15 unboxed | FAIL, same reason, unchanged |
| `check_c3` | FAIL, 43 errors, 8 blocks absent | FAIL, 43 errors, 8 blocks absent |
| `label_view` rows | 15, projected from `groundTruthVotes` | 15, same projection |
| `validate_label` | not run on the record | 16 errors on the block probe, all C3 blocks |
| Structure | 6 rows, no `annotations` | 13 rows, positions 1-6 and 9-15, no `annotations` |
| Rows 1-6 | - | byte-equal to before |
| Changed keys | - | `rows` and `notes` only |
| `groundTruthVotes` | - | byte-equal to before and to `manifest.json` row 7 |
| Transcribed sum | 311 | 314 |

Negative controls inside the same run: dropping the APP bbox turns the probe
into `1 of 13 transcribed values carry no bbox (rows[6].bbox)`, and dropping the
ZLP bbox names `rows[12].bbox`. Each new box is load-bearing on its own row.

Second read of the same pixels, `docs/evidence/t593_reverify.py`, output
`docs/evidence/t593_reverify.txt`: `tight == pass-1 bbox` on all seven rows, so
no box is padded or clipped, and every value keeps its template margin under a
different metric.

CLI, before and after, `sheet_07` only:

    sheet_07.jpg  PASS  PASS  FAIL  FAIL  Rejected  C2  no annotation pass recorded ...;
                                                            15 of 15 transcribed values carry no bbox
    SUMMARY sheets=1 admissible=0 rejected=1 first_fail:C2=1 fail:C2=1 fail:C3=1
    C4 PASS  sheets=1  duplicates=0

The two runs differ only in the manifest path and its sha256. The sheet line,
the summary line and the C4 line are byte-identical. The thirteen rows do not
appear in that line for the reason in section 1.

Files touched: `labels/sentinel3/records/SENT3-07.json` (mtime 15:57:31 local) and
new files under `docs/`. `find labels/ -newermt 2026-12-09T15:20:00 -type f`
returns that one record. The image is unchanged at
`26c22242af3528d3dca93093067cfaa2de511d7833b2548df870e9f6e30671d4` and
`manifest.json` at `75ac609a…bc9d`. No record for any other sheet changed:
`SENT3-05.json` is still `40791e6e…fa1e`, `SENT3-03.json` still `b89fc31f…4f54`.

## 7. Limitations

- **The block is withheld, so C2 still fails.** That is the correct verdict for
  a record with two unread rows, and it is not fixable inside this ticket.
- **One annotator, two instrument passes, not blind.** No second annotator, and
  `groundTruthVotes` was visible before the image. `double_annotated` stays
  false.
- **The words column was not read** (section 3). On this form the words are the
  only independent check on the figures, and this ticket gave that up to keep
  the no-model rule.
- **Row 15's box is unusually tall** because the descender crosses the printed
  rule. A reviewer who caps boxes at the rule would get 60 by 53 instead of 60
  by 68. The note states which reading the record carries.
- **Row 7's loop leaks by one pixel** under 8-connectivity, so its hole count is
  0 in pass 1. Nothing depends on that count: the row is not in the record and
  its identity rests on the template margin.
- **The QC overlay was not looked at.** `t593_qc_rows_9_15.jpg` draws the seven
  windows and boxes on the page at 2.5x, but inspecting an image needs the vision
  tool this ticket forbids. The geometric checks stand in for the eye: the tight
  extent equals the recorded box on all seven rows, and every window edge is
  clear of a dash except row 9, which the note explains.
- **The `label_view` projection gap is unchanged.** Thirteen boxed rows stay
  invisible to C2 until a label key exists. T578 and T582 recorded this as a
  separate fix, and this ticket makes it more costly to leave alone.

## 8. What is left

1. A ticket for rows 7 and 8. The measurement in section 5 is enough to write
   them, and the gate's control A shows the block then releases at 15 of 15 with
   a transcribed sum of 314.
2. The C2 pass block, once that lands. It is one annotation entry over the fifteen
   rows, not a new read.
3. C3's nine missing blocks on `sheet_07`, unchanged by this ticket.

## 9. Evidence

| Item | Path or value |
|---|---|
| Artifact (record) | `labels/sentinel3/records/SENT3-07.json`, 9,178 B, sha256 `51bfc136…471d` |
| Artifact (this note) | `docs/SENT_C2_SHEET07.md` |
| Record before | `~/.hermes/cache/scratch/t593/SENT3-07.before.json`, 4,599 B, `a5273fbb…62e9` |
| Seven record blocks | `docs/evidence/t593_rows_9_15.json`, 3,849 B, `2ca70c26…8515` |
| Box measurement | `docs/evidence/t593_measure_boxes.py`, output `t593_measure_boxes.txt`, QC overlay `t593_qc_rows_9_15.jpg` |
| Second read | `docs/evidence/t593_reverify.py`, output `t593_reverify.txt` |
| Write | `docs/evidence/t593_write_rows.py`, output `t593_write_rows.txt` |
| Gate | `docs/evidence/t593_gate.py`, output `t593_gate.txt` |
| Record check | `docs/evidence/t593_checks.py`, output `t593_checks.txt`, exit 0 |
| C2 contract test | `t593_c2_contract_tests.txt`, `t593_c2_contract_tests_v.txt`, 10 tests OK |
| Full suite | `t593_unittest.txt`, 81 tests OK |
| CLI before / after | `t593_cli_sheet07_before.txt`, `t593_cli_sheet07_after.txt` |
| One-sheet manifests | `~/.hermes/cache/scratch/t593/sheet07_only_{before,after}.json` |
| Rows 7-8 measurement | `docs/evidence/t593_rows_7_8_probe.py`, output `t593_rows_7_8_probe.txt`, not written to the record |
| Image | `labels/sentinel3/img/sheet_07.jpg`, 3,072 x 4,096, 3,680,566 B, sha256 `26c22242…71d4` |
