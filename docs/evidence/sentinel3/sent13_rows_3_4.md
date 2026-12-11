# T655: sheet_13 positions 3-4 added to SENT3-13.json

Ticket T655. Date 2026-12-09 (UTC, written 20:03Z). Author: Pierce Anda.
Repo: `/home/pierce/work/naijaocr-bench`.
Scope: read positions 3 and 4 of `labels/sentinel3/img/sheet_13.jpg` (AAC, ADC)
and extend the existing `rows` array in `labels/sentinel3/records/SENT3-13.json`
using the T578 per-row field set (position, party, votes, state, bbox, ink, note),
measuring each box by the T637 ink-extent method, with no value reused from
`groundTruthVotes` before the write. Rows 1-2 must stay byte-equal and every
non-rows key byte-identical. `groundTruthVotes` is comparison-only after the
write and a mismatch would be recorded, never edited away. No annotation pass
block, no other sheet, no network.

## 1. Result

Two rows were read from the page and appended. The record's sha256 changed from

    a3ac7098522c11e9e540473b326dd642de419b91cba2715ce96f1e047f69a0dc   (3,539 B, before)

to

    5d8ea288a0dda193963eef56b5bc68b2c793db53f1b1b59dc55af34cfeb50323   (6,389 B, after)

| Position | Party | Votes | State | Ink | bbox [x, y, w, h] | Ink px | Ink fraction |
|---:|---|---:|---|---|---|---:|---:|
| 3 | AAC | 2 | PRESENT | hand | 976, 1743, 243, 79 | 3,934 | 0.205 |
| 4 | ADC | 9 | PRESENT | hand | 988, 1847, 225, 85 | 4,173 | 0.218 |

Both votes agree with `groundTruthVotes` when compared after the write
(section 5.2). No mismatch was found, so nothing had to be recorded as one.

The `rows` array already existed from T652 with positions 1-2, so this is an
append, not a new key. The file keeps the canonical `sort_keys=True, indent=1`
serialisation and still has the same eleven top-level keys. Rows 1-2 are
byte-equal after the write: their raw row text hashes are unchanged, 1,162 B and
976 B, `3eb8c891653a...` and `8a3b93a120e7...`.

## 2. What the page says

The image was opened from disk: 3,072 x 4,096 RGB, 3,945,116 B, sha256
`d9c44285c2e80f5ae55240cc36676e2e4f4ec31d6e7e54305d7ed822fdf1489c`. Median
luminance 165, 5th percentile 68, blue-mask fraction 0.0503, the same
photograph T652 read.

The page has fifteen party rows in bands down the page. The band probe in
`docs/evidence/t655_band_probe.txt` lists all fifteen; the third and fourth are
`y 1743-1821` and `y 1847-1931`. Row order was read off the printed S/N and
party columns, not assumed:

| Position | S/N (printed) | Party (printed) | IN FIGURES | IN WORDS | Record |
|---:|---:|---|---|---|---:|
| 3 | 3 | AAC | 002, zero-padded to three digits | "TWO", single line | 2 |
| 4 | 4 | ADC | 009, zero-padded to three digits | "NINE", single line | 9 |

Two points from the read:

- **Both cells are zero-padded, and both are short words.** The figures cells
  hold three glyphs each, `002` and `009`. The word cells are the same
  enumerator's hand as rows 1-2: `TWO` in capitals at x 1539-1779, and `NINE` in
  capitals at x 1517-1800. Neither word cell carries a dash or a second line.
- **The third glyph of row 4 is a 9 and the figures cell itself proves it.** The
  two leading glyphs of that cell are closed ovals with no stem. The third has a
  bowl at the top and a stem running down to the baseline, and its enclosed
  counter is 1,053 px against 2,296 and 2,636 px for the two zeros. Section 3
  gives the measurement.

**Disclosure.** The digits and words were read through this host's vision tool on
local crops (section 7), not by unaided eye. No OCR package ran, no bench model
was invoked, and no network request was made. The `groundTruthVotes` block was on
screen when I first opened the record to check that a `rows` key existed, and it
contains AAC 2 and ADC 9, so this read was **not blind to the answer**. No value
was copied from it: the measure script hard-codes 2 and 9 only after the two
crops were read and the mask showed the counter topology in section 3, and the
row document was built from the glyph extents. But agreement with
`groundTruthVotes` is therefore self-consistency, not independent corroboration.

