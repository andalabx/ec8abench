# T603: sheet_08 rows 1-4 read, and the C2 per-row field set written

Ticket T603. Date 2026-12-09 (UTC). Author: Pierce Anda.
Repo: `/home/pierce/work/naijaocr-bench`.
Scope: read positions 1-4 of `labels/sentinel3/img/sheet_08.jpg` (A, AA, AAC,
ADC) and add them to `labels/sentinel3/records/SENT3-08.json` with the same
per-row field set T578 and T582 used on sheet_07 (position, party, votes, state,
bbox, ink, note). `groundTruthVotes` untouched, no annotation pass block, no
other sheet, no network fetch. Proof required:
`python3 -m unittest tests.test_c2_contract` still passes.

## 1. Result

Four party rows were read from the page and written. The record now carries
`rows` with four entries, each boxed. It has **no** `annotations` block, because
the ticket withheld the pass block.

| Position | Party | Votes | State | Ink | bbox [x, y, w, h] | Ink fraction |
|---:|---|---:|---|---|---|---:|
| 1 | A | 426 | PRESENT | hand | 838, 1624, 183, 93 | 0.092 |
| 2 | AA | 5 | PRESENT | hand | 878, 1757, 61, 72 | 0.191 |
| 3 | AAC | 0 | PRESENT | hand | 920, 1861, 57, 70 | 0.204 |
| 4 | ADC | 5 | PRESENT | hand | 921, 1968, 60, 60 | 0.185 |

The record grew from 1,381 B to 3,979 B. Its sha256 changed from
`905137a95c1d6fab9c8163da400e5bb79ebc0c534b00eb7771a38bea91e083b2` to
`df59645d004ff8558bff13f01a961b3ca012402d5e7dbfed586b7cff9088b777`.
`groundTruthVotes` is byte-equal to before; the only keys that changed are
`rows` (added) and `notes` (one sentence appended).

**The C2 verdict on this record did not change, and this is the honest headline.**
Before and after, `check_c2` returns FAIL and the admissibility CLI prints the
same line for `sheet_08`. The reason is not the four rows: it is the missing
pass block, plus the checker behaviour carried over from T578 section 5. The rows
are on disk and boxed; what C2 wants is a pass, and the ticket said not to write
one.

## 2. The four record blocks, as written

Extracted from the record, not retyped: `docs/evidence/t603_rows_1_4.json`
(1,802 B, sha256 `240cc450ede03ec9e65a2477e96e5a86e0e88e950295116e09070c266c348188`).

```json
[
 {
  "bbox": [838, 1624, 183, 93],
  "ink": "hand",
  "note": "IN FIGURES 426, a dash at the left, no leading zero; IN WORDS 'FOUR HUNDRED AND' above 'TWENTY-SIX', two lines in the same cell. The 4 is open-topped and its long descender crosses the printed rule, so this bbox is the tallest of the four; the trailing dash at x 1033-1116 is outside it.",
  "party": "A",
  "position": 1,
  "state": "PRESENT",
  "votes": 426
 },
 {
  "bbox": [878, 1757, 61, 72],
  "ink": "hand",
  "note": "IN FIGURES a single 5 with a dash at each side, no leading zero: a long top bar sloping up to the right, a left stem and a closed bowl. IN WORDS 'FIVE' on the same baseline. Written figure, not a blank.",
  "party": "AA",
  "position": 2,
  "state": "PRESENT",
  "votes": 5
 },
 {
  "bbox": [920, 1861, 57, 70],
  "ink": "hand",
  "note": "IN FIGURES a written 0: an oval 57 px wide and 70 px tall, closed at top, left and bottom, with a dash at each side and the left dash touching the loop's left edge. Its right edge carries a 6 px break at y 1895-1899, so the pixel hole count is 0 at this threshold even though the loop reads as closed at 5x. IN WORDS 'ZERO'. A transcribed written zero, so PRESENT with votes 0; an empty cell would be UNREAD.",
  "party": "AAC",
  "position": 3,
  "state": "PRESENT",
  "votes": 0
 },
 {
  "bbox": [921, 1968, 60, 60],
  "ink": "hand",
  "note": "IN FIGURES a single 5 with a dash at each side, no leading zero: a long top bar sloping up to the right, a left stem and an open bowl. IN WORDS 'FIVE' on the same baseline. A detached pen speck sits below the bowl at y 2030-2032 and is outside the bbox. Written figure, not a blank.",
  "party": "ADC",
  "position": 4,
  "state": "PRESENT",
  "votes": 5
 }
]
```

