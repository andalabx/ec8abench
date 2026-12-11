# T648: sheet_12 rows 1-4 brought to the C2 per-row field set

Ticket T648. Date 2026-12-09 (UTC). Author: Pierce Anda.
Repo: `/home/pierce/work/naijaocr-bench`.
Scope: read positions 1-4 of `labels/sentinel3/img/sheet_12.jpg` (A, AA, AAC, ADC)
and put them in `labels/sentinel3/records/SENT3-12.json` with the T578 per-row
field set (position, party, votes, state, bbox, ink, note), measuring each box by
the T637 method. `groundTruthVotes` compared only after the write, no annotation
pass block, no other sheet, no network request. Proof required:
`python3 -m unittest tests.test_c2_contract` still passes.

## 1. Result

Four rows were read from the page and written. The record's sha256 changed from
`f50a89ace866879ef1d97c40eeb367ce0490cabe5a1407d9f5137a2f10d1f408` (7,852 B) to
`e4b1f7fde38dbc71c915a282c97af419db43f87e1647005540756f033bfe56f6` (11,501 B).

One thing about this record has to be said first, because it changes what
"append" means here. `SENT3-12.json` was **not** empty of rows. It already carried
all fifteen positions as bare manifest rows: position, party, votes, state, ink
and a T351 box, with no `note`. Appending four more blocks would have produced
nineteen rows with positions 1-4 twice. So the write completed the existing four
rows to the ticket's field set: each gained a `note`, and each `bbox` was
replaced by the t637 measurement. No row was added, removed or renumbered.

| Position | Party | Votes | State | Ink | bbox [x, y, w, h] | Ink fraction |
|---:|---|---:|---|---|---|---:|
| 1 | A | 159 | PRESENT | hand | 1124, 1430, 152, 73 | 0.214 |
| 2 | AA | 0 | PRESENT | hand | 1156, 1536, 50, 72 | 0.156 |
| 3 | AAC | 0 | PRESENT | hand | 1154, 1644, 46, 66 | 0.230 |
| 4 | ADC | 1 | PRESENT | hand | 1165, 1747, 19, 72 | 0.380 |

The votes did not change. The boxes did, and one of them mattered:

| Party | T351 box | T648 box | Change |
|---|---|---|---:|
| A | 1124, 1430, 152, 72 | 1124, 1430, 152, 73 | +1 px tall |
| AA | 1162, 1541, 33, 40 | 1156, 1536, 50, 72 | +17 px wide, +32 px tall |
| AAC | 1155, 1645, 45, 65 | 1154, 1644, 46, 66 | +1 px each |
| ADC | 1166, 1748, 18, 70 | 1165, 1747, 19, 72 | +1 px wide, +2 px tall |

The AA box was not a box around the mark. It covered 1,320 px of a mark that
occupies 3,600 px, and the record's own T438 note already said so ("the AA mark
continues about 27 px below and 11 px right of its box"). A C2 checker that
counts boxes rather than looking at them would have called that row evidenced.
After this ticket the box is the ink extent.

**C2 was already passing on this record before the write, and it still passes.**
`check_c2` returns PASS both before and after, with the same reason: two complete
annotation passes, 18 of 18 transcribed values carrying a bbox. This ticket added
no pass block and did not need one, because passes 1 and 2 from T351 and T438 are
already in the record. The published schema validates the record before and after.

## 2. The four record blocks, as written

Extracted from the record, not retyped: `docs/evidence/t648_rows_1_4.json`
(3,444 B, sha256 `686a7842faf4830eedd1518019a2c1faed18b8a7969414eb22df5ee90ab3bc71`).