What is independent is the two-cell check. The figures cell and the words cell
are separate transcriptions by the same enumerator. Row 3 writes `002` and spells
`TWO`; row 4 writes `009` and spells `NINE`. A misread of the figures would have
to be repeated in a different notation in the same row to go unnoticed.

**A weakness worth naming.** The printed party letters and the printed rules fall
outside the blue mask on this page. `docs/evidence/t655_party_check.txt` measures
it: the strip x 250-960 carries **0 px** of blue-mask ink across the whole column
from y 1500 to y 3200, while a plain dark-text test finds 1,862 and 2,075 px in
the two bands. The letters are grey, not blue. So the party reading (AAC, ADC)
and the S/N reading (3, 4) are visual only and are not corroborated by any pixel
measurement in this ticket. What the mask does corroborate is the glyph structure
and the box geometry, and the band sequence fixes that these are the third and
fourth data rows of fifteen.

## 3. How the boxes were measured

Every box is an ink extent computed from pixels, with the mask the T508 to T648
line has used unchanged: `(B-R) > 12`, `(B-G) > 8`, luminance < 185.

- a fixed window per row that holds the figure and nothing else;
- the box is the union extent of the mask inside that window.

Windows: row 3 `x 950-1299, y 1730-1839`; row 4 `x 950-1299, y 1839-1954`.

The windows were fixed from the ink, not from any box in the record. The band
probe printed the row profile for x 900-1420 and the column components of each
band, which gave the glyph extents directly: row 3 three strokes at x 976-1034,
x 1060-1123, x 1152-1218; row 4 three strokes at x 988-1051, x 1067-1138,
x 1154-1212. The IN WORDS column starts at x 1539 on row 3 and x 1517 on row 4,
and x 1219-1538 resp. x 1213-1516 carries 0 ink on those bands
(`docs/evidence/t655_words_probe.txt`). The band above row 3 ends at y 1713 and
the band below row 4 starts at y 1963, so no word-cell ink, no printed rule and
no neighbouring row can enter a window.

Three checks on each box, from `docs/evidence/t655_measure_boxes.txt`:

- **no clipping.** The pixel row and column immediately outside each box, inside
  its window, carry 0 ink on all four sides for both rows. The box is bounded by
  the ink, not by the window.
- **no window contact.** Row 3 sits 26 / 81 / 13 / 18 px inside its window on
  L / R / T / B; row 4 sits 38 / 87 / 8 / 23 px inside. No side of a box is a
  window edge, and the first and last six columns of each window hold 0 ink.
- **an independent re-measure.** `docs/evidence/t655_remeasure.py` is separate
  code: a per-pixel `getpixel()` loop, no numpy, no reuse of the measurement
  script. It returns both boxes exactly.

    row 3 AAC  bbox [976, 1743, 243, 79]  tight [976, 1743, 243, 79]  EXACT  ink 3934  frac 0.205
    row 4 ADC  bbox [988, 1847, 225, 85]  tight [988, 1847, 225, 85]  EXACT  ink 4173  frac 0.218

A fourth check is new to this ticket and it is the one the notes lean on.
`docs/evidence/t655_topology.py` floods the background from outside each glyph
box and reports the enclosed counters:

| Glyph | Extent | Counters | Largest counter |
|---|---|---:|---|
| row 3, glyph 1 | x 976-1034, y 1753-1821 | 1 | x 983-1026, y 1761-1814, 1,910 px |
| row 3, glyph 2 | x 1060-1123, y 1749-1815 | 1 | x 1068-1116, y 1757-1808, 1,966 px |
| row 3, glyph 3 | x 1152-1218, y 1743-1806 | 0 | none, an open shape |
| row 4, glyph 1 | x 988-1051, y 1857-1930 | 1 | x 995-1043, y 1865-1923, 2,296 px |
| row 4, glyph 2 | x 1067-1138, y 1849-1925 | 1 | x 1074-1131, y 1856-1917, 2,636 px |
| row 4, glyph 3 | x 1154-1212, y 1847-1931 | 1 | x 1161-1203, y 1854-1890, 1,053 px |