The sentence appended to `notes`, verbatim:

> T603 read positions 1-4 (A, AA, AAC, ADC) from labels/sentinel3/img/sheet_08.jpg
> and added them as rows with a measured bbox on each. The four boxes are
> blue-minus-red ink extents measured from the JPEG
> (docs/evidence/t603_measure_boxes.py), not drawn by eye, and each window holds
> the figure only: the flanking dashes, the printed rules and the pen speck below
> the ADC bowl are excluded. AAC is a written 0, not a blank. Positions 5-15 are
> not annotated by this ticket, and no annotation pass block was written because
> the ticket withheld it, so C2 stays FAIL on this record: the four rows are
> transcribed and boxed, and the pass block is what is missing. groundTruthVotes
> was not touched and was compared only after the write.

## 3. How the four rows were read

The image was opened from disk: 3,072 x 4,096 RGB, 3,718,473 B, sha256
`58e2d6d6da95c1015ea17b5291e5c264f6cabb95451e764f3d70dbf22f519da8`. The page is
upright with a slight tilt; no rotation was needed.

This sheet is a **much dimmer photograph than sheet_07**: median luminance 184,
5th percentile 120, against a page whose printed rules are light grey. The row
rules could not be found by a dark-band scan the way T578 found them on
sheet_07 — a `lum < 175` row profile over x 400-1800 returns nothing above the
paper — so the table was located from the printed party column instead: a
440x550 crop of the S/N and party columns was read, and the row order was
confirmed as the printed 1 A, 2 AA, 3 AAC, 4 ADC, 5 ADP, ... rather than assumed
from the manifest.

Row pitch is about 110 px. The band for row 1 starts at y 1620 and the four bands
run 1620-1732, 1732-1841, 1841-1951, 1951-2061; the figures sit in
x 830-1130 of the IN FIGURES column.

Reading was local crops of the local JPEG: a four-row band at 1.6x, then per-row
figure cells at 3x, then rows 1, 3 and 4 again at 5x to settle the glyphs. For
the measurement step the ink mask itself was printed as per-column y-runs and as
an ASCII map, and the glyph boundaries in section 4 were fixed from that, not
from `groundTruthVotes`.

| Position | Party | IN FIGURES | IN WORDS | Record |
|---:|---|---|---|---:|
| 1 | A | 426, dash at the left, no leading zero | "FOUR HUNDRED AND" over "TWENTY-SIX", two lines | 426 |
| 2 | AA | single 5, dash each side, closed bowl | "Five" | 5 |
| 3 | AAC | written 0, closed loop, dash each side | "ZERO" | 0 |
| 4 | ADC | single 5, dash each side, open bowl | "FIVE" | 5 |

Two rows needed a second look and the notes record both:

- **Row 1** is three glyphs with wide gaps: a component at x 838-905, one at
  927-955 and one at 975-1020. At 3x and again at 5x, and in the ASCII map, they
  read 4, 2, 6. The words cell is written on two lines, "FOUR HUNDRED AND" above
  "TWENTY-SIX"; the first crop of the words cell caught only the second line and
  read "TWENTY-SIX", which is why the words were re-read in the full row band
  before the value was accepted.
- **Row 3** is a written `0`, not a blank cell, and not a dash-only cancellation.
  It is therefore PRESENT with votes 0. The opposite call — a cell that carries
  only a diagonal strike and no figure — remains UNREAD, as on SENT3-05 rows
  7-15; that rule is unchanged, it just does not apply here.