```json
[
 {
  "bbox": [1124, 1430, 152, 73],
  "ink": "hand",
  "note": "IN FIGURES '159' in three separate strokes, no leading zero and no flanking dash anywhere in x 900-1420: the 1 at x 1124-1136, y 1431-1502, a slanted stem with no top flag whose foot runs to x 1124-1129 at y 1484-1502; the 5 at x 1171-1225, y 1436-1494, top bar y 1436-1440 across x 1171-1225, stem down the x 1171-1179 columns to y 1467, bowl closing at y 1487-1494 across x 1174-1214, its right shoulder at x 1217, y 1471-1476; the 9 at x 1238-1275, y 1430-1501, a closed upper loop y 1430-1458 whose tail descends the x 1252-1259 columns to y 1501. IN WORDS 'one hundred and' over 'fifty nine', lowercase, two lines inside the same cell at x 1472-2095, y 1428-1511; the words are the independent check on the leading 1, which the figures column writes as a bare stroke. The box is the union of the three glyphs, so the two wide inter-glyph gaps are inside it by construction.",
  "party": "A",
  "position": 1,
  "state": "PRESENT",
  "votes": 159
 },
 {
  "bbox": [1156, 1536, 50, 72],
  "ink": "hand",
  "note": "IN FIGURES a written 0: one tilted closed oval, x 1156-1205, y 1536-1607, leaning right so its top sits at x 1190-1195 (y 1536-1538) and its foot at x 1156-1167 (y 1601-1607). The blue mask breaks the lower-right arc into a detached 9 px piece at x 1190-1198, y 1588-1595, plus a 5 px fragment at x 1173-1176, y 1604-1605; in the 4x crop and in the per-column y-runs both pieces are continuous with the loop, so the box takes them rather than clipping the arc. No flanking dash on either side anywhere in x 900-1420. IN WORDS the cell carries no word at all, only two parallel horizontal pen dashes at x 1607-1813, y 1526-1590. A transcribed written zero, so PRESENT with votes 0; a cell carrying only a strike and no figure would be UNREAD, and this is not that.",
  "party": "AA",
  "position": 2,
  "state": "PRESENT",
  "votes": 0
 },
 {
  "bbox": [1154, 1644, 46, 66],
  "ink": "hand",
  "note": "IN FIGURES a written 0: a tilted closed oval, x 1154-1199, y 1644-1709 - top bar y 1645-1651 across x 1173-1193, left arc down the x 1154-1166 columns to y 1705, base arc x 1162-1180 closing at y 1709, right arc up the x 1195-1199 columns to y 1660. Inside the top of the loop the stroke carries extra pen ink at x 1174-1177, y 1653-1660 and x 1186-1189, y 1650-1661, the entry curl; it is one 8-connected component with the loop, so the box necessarily holds it, and no separate flanking dash exists on this row. IN WORDS no word: two horizontal pen dashes at x 1608-1841, y 1667-1703. A transcribed written zero, so PRESENT with votes 0; an empty cell would be UNREAD.",
  "party": "AAC",
  "position": 3,
  "state": "PRESENT",
  "votes": 0
 },
 {
  "bbox": [1165, 1747, 19, 72],
  "ink": "hand",
  "note": "IN FIGURES a single 1: one stroke, x 1165-1183, y 1747-1818 - a near-vertical body in the x 1171-1177 columns, a rightward top flag at x 1178-1183, y 1750-1761, a mask break at x 1170, y 1771-1774, and a foot that runs left to x 1165 at y 1794-1818. It is a 1 and not a 7: the body is near-vertical and the foot turns left, where a 7 would carry a long horizontal bar and a diagonal body. No flanking dash within x 900-1420. IN WORDS 'one', lowercase, x 1576-1701, y 1772-1824. Written figure, not a blank.",
  "party": "ADC",
  "position": 4,
  "state": "PRESENT",
  "votes": 1
 }
]
```

The sentence appended to `notes`, verbatim:

> T648 completed positions 1-4 (A, AA, AAC, ADC) to the T578 per-row field set:
> each of the four rows gained a note and its box was re-measured from the JPEG by
> the T637 ink-extent method (docs/evidence/t648_measure_boxes.py), which changed
> rows[1] (AA) from [1162, 1541, 33, 40] to [1156, 1536, 50, 72] and moved the
> other three boxes by 1-2 px, because the T351 boxes were drawn to +-10 px and the
> AA box covered only part of its slanted zero. The four votes were read again from
> the page and agree with the values already recorded; no vote was changed,
> positions 5-15 were left byte-equal, no annotation pass block was added and no
> other sheet was touched. groundTruthVotes was not read before the write and was
> compared only afterwards, in docs/evidence/t648_checks.py.

