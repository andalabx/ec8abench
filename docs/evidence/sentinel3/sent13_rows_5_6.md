# T659: sheet_13 positions 5-6 added to SENT3-13.json

Ticket T659. Date 2026-12-09 (UTC, written 20:13Z). Author: Pierce Anda.
Repo: `/home/pierce/work/naijaocr-bench`.
Scope: read positions 5 and 6 of `labels/sentinel3/img/sheet_13.jpg` (ADP, APC)
and append them to the existing `rows` array in
`labels/sentinel3/records/SENT3-13.json` using the T578 per-row field set
(position, party, votes, state, bbox, ink, note), measuring each box by the T637
ink-extent method, with no value reused from `groundTruthVotes` before the write.
Rows 1-4 and every non-rows key must stay byte-identical.
`groundTruthVotes` is comparison-only after the write; a mismatch is recorded,
never edited away. No annotation pass block, no other sheet, no network.

## 1. Result

Two rows were read from the page and appended. The record's sha256 changed from

    5d8ea288a0dda193963eef56b5bc68b2c793db53f1b1b59dc55af34cfeb50323   (6,389 B, before)

to

    bb9a6a37d88a35a36bc457f41a1c6f040c6b9bf4ec938b60350e959256bb227a   (8,420 B, after)

| Position | Party | Votes | State | Ink | bbox [x, y, w, h] | Ink px | Ink fraction |
|---:|---|---:|---|---|---|---:|---:|
| 5 | ADP | 0 | PRESENT | hand | 1040, 1963, 74, 85 | 1,660 | 0.264 |
| 6 | APC | 92 | PRESENT | hand | 992, 2056, 231, 103 | 4,712 | 0.198 |

Both votes agree with `groundTruthVotes` when compared after the write
(section 5.2). No mismatch was found, so nothing had to be recorded as one.

The `rows` array already existed from T652/T655 with positions 1-4, so this is an
append, not a new key. The file keeps the canonical `sort_keys=True, indent=1`
serialisation and still has the same eleven top-level keys. Rows 1-4 are
byte-equal after the write: their raw row text hashes are unchanged, 1,162 B,
976 B, 1,483 B and 1,359 B, `3eb8c891653a...`, `8a3b93a120e7...`,
`db60c88aed1d...` and `986f425f96de...`.

The ticket's named test result line:

    Ran 10 tests in 0.023s
    OK

## 2. What the page says

The image was opened from disk: 3,072 x 4,096 RGB, 3,945,116 B, sha256
`d9c44285c2e80f5ae55240cc36676e2e4f4ec31d6e7e54305d7ed822fdf1489c`. Median
luminance 165, 5th percentile 68, blue-mask fraction 0.0503, the same photograph
T652 and T655 read.

The page has fifteen party rows in bands down the page. The band probe in
`docs/evidence/t659_band_probe.txt` lists the bands from y 1850 to y 2400. Its
first band is row 4, clipped at the top by the probe window (`y 1850-1931`); the
next two are `y 1963-2047` and `y 2056-2158`, and the following two are
`y 2182-2261` and `y 2295-2370`. Row order was read off the printed S/N and party
columns, not assumed:

| Position | S/N (printed) | Party (printed) | IN FIGURES | IN WORDS | Record |
|---:|---:|---|---|---|---:|
| 5 | 5 | ADP | `0`, a single glyph, not padded | "ZERO", single line | 0 |
| 6 | 6 | APC | `092`, zero-padded to three digits | "NINETY - TWO", single line | 92 |

Two points from the read:

- **Row 5 is a single zero.** The figures cell holds one closed oval, not a
  zero-padded group and not a dash. The word cell spells `ZERO`. Rule 3.1 of
  `docs/LABELLING_SCHEMA.md` makes a dash zero, but this is a written 0 and it
  carries its own measured box.
- **Row 6 is `092` in figures and `NINETY - TWO` in words.** The three figure
  glyphs are a 0, a 9 and a 2; the word cell carries one dash between NINETY and
  TWO. The third figure glyph encloses no counter and has a flat base, which is
  a 2; the middle glyph has a closed counter at the top and a stem down to the
  baseline, which is a 9.

**Disclosure.** The digits and words were read through this host's vision tool on
local crops (section 7), not by unaided eye. No OCR package ran, no bench model
was invoked, and no network request was made. The `groundTruthVotes` block was on
screen when I first opened the record to confirm the existing row set, and it
contains ADP 0 and APC 92, so this read was **not blind to the answer**. No value
was copied from it: the measure script hard-codes 0 and 92 only after the two
crops were read and the mask showed the counter topology in section 3, and the
write script does not read a `groundTruthVotes` value before the write (section
4). Agreement with `groundTruthVotes` is therefore self-consistency, not
independent corroboration.

