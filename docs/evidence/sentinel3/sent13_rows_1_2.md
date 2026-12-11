# T652: sheet_13 positions 1-2 added to SENT3-13.json as a `rows` array

Ticket T652. Date 2026-12-09 (UTC, written 19:36Z). Author: Pierce Anda.
Repo: `/home/pierce/work/naijaocr-bench`.
Scope: read positions 1 and 2 of `labels/sentinel3/img/sheet_13.jpg` (A, AA) and
add a `rows` array to `labels/sentinel3/records/SENT3-13.json` using the T578
per-row field set (position, party, votes, state, bbox, ink, note), measuring
each box by the T637 ink-extent method, with no value reused from
`groundTruthVotes` before the write. Every existing key stays byte-identical.
`groundTruthVotes` is compared only after the write and a mismatch would be
recorded, never edited away. No annotation pass block, no other sheet, no
network.

## 1. Result

Two rows were read from the page and written. The record's sha256 changed from

    b2438efa423e1c9d21235ed59a546e0f1bc207a6eb6c3cf20c487cd3c68a84d5   (1,379 B, before)

to

    a3ac7098522c11e9e540473b326dd642de419b91cba2715ce96f1e047f69a0dc   (3,539 B, after)

| Position | Party | Votes | State | Ink | bbox [x, y, w, h] | Ink px | Ink fraction |
|---:|---|---:|---|---|---|---:|---:|
| 1 | A | 261 | PRESENT | hand | 966, 1520, 214, 79 | 3,724 | 0.220 |
| 2 | AA | 2 | PRESENT | hand | 971, 1630, 247, 84 | 4,355 | 0.210 |

Both votes agree with `groundTruthVotes` when compared after the write
(section 5). No mismatch was found, so nothing had to be recorded as one.

`SENT3-13.json` carried **no `rows` key at all** before this ticket: it is a
manifest row in the canonical `sort_keys=True, indent=1` serialisation with the
ten keys the ticket names and nothing else. So "add a rows array" is literally
what happened - one new top-level key, ten untouched keys - rather than an
append to an existing array. The write script proves the serialisation step is
lossless before it touches the file: re-dumping the parsed before-copy
reproduces the file byte for byte (1,379 B in, 1,379 B out), which is what makes
"byte-identical" a claim about bytes and not about JSON values.

## 2. What the page says

The image was opened from disk: 3,072 x 4,096 RGB, 3,945,116 B, sha256
`d9c44285c2e80f5ae55240cc36676e2e4f4ec31d6e7e54305d7ed822fdf1489c`. Median
luminance 165, 5th percentile 68 - a darker photograph than sheet_12 (median
189), and its overall blue-mask fraction is 0.0503 against 0.0105 there. The
mask still isolates the pen ink cleanly at the T508..T648 thresholds, but on
this page the **printed** rules and party letters fall out of the mask, so the
box measurement is blue ink only and the printed column had to be read
visually rather than by mask.

Row order was read off the printed S/N and party columns, not assumed:

| Position | S/N (printed) | Party (printed) | IN FIGURES | IN WORDS | Record |
|---:|---:|---|---|---|---:|
| 1 | 1 | A | 261, three digits, no leading zero | "TWO HUNDRED AND" / "SIXTY - ONE", two lines | 261 |
| 2 | 2 | AA | 002, zero-padded to three digits | "Two", single line | 2 |

The page header was read as well, and it agrees with the record's existing
identity keys: "2026 OSUN STATE GOVERNORSHIP ELECTION", boxed "FORM EC 8A",
S/N 0001298, IFE EAST / MOORE / IFE CITY COLLEGE ILESHA ROAD. Those keys were
**not** edited; the ticket requires them byte-identical, so this corroboration
lives only here in the evidence.

Two points from the read:

- **Row 1's leading digit is a 2, not a 0 or a 1.** The figures cell holds three
  separate glyphs at x 966-1040, x 1057-1125 and x 1166-1179. A leading zero
  would have been a fourth glyph, and the mask shows none. The 1 is a bare
  vertical stroke 14 px wide - a 1 and not a 7, because a 7 needs a horizontal
  bar across the top and this stroke has neither a top flag nor a foot.
- **Row 2 is zero-padded.** The cell literally reads `002`, written as two
  tilted closed ovals and a 2. The value transcribed is the number 2. Sheet_12
  writes bare `0` in the same column, so the padding is a property of this
  enumerator's hand, not of the form; a consumer that string-compares figure
  cells across sheets would see `002` and `0` and must not read that as a
  disagreement.