Read that table as three claims. The two leading glyphs of each cell are closed
loops with one counter each, which is what a 0 is and what a 6 or a 9 is not in
this cell, because neither has a stem below its counter. The third glyph of row 3
encloses nothing, which rules out 0, 6, 8 and 9 and leaves an open shape whose
base runs flat to the right. The third glyph of row 4 does enclose a counter, but
it is less than half the area of either neighbouring 0 counter and a stem runs
from its right side down past the counter to the baseline, which is a 9 and not a
0.

`docs/evidence/t655_ascii.txt` renders both cells at 4x2 px per character so the
shapes can be checked by eye against the same pixels.

`docs/evidence/t655_qc_rows_3_4.jpg` draws each window in green and each measured
box in red on the page at 3x. A visual check of that overlay found each red box
covering its figure with no printed rule, no word-cell ink and no neighbouring
mark inside, and the digits inside read 002 and 009.

One property of the boxes worth stating: both are unions of three glyphs, so both
contain inter-glyph white space by construction, 25 px and 28 px on row 3, 15 px
and 15 px on row 4. A box per glyph would be three boxes; the T578 field set asks
for one box per row, so the union is deliberate.

## 4. The write

`docs/evidence/t655_write_rows.py` asserts seven things before and after it
writes, and stops rather than overwrite:

1. the record on disk is byte-equal to the saved before-copy and hashes to
   `a3ac7098...`;
2. it carries no `annotations` key;
3. its existing rows are exactly positions 1-2, parties A and AA;
4. positions 3 and 4 are not already present, so a second run refuses;
5. every new row carries exactly the seven T578 fields and its bbox is inside the
   3072x4096 page;
6. after the write, rows 1-2 are byte-identical by brace-matching their raw JSON
   text out of the file, without re-serialising;
7. every non-rows key is byte-identical, both as a parsed value and as raw text,
   so `notes` is **not** touched. T637 appended a sentence to `notes` on its
   record; this ticket forbids that, so the pre-existing T414 narrative stays
   exactly as it was, including its claim that the fifteen row figures sum to 372.

`groundTruthVotes` is not read by that script. The only thing it takes from the
block before the write is a sha256 of its raw text, so byte-identity can be
asserted without opening a value.

**The write ran twice, and that is recorded here rather than tidied away.** The
first run wrote a record of 5,806 B, sha256 `2110f367...`, whose row 4 note said
the 9's bowl closed at y 1884. A follow-up pixel probe of that glyph showed the
bowl's closing stroke at y 1889-1895 and the counter ending at y 1890, so the
note was wrong on a measured number. I restored the before-copy, which hashes to
`a3ac7098...` and is therefore the exact pre-write state, corrected the note, and
re-ran. Rows 1-2 hashed identically on both runs (`3eb8c891653a...`,
`8a3b93a120e7...`), so the correction touched only the two new notes.

Position 3, as written. The note string is elided to `...` here for width; the
full text is in the record and in `t655_rows_3_4.json`, and every other field is
verbatim:

```json
{
 "bbox": [976, 1743, 243, 79],
 "ink": "hand",
 "note": "IN FIGURES '002', a zero-padded three-digit entry: ...",
 "party": "AAC",
 "position": 3,
 "state": "PRESENT",
 "votes": 2
}
```

Position 4, as written:

```json
{
 "bbox": [988, 1847, 225, 85],
 "ink": "hand",
 "note": "IN FIGURES '009', a zero-padded three-digit entry: ...",
 "party": "ADC",
 "position": 4,
 "state": "PRESENT",
 "votes": 9
}
```

The full notes are in `docs/evidence/t655_rows_3_4.json`, 2,825 B, sha256
`2d998788584d2781d15e03a21a7e97e0c8ad07927ad70740a400927ba44d2349`, and in the
record itself.

## 5. Verification

### 5.1 Byte diff, before vs after

The strongest available proof that the ten existing keys are byte-identical is a
line diff of the two files: 28 added lines, **0 removed or modified lines**, all
28 inside the new row objects.

    byte diff: 28 added line(s), 0 removed line(s)
      removed lines: []
      every existing line survives unchanged: True