**Disclosure, and one honest weakness.** The digits and words were read through
this host's vision tool on local crops, not by unaided eye. No OCR package ran,
no bench model was invoked and no network request was made; the reading step is a
model, as it was for T520, T524, T548, T565, T578 and T582, and a reviewer should
judge whether that meets the bar. The weakness is the same one T578 disclosed and
it is not smaller here: I read `SENT3-08.json`, and therefore its
`groundTruthVotes`, before I read the image. The values were not copied from that
block — they came from the crops and from the ink map — and the agreement was
computed after the write by `t603_write_rows.py`, but the read was not blind, so
agreement on these four rows is weaker evidence than it would be on a sheet whose
manifest I had not seen. The boxes are not affected: they are pixel extents.

A second, colder read of the same pixels (two fresh bands at 2x, no crops from
the first pass) returned 426, 5, 0, 5 — the same four values — which narrows the
first weakness slightly without removing it.

The four transcribed values agree with `groundTruthVotes` on all four rows
(A 426, AA 5, AAC 0, ADC 5) and sum to 436. The manifest's own note says the
figures on the page sum to 480, and `groundTruthVotes` sums to 480, so 44 votes
sit in positions 5-15. That is an arithmetic check on the read, not a source for
it, and it cannot detect a swap between two rows.

## 4. How the boxes were measured

Every box is an ink extent computed from pixels:

- mask: `(B-R) > 12`, `(B-G) > 8`, luminance < 185 — the T508/T520/T524/T548/
  T556/T564/T565/T578/T582 parameter set, unchanged, and it still separates the
  blue ink on this darker page (overall mask fraction 0.056);
- a fixed window per row that contains the figure and excludes the flanking
  dashes, the printed rules and, on row 4, the detached pen speck below the bowl;
- the box is the union extent of the mask inside that window.

Windows: row 1 x 837-1026, y 1620-1722; row 2 x 876-946, y 1750-1836; row 3
x 920-982, y 1855-1936; row 4 x 921-984, y 1963-2029.

The windows were fixed from the ink, in two steps. First, the 8-connected
components of the mask in x 640-1180 were printed: row 1 carries the leading dash
at 748-834, three glyph components at 838-905 / 927-955 / 975-1020, and the
trailing dash at 1033-1116. Then, because rows 3 and 4 write the leading dash
into the glyph — row 3's dash ends at x 919 touching a loop whose left arc starts
at 920, row 4's dash ends at x 920 touching a stem that starts at 921 — the
per-column y-runs of the mask were printed and the window edges were set at the
first glyph column. Without that step the row-3 and row-4 windows would have
started 2 and 5 px left of the figure and pulled dash ink into the box.

The script is `docs/evidence/t603_measure_boxes.py`; its output is
`docs/evidence/t603_measure_boxes.txt`; rerunning it reproduces the four boxes
exactly. `docs/evidence/t603_qc_rows_1_4.jpg` draws the windows and the measured
boxes on the page at 3x. A visual check of that overlay found each red box
covering its figure and no flanking dash or printed rule.

Three notes on the boxes:

- **Row 1's ink fraction is the lowest (0.092)** because the box spans three
  glyphs with wide empty gaps between them. The box is the union extent, as T578
  did for the 3-digit `243`, so the gaps are inside it by construction.
- **Row 1's box is the tallest (93 px)** because the `4` carries a long
  descender that crosses the printed rule; the ink really does run from y 1624 to
  1716, and the box follows it.
- **Row 4's box stops at y 2027** while a 23x4 px speck sits at y 2030-2032
  below the bowl, separated from it by clean paper. The speck is excluded, as
  T578 excluded the tall mark right of its `243`; the note says so.

## 5. Verification

`python3 -m unittest tests.test_c2_contract -v`: **10 tests, OK, exit 0**
(`docs/evidence/t603_c2_contract_tests.txt`). The plain ticket form
`python3 -m unittest tests.test_c2_contract` also returns exit 0.
That test is the C2 contract itself — six required items, both directions — and
it builds its records synthetically, so it proves the contract is intact, not
that `sheet_08` passes it. It would go red only if the six-item contract or the
published schema were bent, which this ticket did not touch.

Before the write, the same test was run and passed (10 tests, OK), so the green
run is not an artefact of the change.