**Disclosure, and the honest weakness.** The digits and words were read through
this host's vision tool on local crops (listed in section 7), not by unaided eye.
No OCR package ran, no bench model was invoked, and no network request was made.
The record's `groundTruthVotes` block was on screen when I first opened the file
to check whether a `rows` key existed - it contains A 261 and AA 2 - so this read
was **not blind to the answer**. No value was copied from it: the measure script
hard-codes 261 and 2 only after the crops were read and the mask showed three
glyphs per row, and the row document was built from the glyph extents. But
agreement with `groundTruthVotes` is therefore self-consistency, not independent
corroboration. What is independent is the arithmetic below.

The two rows are constrained from two sides. The figures cell and the words cell
are separate transcriptions by the same enumerator: row 1 writes 261 and spells
"two hundred and sixty-one"; row 2 writes 002 and spells "Two". Neither cell
alone would settle row 1's leading digit, because the 1 is a bare stroke - the
word cell is the check.

## 3. How the boxes were measured

Every box is an ink extent computed from pixels, with the mask the T508 to T648
line has used unchanged: `(B-R) > 12`, `(B-G) > 8`, luminance < 185.

- a fixed window per row that holds the figure and nothing else;
- the box is the union extent of the mask inside that window.

Windows: row 1 x 950-1249, y 1500-1617; row 2 x 950-1249, y 1622-1724.

The windows were fixed from the ink, not from any box in the record - there was
none to copy. `docs/evidence/t652_band_probe.py` and `t652_slices.py` printed a
row profile restricted to x 940-1250 and the column runs of each band. That gave
the glyph extents directly: row 1 three strokes at x 966-1040, x 1057-1125,
x 1166-1179 with gaps x 1041-1056 and x 1126-1165; row 2 three strokes at
x 971-1043, x 1063-1132, x 1140-1217 with gaps x 1044-1062 and x 1133-1139. The
IN WORDS column starts near x 1350 on this page, and x 1219-1349 carries 0 ink on
both bands; the band above row 1 (y 1495-1504) and the gap between the two rows
(y 1612-1629) carry 0 ink in x 940-1250. So no word-cell ink, no printed rule
and no neighbouring row can enter a window.

Three checks on each box, from `docs/evidence/t652_measure_boxes.txt`:

- **no clipping.** The pixel row and column immediately outside each box, inside
  its window, carry 0 ink on all four sides for both rows. The box is bounded by
  the ink, not by the window.
- **no window contact.** Row 1 sits 16 / 70 / 20 / 19 px inside its window on
  L / R / T / B; row 2 sits 21 / 32 / 8 / 11 px inside. No side of a box is a
  window edge, and the first and last six columns of each window hold 0 ink.
- **an independent re-measure.** `docs/evidence/t652_remeasure.py` is separate
  code: a per-pixel `getpixel()` loop, no numpy, no reuse of the measurement
  script. It returns both boxes exactly.

    row 1 A    bbox [966, 1520, 214, 79]  tight [966, 1520, 214, 79]  EXACT  ink 3724  frac 0.220
    row 2 AA   bbox [971, 1630, 247, 84]  tight [971, 1630, 247, 84]  EXACT  ink 4355  frac 0.210

`docs/evidence/t652_qc_rows_1_2.jpg` draws each window in green and each measured
box in red on the page at 3x. A visual check of that overlay found each red box
covering its figure with no printed rule, no word-cell ink and no neighbouring
mark inside, and the digits inside read 261 and 002.

One property of the boxes worth stating: both are unions of three glyphs, so both
contain inter-glyph white space by construction - 16 px and 40 px on row 1, 19 px
and 7 px on row 2. Row 1's second gap is the widest thing in either box, and it is
the reason its ink fraction (0.220) sits near row 2's (0.210) even though it holds
fewer ink pixels. A box per glyph would be three boxes; the T578 field set asks
for one box per row, so the union is deliberate.

## 4. The write

`docs/evidence/t652_write_rows.py` asserts four things before it writes and stops
rather than overwrite:

1. the record on disk is byte-equal to the saved before-copy;
2. it carries no `rows` key (so the write cannot be applied twice);
3. its top-level key set is exactly the ten keys the ticket names;
4. the boxes written are the integers from the measurement, and the votes are the
   values read off the page.

`groundTruthVotes` is not read by that script at all. It does not touch `notes`:
the ticket requires every existing key byte-identical, so the pre-existing T414
narrative stays exactly as it was, including its claim that the fifteen row
figures sum to 372.

Position 1, as written (extracted from the record, not retyped):