What is independent is the two-cell check. The figures cell and the words cell
are separate transcriptions by the same enumerator. Row 5 writes `0` and spells
`ZERO`; row 6 writes `092` and spells `NINETY - TWO`. A misread of the figures
would have to be repeated in a different notation in the same row to go
unnoticed.

**A weakness worth naming.** The printed party letters and printed rules fall
outside the blue mask on this page. `docs/evidence/t659_party_check.txt` measures
it: on the two bands the strip x 250-960 carries **0 px** of blue-mask ink, while
a plain dark-text test finds 2,284 and 2,652 px. The letters are grey, not blue.
So the party reading (ADP, APC) and the S/N reading (5, 6) are visual only and
are not corroborated by any pixel measurement in this ticket. What the mask does
corroborate is the glyph structure and the box geometry, and the band sequence
fixes that these are the fifth and sixth data rows of fifteen.

## 3. How the boxes were measured

Every box is an ink extent computed from pixels, with the mask the T508 to T655
line has used unchanged: `(B-R) > 12`, `(B-G) > 8`, luminance < 185.

- a fixed window per row that holds the figure and nothing else;
- the box is the union extent of the mask inside that window.

Windows: row 5 `x 950-1299, y 1940-2051`; row 6 `x 950-1299, y 2052-2174`.

The windows were fixed from the ink, not from any box in the record. The band
probe printed the row profile for x 900-1420 and the column components of each
band, which gave the glyph extents directly: row 5 one component at x 1040-1113
(y 1963-2047); row 6 three components at x 992-1072 (y 2074-2158), x 1084-1141
(y 2056-2151) and x 1148-1222 (y 2064-2131). The IN WORDS cell starts at x 1512
on row 5 and x 1357 on row 6, and x 1223-1356 carries 0 ink on row 6
(`docs/evidence/t659_words_probe.txt`). The band above row 5 ends at y 1931 and
the band below row 6 starts at y 2182, so no word-cell ink, no printed rule and
no neighbouring row can enter a window.

Three checks on each box, from `docs/evidence/t659_measure_boxes.txt`:

- **no clipping.** The pixel row and column immediately outside each box, inside
  its window, carry 0 ink on all four sides for both rows. The box is bounded by
  the ink, not by the window.
- **no window contact.** Row 5 sits 90 / 186 / 23 / 4 px inside its window on
  L / R / T / B; row 6 sits 42 / 77 / 4 / 16 px inside. No side of a box is a
  window edge, and the first and last six columns of each window hold 0 ink. The
  two 4 px margins are the tightest on either box; the adjacent pixel row/column
  is empty, so neither box is clipped.
- **an independent re-measure.** `docs/evidence/t659_remeasure.py` is separate
  code: a per-pixel `getpixel()` loop, no numpy, no reuse of the measurement
  script. It returns both boxes exactly.

    position 5  written [1040, 1963, 74, 85]       tight [1040, 1963, 74, 85]       ink  1660  EXACT
    position 6  written [992, 2056, 231, 103]      tight [992, 2056, 231, 103]      ink  4712  EXACT

A fourth check, carried over from T655, is the one the notes lean on.
`docs/evidence/t659_measure_boxes.py` floods the background from outside each
glyph box and reports the enclosed counters:

| Glyph | Extent | Counters | Counter extent and area |
|---|---|---:|---|
| row 5, glyph 1 | x 1040-1113, y 1963-2047 | 1 | x 1048-1106, y 1971-2039, 3,052 px |
| row 6, glyph 1 | x 992-1072, y 2074-2158 | 1 | x 999-1065, y 2081-2152, 3,647 px |
| row 6, glyph 2 | x 1084-1141, y 2056-2151 | 1 | x 1091-1129, y 2068-2098, 742 px |
| row 6, glyph 3 | x 1148-1222, y 2064-2131 | 0 | none, an open shape |

Read that table as three claims. Row 5's single glyph is a closed loop with one
counter and no stem, which is a 0 and not a 6 or a 9. Row 6's first glyph is the
same closed loop. Row 6's second glyph does enclose a counter, but it is about a
fifth of the area of the 0 counter and sits at the top of the glyph, with a stem
running from its right side down to y 2151 where the 0 has no stem, which is a 9
and not a 0. Row 6's third glyph encloses nothing, which rules out 0, 6, 8 and 9
and leaves an open shape whose base runs flat to the right, a 2. Row 5 has no
second glyph and no dash: the only component in its window is the single 0.