## 3. How the four rows were read

The image was opened from disk: 3,072 x 4,096 RGB, 3,815,549 B, sha256
`aae04196b7f7766e22b89b059aa01d7d6e0c171a0005998f3f33bbef507ddab1`, which equals
`image.sha256` in the record. Median luminance 189, 5th percentile 105, so this
page is a bright photograph and the blue mask isolates ink cleanly (overall mask
fraction 0.0105). The sheet is upright with a slight tilt; nothing was rotated.

Reading was local crops of the local JPEG: a 2x band of the printed S/N, party
and figures columns covering rows 1-5 (`band_r1_8.png`), a 2x wide band with the
printed numbering (`wide_r1_6.png`), 4x per-row figure cells, 8x on rows 1 and 4,
and the IN WORDS column at 3x to 5x. The row order was read off the printed
number and party columns rather than assumed from the manifest: 1 A, 2 AA,
3 AAC, 4 ADC, with the party abbreviations typeset, not handwritten.

| Position | Party | IN FIGURES | IN WORDS | Record |
|---:|---|---|---|---:|
| 1 | A | 159, no leading zero, no dash | "one hundred and" over "fifty nine", two lines | 159 |
| 2 | AA | written 0, tilted closed loop | no word, two horizontal pen dashes | 0 |
| 3 | AAC | written 0, tilted closed loop | no word, two horizontal pen dashes | 0 |
| 4 | ADC | 1, top flag right, foot left | "one" | 1 |

Three points from the read:

- **Row 1 is settled by its word cell, not by the figures column alone.** The
  figures column writes the leading 1 as a bare slanted stroke with no flag, which
  reads as a 1 only because the cell sits left of a 5 and a 9 with wide gaps. The
  words cell says "one hundred and fifty nine" on two lines, and that is the
  independent confirmation.
- **Rows 2 and 3 have no word at all.** Their IN WORDS cells carry two parallel
  horizontal pen dashes each and no letters. The figures cells carry written
  zeros, so both rows are PRESENT with votes 0. The dash-only words cell is not a
  cancellation of the row: the rule that makes a cell UNREAD is a figures cell with
  a strike and no figure, and neither of these is that.
- **Row 4 is a 1, not a 7.** The body is near-vertical and the foot turns left;
  a 7 would carry a long horizontal top bar and a diagonal body.

**Disclosure, and the honest weakness.** The digits and words were read through
this host's vision tool on local crops, not by unaided eye. No OCR package ran, no
bench model was invoked and no network request was made. The weakness is specific
to this record: `SENT3-12.json` already carried rows 1-4 with votes 159, 0, 0, 1,
and I read the record before I read the image, because the write requires it. The
four values I read from the page agree with those rows, but the read was not blind
to them, so agreement here is self-consistency, not independent corroboration.
What is independent is the `groundTruthVotes` comparison, and that was run only
after the write (section 5).

## 4. How the boxes were measured

Every box is an ink extent computed from pixels, with the mask the T508 to T637
line has used unchanged: `(B-R) > 12`, `(B-G) > 8`, luminance < 185.

- a fixed window per row that holds the figure and excludes the printed rules and,
  where present, the word-cell dashes;
- the box is the union extent of the mask inside that window.

Windows: row 1 x 1110-1289, y 1415-1511; row 2 x 1140-1219, y 1526-1614;
row 3 x 1140-1214, y 1636-1717; row 4 x 1155-1194, y 1738-1824.

The windows were fixed from the ink, not from the boxes already in the record.
`docs/evidence/t648_band_probe.py` printed a row profile and the 8-connected
components of the mask across x 900-1420, which gave the glyph extents directly:
row 1 has three separate strokes at x 1124-1136, x 1171-1225 and x 1238-1275; row
2 one loop at x 1156-1205 with two mask fragments inside the same stroke; row 3
one component at x 1154-1199; row 4 one stroke at x 1165-1183. The IN WORDS
column begins at x 1472 on row 1 and x 1576 on row 4, and its dashes on rows 2
and 3 sit at x 1607-1813 and x 1608-1841, so no word-cell ink can enter a window.