```json
{
 "bbox": [966, 1520, 214, 79],
 "ink": "hand",
 "note": "IN FIGURES '261' in three separate strokes, no leading zero and no flanking dash: the 2 at x 966-1040, y 1520-1598, an open-top 2 - a free hook at the upper left, the crown of the arc over the top to the right, a steep diagonal down to the lower left, a small closed triangular loop where the diagonal meets the baseline, then a flat base running right; the 6 at x 1057-1125, y 1521-1592, an open stem from a free tip at the top right curving down the left into a closed oval bowl; the 1 at x 1166-1179, y 1523-1594, one bare near-vertical stroke 14 px wide with no top flag and no foot, which is a 1 and not a 7 because a 7 needs a horizontal bar across the top. The box is the union of the three glyphs, so the gaps x 1041-1056 and, much wider, x 1126-1165 are inside it by construction. IN WORDS 'TWO HUNDRED AND' over 'SIXTY - ONE', upper case block letters, two lines in the same cell starting at x 1350, y 1505-1611; the words are the independent check on the figures cell and read 261 too.",
 "party": "A",
 "position": 1,
 "state": "PRESENT",
 "votes": 261
}
```

Position 2, as written:

```json
{
 "bbox": [971, 1630, 247, 84],
 "ink": "hand",
 "note": "IN FIGURES '002', a zero-padded three-digit entry: the first 0 at x 971-1043, y 1636-1713 and the second 0 at x 1063-1132, y 1636-1710, each a right-slanted closed oval traced counter-clockwise, with no stem leaving the loop, so neither is a 6 or a 9; the 2 at x 1140-1217, y 1630-1696, an open-top 2 - left hook, crown of the arc, diagonal down to the left, horizontal base with an upward tick at each end. The gaps x 1044-1062 and x 1133-1139 are inside the union box by construction. No flanking dash before or after the three digits. IN WORDS 'Two' - capital T, lower-case w and o - a single line, with no dash and no second line in the cell. A transcribed written zero-padded entry, so PRESENT with votes 2; this page pads its figures to three digits, so the reading is the numeric value 2, not the string.",
 "party": "AA",
 "position": 2,
 "state": "PRESENT",
 "votes": 2
}
```

Extracted block: `docs/evidence/t652_rows_1_2.json`, 2,121 B, sha256
`3882b31ab8a0ba9cc4f298849a5f32c3618b8664116a865b37b6c28bc4e98561`.

## 5. Verification

### 5.1 Byte diff, before vs after

The strongest available proof that the ten existing keys are byte-identical is a
line diff of the two files: 30 added lines, **0 removed or modified lines**, all
30 inside the new `rows` block.

    byte diff: 30 added line(s), 0 removed line(s)
      removed lines: []
      every existing line survives unchanged: True

Key-level diff, top level:

    before keys: filename, form_read, groundTruthVotes, id, imageUrl, lga, notes, puCode, puName, ward
    after  keys: filename, form_read, groundTruthVotes, id, imageUrl, lga, notes, puCode, puName, rows, ward
    added: ['rows']   removed: []

    filename         identical: True      notes            identical: True
    form_read        identical: True      puCode           identical: True
    groundTruthVotes identical: True      puName           identical: True
    id               identical: True      ward             identical: True
    imageUrl         identical: True
    lga              identical: True

`rows` is inserted between `puName` and `ward`, which is where sorted key order
puts it; no other line moves.

### 5.2 groundTruthVotes, after the write

Run only after the file was written, from `docs/evidence/t652_checks.txt`:

    position  1 A    record 261  groundTruth 261  agree
    position  2 AA   record   2  groundTruth   2  agree
    2 of 2 rows agree
    record rows sum 263
    record groundTruthVotes block sum 372 (all 15 parties, untouched)

No mismatch was found, so nothing had to be recorded as one. The comparison is
one-directional: it can confirm these two values, and because the block was
visible before the read (section 2) it cannot prove the read.

### 5.3 C2 and the published schema, before and after

    C2 before FAIL  no annotation pass recorded (no annotator_id, pass number, start/finish timestamps or tool_version)
    C2 after  FAIL  no annotation pass recorded (no annotator_id, pass number, start/finish timestamps or tool_version)
    schema before 18 error(s)   schema after 17 error(s)
    gone:  ['rows must be a list']
    new:   []

This has to be said plainly: **C2 fails on this record before and after, for the
same reason and with the same reason string**, and the record is not
schema-valid either side of the write. `SENT3-13.json` is a manifest row, not a
full label record - it has no `annotations`, no `fields`, no `image`, no
`context` - and the ticket explicitly forbids adding an annotation pass block,
which is exactly the missing item C2 names. Adding two rows removed the one
schema error that was about the missing `rows` key and introduced none. This
ticket therefore makes the record more complete and no more admissible; it does
not move C2.

### 5.4 The test the ticket names

    python3 -m unittest tests.test_c2_contract
    ..........
    ----------------------------------------------------------------------
    Ran 10 tests in 0.031s

    OK

Exit 0. Transcript `docs/evidence/t652_c2_contract_tests.txt`. The test reads the
published schema and `naijaocr_bench.admissibility` and builds its records
synthetically, so it does not consume `SENT3-13.json`; it proves the six-item C2
contract is intact, not that this record satisfies it.