`docs/evidence/t659_ascii.txt` renders both cells at 4x2 px per character so the
shapes can be checked by eye against the same pixels.

`docs/evidence/t659_qc_rows_5_6.jpg` draws each window in green and each measured
box in red on the page at 3x. A visual check of that overlay found each red box
covering its figure with no printed rule, no word-cell ink and no neighbouring
mark inside, and the digits inside read 0 and 092.

One property of the boxes worth stating: row 5's box is one glyph; row 6's is the
union of three glyphs, so it contains inter-glyph white space by construction,
11 px and 6 px. A box per glyph would be three boxes; the T578 field set asks for
one box per row, so the union is deliberate.

## 4. The write

`docs/evidence/t659_write_rows.py` asserts eight things before and after it
writes, and stops rather than overwrite:

1. the record on disk is byte-equal to the saved before-copy and hashes to
   `5d8ea288...`;
2. it carries no `annotations` key;
3. its existing rows are exactly positions 1-4, parties A, AA, AAC, ADC;
4. positions 5 and 6 are not already present, so a second run refuses;
5. every new row carries exactly the seven T578 fields and its bbox is inside
   the 3072x4096 page;
6. after the write, rows 1-4 are byte-identical by brace-matching their raw JSON
   text out of the file, without re-serialising;
7. every non-rows key is byte-identical, both as a parsed value and as raw text,
   so `notes` is **not** touched and the pre-existing T414 narrative stays
   exactly as it was, including its claim that the fifteen row figures sum to
   372;
8. `groundTruthVotes` is not read for a value before the write. The only thing
   taken from the block is a sha256 of its raw text, so byte-identity can be
   asserted without opening a value; comparison runs after the write.

Position 5, as written. The note string is elided to `...` here for width; the
full text is in the record and in `t659_rows_5_6.json`, and every other field is
verbatim:

```json
{
 "bbox": [1040, 1963, 74, 85],
 "ink": "hand",
 "note": "IN FIGURES '0', a single zero, not a zero-padded group: ...",
 "party": "ADP",
 "position": 5,
 "state": "PRESENT",
 "votes": 0
}
```

Position 6, as written:

```json
{
 "bbox": [992, 2056, 231, 103],
 "ink": "hand",
 "note": "IN FIGURES '092', a zero-padded three-digit entry: ...",
 "party": "APC",
 "position": 6,
 "state": "PRESENT",
 "votes": 92
}
```

The full notes are in `docs/evidence/t659_rows_5_6.json`, 2,006 B, sha256
`e8514a23f0840fd9b1df1f4bc66fbe8ff3c7326392a081bc4cac13cddf4e04ba`, and in the
record itself.

## 5. Verification

### 5.1 Byte diff and key diff, before vs after

The strongest available proof that the ten existing keys are byte-identical is a
line diff of the two files: 28 added lines, **0 removed or modified lines**, all
28 inside the two new row objects.

    byte diff: 28 added line(s), 0 removed line(s)
      removed lines: []
      every existing line survives unchanged, in order: True

Key-level diff, top level, from `docs/evidence/t659_checks.txt`:

    before keys: ['filename', 'form_read', 'groundTruthVotes', 'id', 'imageUrl', 'lga', 'notes', 'puCode', 'puName', 'rows', 'ward']
    after  keys: ['filename', 'form_read', 'groundTruthVotes', 'id', 'imageUrl', 'lga', 'notes', 'puCode', 'puName', 'rows', 'ward']
    added: []   removed: []

    filename         identical: True      notes            identical: True
    form_read        identical: True      puCode           identical: True
    groundTruthVotes identical: True      puName           identical: True
    id               identical: True      ward             identical: True
    imageUrl         identical: True      rows             identical: False
    lga              identical: True

`rows` differs, as it must. Every other key is identical as a value and as raw
text, and `notes` is unchanged.

### 5.2 groundTruthVotes, after the write

Run only after the file was written, from `docs/evidence/t659_checks.txt`:

    position  5 ADP  record   0  groundTruth   0  agree
    position  6 APC  record  92  groundTruth  92  agree
    2 of 2 rows agree
    record rows sum, positions 1-6 366
    record groundTruthVotes block sum 372 (all 15 parties, untouched)