Three checks on each box, from `docs/evidence/t648_measure_boxes.txt`:

- **no clipping.** The pixel row and column immediately outside each box, inside
  its window, carry 0 ink on all four sides for all four rows. The box is bounded
  by the ink, not by the window.
- **no window contact.** Every box sits at least 6 px inside its window on every
  side, so no side of a box is a window edge.
- **an independent re-measure.** `docs/evidence/t648_remeasure.py` is separate
  code: a per-pixel `getpixel()` loop, no numpy, no reuse of the measurement
  script. It returns the four boxes exactly.

    row 1 A    bbox [1124, 1430, 152, 73]  tight [1124, 1430, 152, 73]  EXACT  ink 2379  frac 0.214
    row 2 AA   bbox [1156, 1536,  50, 72]  tight [1156, 1536,  50, 72]  EXACT  ink  561  frac 0.156
    row 3 AAC  bbox [1154, 1644,  46, 66]  tight [1154, 1644,  46, 66]  EXACT  ink  697  frac 0.230
    row 4 ADC  bbox [1165, 1747,  19, 72]  tight [1165, 1747,  19, 72]  EXACT  ink  520  frac 0.380

`docs/evidence/t648_qc_rows_1_4.jpg` draws each window in green and each measured
box in red on the page at 3x. A visual check of that overlay found each red box
covering its figure and no printed rule, no dash and no neighbouring mark.

Two notes on the boxes:

- **Row 2 is 50x72, and that is the point of the ticket.** The AA zero is a
  tilted oval, not an upright one: its top is at x 1190 and its foot at x 1156, so
  a box drawn around the middle of the stroke clips both ends. The T351 box did
  exactly that. The mask also breaks the lower-right arc into two fragments, at
  x 1190-1198 y 1588-1595 and x 1173-1176 y 1604-1605; both are continuous with
  the loop at 4x, so the box takes them.
- **Row 1's box is the union of three glyphs with wide gaps,** so its ink
  fraction, 0.214, is lower than the three single-glyph rows even though the box
  holds 2,379 ink pixels, and its width, 152 px, is by far the largest of the four.

## 5. Verification

The test the ticket names passes after the write:

    python3 -m unittest tests.test_c2_contract
    ..........
    ----------------------------------------------------------------------
    Ran 10 tests in 0.031s

    OK

Exit 0. Transcript `docs/evidence/t648_c2_contract_tests.txt`. The test reads the
published schema and `naijaocr_bench.admissibility`, and it builds its records
synthetically, so it does not consume `SENT3-12.json`. It proves the six-item C2
contract is intact, not that this record satisfies it.

`groundTruthVotes` comparison, run **after** the write, from
`docs/evidence/t648_checks.txt`:

    position  1 A    record 159  groundTruth 159  agree
    position  2 AA   record   0  groundTruth   0  agree
    position  3 AAC  record   0  groundTruth   0  agree
    position  4 ADC  record   1  groundTruth   1  agree
    4 of 4 rows agree

    all fifteen rows: mismatches none; record row sum 287, groundTruthVotes sum 287
    rows 1-4: record 160, groundTruthVotes 160

No mismatch was found, so nothing had to be recorded as one. The comparison is
one-directional by design: it can confirm these four values and it cannot prove
the read, because the same four numbers were already in the record.

Structural checks, same file:

    rows 5-15 byte-equal to the before-copy: True
    positions in order: [1, 2, ... 15]
    rows now carrying a note: [1, 2, 3, 4]
    C2 before PASS  18 of 18 transcribed values carry a bbox
    C2 after  PASS  18 of 18 transcribed values carry a bbox
    schema before valid / schema after valid

The write script asserts its own preconditions and stops rather than overwrite:
the record on disk must still equal the saved before-copy, there must be exactly
fifteen rows in order, rows 1-4 must carry no `note` yet, and the votes read off
the page must equal the votes already in the record (a disagreement would be a
CONFLICT and the script would stop). Rerunning it now ends at `AssertionError:
record changed on disk since the backup`, so the write cannot be applied twice.