Record-level checks, `docs/evidence/t603_checks.py`, output in
`docs/evidence/t603_checks.txt`, exit 0:

    before T603            rows in record  0   rows C2 judges 15   boxed 0 of 15
                           C2 FAIL  no annotation pass recorded ...; 15 of 15 transcribed values carry no bbox
                           C3 FAIL  schema-invalid: 43 error(s); 8 of 11 required blocks absent

    after T603             rows in record  4   rows C2 judges 15   boxed 0 of 15
                           C2 FAIL  no annotation pass recorded ...; 15 of 15 transcribed values carry no bbox
                           C3 FAIL  schema-invalid: 43 error(s); 8 of 11 required blocks absent

    after + pass (memory)  rows in record  4   rows C2 judges  4   boxed 4 of 4
                           C2 PASS  human transcription evidenced: 1 complete annotation pass(es) (pierce pass 1); 4 of 4 transcribed values carry a bbox
                           C3 FAIL  schema-invalid: 10 error(s); 9 of 11 required blocks absent

    probe minus AA bbox    rows in record  4   rows C2 judges  4   boxed 3 of 4
                           C2 FAIL  1 of 4 transcribed values carry no bbox (e.g. rows[1].bbox)

    STRUCT OK  rows=4  A/AA/AAC/ADC  426/5/0/5  all PRESENT, ink hand, boxed in 3072x4096;
               no annotations key; groundTruthVotes equal; key set = before + rows; notes preserved as a prefix

    independent re-measure (own code, same thresholds):
      row 1 A    bbox [838, 1624, 183, 93]  tight [838, 1624, 183, 93]  EXACT  ink 1571  frac 0.092  edge slack 0 px
      row 2 AA   bbox [878, 1757,  61, 72]  tight [878, 1757,  61, 72]  EXACT  ink  839  frac 0.191  edge slack 0 px
      row 3 AAC  bbox [920, 1861,  57, 70]  tight [920, 1861,  57, 70]  EXACT  ink  815  frac 0.204  edge slack 0 px
      row 4 ADC  bbox [921, 1968,  60, 60]  tight [921, 1968,  60, 60]  EXACT  ink  667  frac 0.185  edge slack 0 px

The re-measure is deliberately separate code (a per-pixel loop, no numpy, no
reuse of the measurement script) and it returns the box exactly on all four rows,
so none of the four is padded or clipped.

The CLI before/after transcripts are `docs/evidence/t603_cli_sheet08_before.txt`
and `..._after.txt`. They are identical, and the reason is the middle block above:

    SHEET         C1p   C1f   C2    C3    VERDICT   FIRST  REASON
    sheet_08.jpg  PASS  PASS  FAIL  FAIL  Rejected  C2     no annotation pass recorded ...;
                                                           15 of 15 transcribed values carry no bbox ...
    SUMMARY sheets=1 admissible=0 rejected=1 first_fail:C2=1 fail:C2=1 fail:C3=1

**Why the four rows do not show up in that line.** `label_view()` in
`naijaocr_bench/admissibility.py` returns the record itself only when it carries
at least one label key (`label_version`, `created_at`, `image`, `quality`,
`fields`, `checks`, `status`, `annotations`). SENT3-08 carries none of those, so
the view falls back to a projection of `groundTruthVotes`: fifteen rows, no bbox,
no pass. C2 therefore judges the projection and never looks at `record["rows"]`.
SENT3-05 escapes this because it has the `annotations` key; adding any one label
key changes the view, and the only legitimate one to add is the pass block, which
is withheld here. The memory-only probe shows the consequence: with a pass block
the view returns the record, C2 counts the four rows, and the result is `4 of 4`
PASS. The negative control confirms the boxes are load-bearing: dropping the AA
bbox turns that PASS into `1 of 4 transcribed values carry no bbox`.