No mismatch was found, so nothing had to be recorded as one. The raw
`groundTruthVotes` block hashes to `ea93a3dfb9cf...76900` before and after, so the
comparison did not mutate what it compared.

### 5.3 C2 and the published schema, before and after

    C2 before FAIL  no annotation pass recorded (no annotator_id, pass number, start/finish timestamps or tool_version)
    C2 after  FAIL  no annotation pass recorded (no annotator_id, pass number, start/finish timestamps or tool_version)
    schema before 31 error(s)
    schema after  31 error(s)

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
    Ran 10 tests in 0.023s

    OK

Exit 0. Transcript `docs/evidence/t659_c2_contract_tests.txt`. The test reads the
published schema and `naijaocr_bench.admissibility` and builds its records
synthetically, so it does not consume `SENT3-13.json`; it proves the six-item C2
contract is intact, not that this record satisfies it.

### 5.5 Nothing else moved

Only `SENT3-13.json` was written (mtime 2026-12-09 21:12:56 local, 20:12:56Z).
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
   positions 1-6 of 15. A consumer that sums `rows` gets 366, not the 372 valid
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
7. **Row 6's box is taller than its neighbouring glyphs.** Its height, 103 px, is
   set by the tall, heavily inked top of the 9 at y 2056; the 0 starts at y 2074
   and the 2 at y 2064. The box is the union extent, not a per-glyph height.
8. **The figures cells disagree in style across rows.** This enumerator pads row
   6 to three digits (`092`) but wrote row 5 as a bare `0`. The transcription is
   the numeric value, which is the only reading that compares across sheets, but
   it is a judgement and the notes record it.
9. **`records_manifest.json` was not regenerated.** It is a generated bundle and
   every earlier row ticket in this sequence left it alone for the same reason;
   any bundle-based CLI run will not see these rows.

## 7. Artifacts

| Item | Path or hash |
|---|---|
| Updated record | `labels/sentinel3/records/SENT3-13.json`, 8,420 B, `bb9a6a37d88a35a36bc457f41a1c6f040c6b9bf4ec938b60350e959256bb227a` |
| Record before | `~/.hermes/cache/scratch/t659/SENT3-13.before.json`, 6,389 B, `5d8ea288a0dda193963eef56b5bc68b2c793db53f1b1b59dc55af34cfeb50323` |
| Rows 5-6 block | `docs/evidence/t659_rows_5_6.json`, 2,006 B, `e8514a23f0840fd9b1df1f4bc66fbe8ff3c7326392a081bc4cac13cddf4e04ba` |
| Write script and transcript | `docs/evidence/t659_write_rows.py`, `t659_write_rows.txt` |
| Box measurement and output | `docs/evidence/t659_measure_boxes.py`, `t659_measure_boxes.txt` |
| Band probe and output | `docs/evidence/t659_band_probe.py`, `t659_band_probe.txt` |
| Words-cell probe and output | `docs/evidence/t659_words_probe.py`, `t659_words_probe.txt` |
| Printed-column mask check | `docs/evidence/t659_party_check.py`, `t659_party_check.txt` |
| ASCII render of both cells | `docs/evidence/t659_ascii.py`, `t659_ascii.txt` |
| Independent re-measure | `docs/evidence/t659_remeasure.py`, `t659_remeasure.txt` |
| Record checks | `docs/evidence/t659_checks.py`, `t659_checks.txt` |
| C2 contract tests | `docs/evidence/t659_c2_contract_tests.txt` |
| QC overlay, rows 5-6 | `docs/evidence/t659_qc_rows_5_6.jpg`, 287,408 B, `8f6069ba735375e2...` |
| QC overlay, full page | `docs/evidence/t659_qc_rows_5_6_full.jpg`, 584,647 B, `5fc6f722b0b5b80e...` |
| Read crops | `~/.hermes/cache/scratch/t659/` (`band_r5_r6.png`, `fig_r5.png`, `fig_r6.png`, `words_r5.png`, `words_r6.png`, `words_r6_wide.png`, `party_sn_r5_r6.png`, `row_r5_full.png`, `row_r6_full.png`, `g9top.png`) |

## 8. What remains

1. The next bands on this sheet are `y 2182-2261` and `y 2295-2370`, and the
   same method applies.
2. The record needs positions 7-15 before its `rows` sum can be compared with the
   372 the `notes` narrative states.
3. The pass block is still missing and is the only thing C2 is asking for.