### 5.5 Nothing else moved

Only `SENT3-13.json` was written (mtime 2026-12-09 20:35 local, 19:35Z). Every
other record predates it; the newest, `SENT3-12.json`, is 20:19 local from T648.
Unchanged and re-hashed after the write:

| File | sha256 |
|---|---|
| `labels/sentinel3/manifest.json` | `75ac609a39000a2ef0b0a195c67a60bdeeb910177eac66475bd25e33ad9ebc9d` |
| `labels/sentinel3/records/SENT3-12.json` | `e4b1f7fde38dbc71c915a282c97af419db43f87e1647005540756f033bfe56f6` |
| `labels/sentinel3/img/sheet_13.jpg` | `d9c44285c2e80f5ae55240cc36676e2e4f4ec31d6e7e54305d7ed822fdf1489c` |

No network request was made by any script in this ticket; all of them open local
files only.

## 6. Limitations and open questions

1. **The record is now a partial rows array, and that is a hazard.** It holds
   positions 1-2 of 15. A consumer that sums `rows` gets 263, not the 372 valid
   votes the page reports and the `notes` narrative states. Nothing in the file
   says the array is partial - there is no `rows_complete: false`, and the ticket
   forbids touching `notes`. Anyone reading this record must know that rows is
   2 of 15 until later tickets fill the rest.
2. **C2 was failing before this ticket and still fails.** Adding rows cannot fix
   an absent `annotations` block, and the ticket rules one out. The record should
   not be used as an admissible label; it is a manifest row plus two audited
   rows.
3. **The read was not blind.** `groundTruthVotes` was on screen before the page
   was read, as disclosed in section 2. Agreement with it is self-consistency.
   The masking, the windows and the boxes were all derived from pixels and are
   unaffected; the *values* are the part that was not independently blinded.
4. **One reader.** `double_annotated` is not a key on this record and no pass
   block exists, so this is a single read by one person.
5. **No rotation was applied.** The page is slightly tilted; the boxes are
   axis-aligned extents in image coordinates, which is what a bounding box means
   here, but they are wider and taller than a tilted glyph's own footprint.
6. **Both boxes contain white space by construction** (three glyphs each). A
   checker that thresholds on ink fraction rather than on box-holds-ink would
   score these two rows low; 0.220 and 0.210 are correct for union boxes.
7. **The figures cells disagree in style across sheets.** This enumerator pads
   to three digits (`002`, `009`); sheet_12's wrote bare `0` and `1`. The
   transcription is the numeric value, which is the only reading that compares
   across sheets, but it is a judgement and the note records it.
8. **`records_manifest.json` was not regenerated.** It is a generated bundle and
   every earlier row ticket in this sequence left it alone for the same reason;
   any bundle-based CLI run will not see this `rows` array.

## 7. Artifacts

| Item | Path or hash |
|---|---|
| Updated record | `labels/sentinel3/records/SENT3-13.json`, 3,539 B, `a3ac7098...a0dc` |
| Record before | `~/.hermes/cache/scratch/t652/SENT3-13.before.json`, 1,379 B, `b2438efa...a84d5` |
| Rows block | `docs/evidence/t652_rows_1_2.json`, 2,121 B, `3882b31a...98561` |
| Write script and transcript | `docs/evidence/t652_write_rows.py`, `t652_write_rows.txt` |
| Box measurement and output | `docs/evidence/t652_measure_boxes.py`, `t652_measure_boxes.txt` |
| Band probe and slices | `docs/evidence/t652_band_probe.py`/`.txt`, `t652_slices.py`/`.txt` |
| Party-column probe and transcript | `docs/evidence/t652_party_check.py`, `t652_party_check.txt` |
| Independent re-measure | `docs/evidence/t652_remeasure.py`, `t652_remeasure.txt` |
| Crop scripts | `docs/evidence/t652_crops.py`, `t652_crops2.py`, `t652_crops3.py` |
| QC overlay | `docs/evidence/t652_qc_rows_1_2.jpg`, 211,376 B, `03a7a2cd...585094` |
| QC overlay, full page | `docs/evidence/t652_qc_rows_1_2_full.jpg`, 584,955 B, `e1e98e43...c42e13` |
| Record checks | `docs/evidence/t652_checks.py`, `t652_checks.txt` |
| C2 contract tests | `docs/evidence/t652_c2_contract_tests.txt` |
| Read crops | `~/.hermes/cache/scratch/t652/` (`band_r1_r4.png`, `row1_full.png`, `row2_full.png`, `party_col_r1_6.png`, `party_col_width.png`, `r1_26.png`, `r1_1.png`, `r2_00.png`, `r2_2.png`, `words_r1_wide.png`, `words_r2_wide.png`, `fig_r1.png`, `fig_r2.png`, `header_r1.png`) |