Key-level diff, top level, from `docs/evidence/t655_checks.txt`:

    before keys: filename, form_read, groundTruthVotes, id, imageUrl, lga, notes, puCode, puName, rows, ward
    after  keys: filename, form_read, groundTruthVotes, id, imageUrl, lga, notes, puCode, puName, rows, ward
    added: []   removed: []

    filename         identical: True      notes            identical: True
    form_read        identical: True      puCode           identical: True
    groundTruthVotes identical: True      puName           identical: True
    id               identical: True      ward             identical: True
    imageUrl         identical: True      rows             identical: False
    lga              identical: True

`rows` differs, as it must. Every other key is identical as a value and as raw
text, and `notes` is unchanged, which is the difference between this ticket and
T637.

### 5.2 groundTruthVotes, after the write

Run only after the file was written, from `docs/evidence/t655_checks.txt`:

    position  3 AAC  record   2  groundTruth   2  agree
    position  4 ADC  record   9  groundTruth   9  agree
    2 of 2 rows agree
    record rows sum, positions 1-4 274
    record groundTruthVotes block sum 372 (all 15 parties, untouched)

No mismatch was found, so nothing had to be recorded as one. The raw
`groundTruthVotes` block hashes to `ea93a3dfb9cf...76900` before and after, so the
comparison did not mutate what it compared.

### 5.3 C2 and the published schema, before and after

    C2 before FAIL  no annotation pass recorded (no annotator_id, pass number, start/finish timestamps or tool_version)
    C2 after  FAIL  no annotation pass recorded (no annotator_id, pass number, start/finish timestamps or tool_version)
    schema before 17 error(s)
    schema after  17 error(s)

C2 fails on this record before and after, for the same reason and with the same
reason string, and the record is not schema-valid either side of the write. The
ticket forbids an annotation pass block, which is exactly the missing item C2
names, and `SENT3-13.json` is a manifest row, not a full label record: it has no
`annotations`, no `fields`, no `image` and no `context`. This ticket adds two
audited rows and moves neither C2 nor the schema error count.

### 5.4 The test the ticket names

    $ python3 -m unittest tests.test_c2_contract
    ..........
    ----------------------------------------------------------------------
    Ran 10 tests in 0.028s

    OK

Exit 0. Transcript `docs/evidence/t655_c2_contract_tests.txt`. The result line is
`Ran 10 tests in 0.028s` followed by `OK`. The test reads the published schema and
`naijaocr_bench.admissibility` and builds its records synthetically, so it does
not consume `SENT3-13.json`; it proves the six-item C2 contract is intact, not
that this record satisfies it.

### 5.5 Nothing else moved

Only `SENT3-13.json` was written (mtime 2026-12-09 21:01:49 local, 20:01:49Z).
Every other record predates it; the newest, `SENT3-12.json`, is 20:19 local from
T648. Unchanged and re-hashed after the write:

| File | sha256 |
|---|---|
| `labels/sentinel3/manifest.json` | `75ac609a39000a2ef0b0a195c67a60bdeeb910177eac66475bd25e33ad9ebc9d` |
| `labels/sentinel3/records/SENT3-12.json` | `e4b1f7fde38dbc71c915a282c97af419db43f87e1647005540756f033bfe56f6` |
| `labels/sentinel3/img/sheet_13.jpg` | `d9c44285c2e80f5ae55240cc36676e2e4f4ec31d6e7e54305d7ed822fdf1489c` |

No network request was made by any script in this ticket; all of them open local
files only.

## 6. Limitations and open questions

1. **The rows array is partial and nothing in the file says so.** It holds
   positions 1-4 of 15. A consumer that sums `rows` gets 274, not the 372 valid
   votes the page reports and the `notes` narrative states. There is no
   `rows_complete: false`, and the ticket forbids touching `notes`.
2. **C2 was failing before this ticket and still fails.** Adding rows cannot fix
   an absent `annotations` block, and the ticket rules one out. The record should
   not be used as an admissible label.
3. **The read was not blind.** `groundTruthVotes` was on screen before the page
   was read, as disclosed in section 2. Agreement with it is self-consistency.
   The masking, the windows and the boxes were derived from pixels and are
   unaffected; the values are the part that was not independently blinded.