No other record, manifest, schema, test or image byte changed. The only file
modified under `labels/` is `SENT3-08.json`; `SENT3-07.json` is still sha256
`51bfc136551b27256f3bc45bafb2b78ba47976f41781675b1adb1c40acff471d`,
`SENT3-05.json` still `40791e6e3886537c8dcb39cbc52547c7e61c471ea29aa0a9883fdf6181aafa1e`,
and `manifest.json` still `75ac609a39000a2ef0b0a195c67a60bdeeb910177eac66475bd25e33ad9ebc9d`.
No network request was made: every read is a local crop of the local JPEG.

`t603_write_rows.py` opens with a guard: the record on disk must still equal the
saved before-copy, and `rows` must be absent, or it stops. Rerunning it now ends
at `AssertionError: record changed on disk since the backup` (the before-copy
still carries the pre-write bytes) with the record untouched, so the write cannot
be applied twice.

## 6. Limitations and open questions

1. **C2 still fails on sheet_08, by instruction.** The ticket said no pass block,
   so no pass block was written. The record therefore carries four transcribed
   rows that C2 cannot see. This is a deliberate stop, not an oversight, and the
   next ticket closes it by writing the pass block over rows 1-4 (or 1-15).
2. **The view-projection side effect is now confirmed on a second sheet.** T578
   flagged that a record can carry boxed rows and still be scored as fifteen
   unboxed ones. That is exactly what happens here, so the bug is not specific to
   sheet_07. A one-line fix in `label_view` — prefer a present `rows` list — or an
   explicit projection warning would remove the false reading. Not done here: it
   is outside this ticket and would change checker behaviour mid-sequence.
3. **The pass is partial.** Rows 5-15 are not in `rows[]`, so C3 can never pass
   and completeness is unenforced (no `minItems` on `rows`, the same gap T548 and
   T578 recorded).
4. **One reader, not double-annotated.** `double_annotated` is not asserted; no
   second pass exists on this sheet, and the "cold second read" in section 3 is
   the same reader on fresh crops, not an independent annotator.
5. **Not a blind read.** `groundTruthVotes` was visible before the read, as
   disclosed in section 3. The four rows agree with it, but the agreement is not
   independent corroboration.
6. **The row-3 hole count is a threshold artefact.** The blue mask leaves a 6 px
   break in the loop's right edge at y 1895-1899, so a 4-connected hole count
   returns 0 while the 5x crop reads a closed zero. The record says both, rather
   than claiming a hole the mask cannot show.
7. **The `4` in row 1 is an interpretation of a long descender.** The stroke runs
   from y 1624 to 1716 across the printed rule. Length, angle and the crossbar at
   y 1666-1676 support `4`; another reader could want it noted as a correction
   stroke. The note describes the shape and the box includes the whole stroke.

## 7. Artifacts

| Item | Path or hash |
|---|---|
| Updated record | `labels/sentinel3/records/SENT3-08.json`, 3,979 B, `df59645d…b777` |
| Record before | `~/.hermes/cache/scratch/t603/SENT3-08.before.json`, 1,381 B, `905137a9…5ecc` |
| Rows block | `docs/evidence/t603_rows_1_4.json`, 1,802 B, `240cc450…8188` |
| Write script (and its transcript) | `docs/evidence/t603_write_rows.py`, `docs/evidence/t603_write_rows.txt` |
| Box measurement (and its output) | `docs/evidence/t603_measure_boxes.py`, `docs/evidence/t603_measure_boxes.txt` |
| QC overlay | `docs/evidence/t603_qc_rows_1_4.jpg`, 258,520 B |
| Record checks | `docs/evidence/t603_checks.py`, `docs/evidence/t603_checks.txt` |
| C2 contract tests | `docs/evidence/t603_c2_contract_tests.txt` |
| CLI before / after | `docs/evidence/t603_cli_sheet08_before.txt`, `docs/evidence/t603_cli_sheet08_after.txt` |
| One-sheet manifests | `~/.hermes/cache/scratch/t603/sheet08_only_{before,after}.json` |
| Read crops | `~/.hermes/cache/scratch/t603/` (`s08_overview.png`, `layout_r1_5.png`, `fig_r1..4.png`, `word_r1..4.png`, `zoom_r3.png`, `zoom_r4.png`, `cold_0.png`, `cold_1.png`) |