No other file under `labels/` was modified. `SENT3-05.json` is still
`40791e6e3886537c8dcb39cbc52547c7e61c471ea29aa0a9883fdf6181aafa1e`,
`manifest.json` still `75ac609a39000a2ef0b0a195c67a60bdeeb910177eac66475bd25e33ad9ebc9d`,
`records_manifest.json` still `0902fa6e1c2bc52a0e6508c62025efb91ffac2a789c5c42e6520c4431251ef48`,
and the JPEG is unchanged at `aae04196...ddab1`. Only `SENT3-12.json` was written
by this ticket (mtime 20:19 local, 19:19Z). The latest earlier record mtime is
`SENT3-08.json` at 19:50 local, from the ticket before this one; every other
record is older than that.

## 6. Limitations and open questions

1. **"Append" could not be taken literally.** The record already held positions
   1-4 as bare rows, so a literal append would have duplicated four positions. The
   write completes the existing rows instead. A reader who expected four new
   blocks should check section 1: the record has fifteen rows, not nineteen.
2. **The read was not blind.** The record's own row values were visible before the
   image was read, as disclosed in section 3. The `groundTruthVotes` block was not
   read until after the write, which is what the ticket required, but it held the
   same four numbers.
3. **One reader.** `double_annotated` stays false. Passes 1 and 2 were both made
   by the same reader, and this ticket adds a third read of the same four cells by
   that reader, not an independent annotator.
4. **The words cells of rows 2 and 3 are empty of words.** Two pen dashes each.
   This does not change the row state, because the figures cells carry written
   zeros, but a reviewer who treats an empty words cell as an incomplete entry
   would score these two rows differently. The note on each row says what the cell
   holds so the call can be checked.
5. **`records_manifest.json` is now a stale copy of this record.** It is a
   generated bundle of the three gold records from yesterday (mtime 2026-12-08
   22:27) and it still carries the T351 boxes and one pass for `SENT3-12`. Any CLI
   run against that bundle will not see the T648 boxes. It was regenerating gold
   record copies, outside this ticket, and every earlier row ticket in this
   sequence left it alone for the same reason.
6. **Two mask breaks are described rather than healed.** Rows 2 and 4 each have a
   small gap in the ink at this threshold, and the notes say where the gap is
   rather than implying a continuous stroke the mask cannot show.
7. **C2 was already green, so this ticket changes no verdict.** That is worth
   stating plainly: the value here is four rows that can be audited (a note, and a
   box that is the ink extent), plus the discovery that the AA box, which the
   checker counted as evidence, covered less than 40 per cent of its mark.

## 7. Artifacts

| Item | Path or hash |
|---|---|
| Updated record | `labels/sentinel3/records/SENT3-12.json`, 11,501 B, `e4b1f7fd...56f6` |
| Record before | `~/.hermes/cache/scratch/t648/SENT3-12.before.json`, 7,852 B, `f50a89ac...d1f408` |
| Rows block | `docs/evidence/t648_rows_1_4.json`, 3,444 B, `686a7842...b3bc71` |
| Write script and transcript | `docs/evidence/t648_write_rows.py`, `docs/evidence/t648_write_rows.txt` |
| Box measurement and output | `docs/evidence/t648_measure_boxes.py`, `docs/evidence/t648_measure_boxes.txt` |
| Band probe and slices | `docs/evidence/t648_band_probe.py`/`.txt`, `docs/evidence/t648_slices.py`/`.txt` |
| Independent re-measure | `docs/evidence/t648_remeasure.py`, `docs/evidence/t648_remeasure.txt` |
| Crop scripts and log | `docs/evidence/t648_crops.py`, `t648_crops2.py`, `t648_crops3.py`, `t648_crops.txt` |
| QC overlay | `docs/evidence/t648_qc_rows_1_4.jpg`, 224,605 B, `5db8f582...07b943` |
| Record checks | `docs/evidence/t648_checks.py`, `docs/evidence/t648_checks.txt` |
| C2 contract tests | `docs/evidence/t648_c2_contract_tests.txt` |
| Read crops | `~/.hermes/cache/scratch/t648/` (`band_r1_8.png`, `wide_r1_6.png`, `fig_r1..r4.png`, `fig_r1_8x.png`, `fig_r4_8x.png`, `words_r1..r4.png`) |