4. **The party and S/N readings are visual only.** The printed letters and rules
   fall outside the blue mask, so nothing in this ticket measures them. A wrong
   party on the right row would agree with the wrong `groundTruthVotes` entry and
   look like agreement.
5. **One reader.** `double_annotated` is not a key on this record and no pass
   block exists, so this is a single read by one person.
6. **No rotation was applied.** The page is slightly tilted; the boxes are
   axis-aligned extents in image coordinates, which is what a bounding box means
   here, but they are wider and taller than a tilted glyph's own footprint.
7. **Both boxes contain white space by construction.** A checker that thresholds
   on ink fraction rather than on box-holds-ink would score these rows low; 0.205
   and 0.218 are correct for union boxes.
8. **The figures cells disagree in style across sheets.** This enumerator pads to
   three digits (`002`, `009`); sheet_12's wrote bare `0` and `1`. The
   transcription is the numeric value, which is the only reading that compares
   across sheets, but it is a judgement and the notes record it.
9. **The first write was corrected, not silently replaced.** Section 4 records
   both record hashes. Anyone auditing the filesystem will find only the second
   one, so the first is preserved here and in this document alone.
10. **`records_manifest.json` was not regenerated.** It is a generated bundle and
    every earlier row ticket in this sequence left it alone for the same reason;
    any bundle-based CLI run will not see these rows.

## 7. Artifacts

| Item | Path or hash |
|---|---|
| Updated record | `labels/sentinel3/records/SENT3-13.json`, 6,389 B, `5d8ea288a0dda193963eef56b5bc68b2c793db53f1b1b59dc55af34cfeb50323` |
| Record before | `~/.hermes/cache/scratch/t655/SENT3-13.before.json`, 3,539 B, `a3ac7098522c11e9e540473b326dd642de419b91cba2715ce96f1e047f69a0dc` |
| Rows 3-4 block | `docs/evidence/t655_rows_3_4.json`, 2,825 B, `2d998788584d2781d15e03a21a7e97e0c8ad07927ad70740a400927ba44d2349` |
| Write script and transcript | `docs/evidence/t655_write_rows.py`, `t655_write_rows.txt` |
| Box measurement and output | `docs/evidence/t655_measure_boxes.py`, `t655_measure_boxes.txt` |
| Band probe and slices | `docs/evidence/t655_band_probe.py`/`.txt`, `t655_words_probe.py`/`.txt` |
| Counter topology | `docs/evidence/t655_topology.py`, `t655_topology.txt` |
| Printed-column mask check | `docs/evidence/t655_party_check.py`, `t655_party_check.txt` |
| ASCII render of both cells | `docs/evidence/t655_ascii.py`, `t655_ascii.txt` |
| Independent re-measure | `docs/evidence/t655_remeasure.py`, `t655_remeasure.txt` |
| Crop scripts | `docs/evidence/t655_crops.py`, `t655_crops2.py`, `t655_crops.txt`, `t655_crops2.txt` |
| QC overlay | `docs/evidence/t655_qc_rows_3_4.jpg`, 218,199 B, `889257d3ab1ea5f11d4845e749646f95250398aed8715d6aa7e3de53e928511b` |
| QC overlay, full page | `docs/evidence/t655_qc_rows_3_4_full.jpg`, 585,387 B, `e2c64fc24dc109211f6632195757a781659b601ff93387734e91270cc36d8b64` |
| Record checks | `docs/evidence/t655_checks.py`, `t655_checks.txt` |
| C2 contract tests | `docs/evidence/t655_c2_contract_tests.txt` |
| Read crops | `~/.hermes/cache/scratch/t655/` (`band_r3_r4.png`, `band_r2_r5.png`, `fig_r3.png`, `fig_r4.png`, `party_r3_r4.png`, `words_r3_wide.png`, `words_r4_wide.png`, `row_r3_full.png`, `row_r4_full.png`) |

## 8. What remains

1. Positions 5-6 of this sheet have their bands at `y 1963-2047` and
   `y 2056-2158`, and the same method applies.
2. The record needs positions 5-15 before its `rows` sum can be compared with the
   372 the `notes` narrative states.
3. The pass block is still missing and is the only thing C2 is asking for.
