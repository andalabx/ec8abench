# T663: sheet_13 positions 7-8 added to SENT3-13.json

Ticket T663. Date 2026-12-09 (UTC, written 20:35Z). Author: Pierce Anda.
Repo: `/home/pierce/work/naijaocr-bench`.
Scope: read positions 7 and 8 of `labels/sentinel3/img/sheet_13.jpg` (APGA, APM)
and append them to the existing `rows` array in
`labels/sentinel3/records/SENT3-13.json` using the T578 per-row field set
(position, party, votes, state, bbox, ink, note), measuring each box by the T637
ink-extent method, with no value reused from `groundTruthVotes` before the write.
Rows 1-6 and every existing key stay byte-identical.
`groundTruthVotes` is comparison-only after the write; a mismatch is recorded,
never edited away. No annotation pass block, no other sheet, no network.

## 1. Result

Two rows were read from the page and appended. The record's sha256 changed from

    bb9a6a37d88a35a36bc457f41a1c6f040c6b9bf4ec938b60350e959256bb227a   (8,420 B, before)

to

    2cec773e4e1ebc20009d0ba4601b370878b13af3e95cfac10b28cbeab994badf   (10,977 B, after)

| Position | Party | Votes | State | Ink | bbox [x, y, w, h] | Ink px | Ink fraction |
|---:|---|---:|---|---|---|---:|---:|
| 7 | APGA | 1 | PRESENT | hand | 1006, 2182, 180, 80 | 4,021 | 0.279 |
| 8 | APM | 0 | PRESENT | hand | 1053, 2295, 77, 76 | 1,712 | 0.293 |

Both votes agree with `groundTruthVotes` when compared after the write
(section 5.2). No mismatch was found, so nothing had to be recorded as one.

The `rows` array already held positions 1-6 from T652, T655 and T659, so this is
an append. The file keeps the canonical `sort_keys=True, indent=1` serialisation
and the same eleven top-level keys. The before/after key diff is empty apart from
`rows` (section 5.1), and rows 1-6 are byte-identical: their raw row text hashes
are unchanged at 1,162 B, 976 B, 1,483 B, 1,359 B, 710 B and 1,313 B,
`3eb8c891653a...`, `8a3b93a120e7...`, `db60c88aed1d...`, `986f425f96de...`,
`a9910dcd6f24...` and `53479fb37513...`.

The ticket's named test result line:

    Ran 10 tests in 0.025s
    OK

## 2. What the page says

The image was opened from disk: 3,072 x 4,096 RGB, 3,945,116 B, sha256
`d9c44285c2e80f5ae55240cc36676e2e4f4ec31d6e7e54305d7ed822fdf1489c`. Median
luminance 165, 5th percentile 68, blue-mask fraction 0.0503, the same photograph
T652, T655 and T659 read.

The band probe in `docs/evidence/t663_band_probe.txt` was run over y 2130-2440
rather than trusting T659's note about the next two bands. It finds the tail of
row 6 at `y 2130-2158`, then `y 2182-2261` and `y 2295-2370` as the next two
bands, then `y 2405-2440` opening the band below. The two rows in scope are the
seventh and eighth data rows of fifteen, read off the printed S/N and party
columns, not assumed:

| Position | S/N (printed) | Party (printed) | IN FIGURES | IN WORDS | Record |
|---:|---:|---|---|---|---:|
| 7 | 7 | APGA | `001`, zero-padded to three digits | "ONE", single line | 1 |
| 8 | 8 | APM | `0`, a single glyph, not padded | "ZERO", single line | 0 |

Two points from the read:

- **Row 7 is `001` in figures and `ONE` in words.** The three figure glyphs are
  two closed loops and then an open glyph. The third glyph is a stem with a
  downward-left top flag and a separate base bar, which is a 1. A 7 would carry a
  horizontal top bar in place of the stem and no base bar.
- **Row 8 is a single `0`.** The figures cell holds one closed oval, not a
  zero-padded group and not a dash. The word cell spells `ZERO`. Rule 3.1 of
  `docs/LABELLING_SCHEMA.md` makes a dash zero, but this is a written 0 and it
  carries its own measured box.

**Disclosure.** The digits and words were read through this host's vision tool on
local crops (section 7), not by unaided eye. No OCR package ran, no bench model
was invoked, and no network request was made. The `groundTruthVotes` block was on
screen when I opened the record to confirm the existing row set, and it contains
APGA 1 and APM 0, so this read was **not blind to the answer**. No value was
copied from it: the reading was written to `reads_t663.json` at 20:27:31Z, before
the measurement script ran and before any comparison, and the write script opens
`groundTruthVotes` only through a sha256 of its raw text span (section 4).
Agreement with `groundTruthVotes` is therefore self-consistency, not independent
corroboration.

What is independent is the two-cell check. The figures cell and the words cell
are separate transcriptions by the same enumerator. Row 7 writes `001` and spells
`ONE`; row 8 writes `0` and spells `ZERO`. A misread of the figures would have to
be repeated in a different notation in the same row to go unnoticed.

**A weakness worth naming.** The printed party letters and printed rules fall
outside the blue mask on this page, as measured in `t659_party_check.txt`: the
strip x 250-960 carries 0 px of blue-mask ink while plain dark-text detection
finds thousands. So the party readings (APGA, APM) and the S/N readings (7, 8)
are visual only and are not corroborated by any pixel measurement in this
ticket. What the mask does corroborate is the glyph structure and the box
geometry, and the band sequence fixes that these are the seventh and eighth data
rows of fifteen.

## 3. How the boxes were measured

Every box is an ink extent computed from pixels, with the mask the T508 to T659
line has used unchanged: `(B-R) > 12`, `(B-G) > 8`, luminance < 185.

- a fixed window per row that holds the figures and nothing else;
- the box is the union extent of the mask inside that window.

Windows: row 7 `x 990-1199, y 2170-2274`; row 8 `x 1040-1149, y 2285-2384`.

The windows were fixed from the ink, not from an assumed row pitch and not from
any box in the record. The band probe printed the column components of each
band: row 7 has three figure components at `x 1006-1069` (y 2182-2261),
`x 1080-1133` (y 2184-2253) and `x 1139-1185` (y 2183-2248); row 8 has one, at
`x 1053-1129` (y 2295-2370). The words cell starts at `x 1528` on row 7 and
`x 1506` on row 8, and nothing sits between the last figure glyph and those
cells. The band above row 7 ends at y 2158 and the band below row 8 starts at
y 2405, so no word-cell ink, no printed rule and no neighbouring row can enter a
window.

Three checks on each box, from `docs/evidence/t663_measure_boxes.txt`:

- **no clipping.** The pixel row and column immediately outside each box, inside
  its window, carry 0 ink on all four sides for both rows. The box is bounded by
  the ink, not by the window.
- **no window contact.** Row 7 sits 16 / 14 / 12 / 13 px inside its window on
  L / R / T / B; row 8 sits 13 / 20 / 10 / 14 px inside. The first and last six
  columns of each window hold 0 ink.
- **an independent re-measure.** `docs/evidence/t663_remeasure.py` is separate
  code: a per-pixel `getpixel()` loop, no numpy, no reuse of the measurement
  script. It returns both boxes exactly.

    position 7  written [1006, 2182, 180, 80]  tight [1006, 2182, 180, 80]  ink 4021  EXACT
    position 8  written [1053, 2295, 77, 76]   tight [1053, 2295, 77, 76]   ink 1712  EXACT

A fourth check is the counter topology. `docs/evidence/t663_measure_boxes.py`
floods the background from outside each glyph box and reports the enclosed
counters:

| Glyph | Extent | Counters | Counter extent and area |
|---|---|---:|---|
| row 7, glyph 1 | x 1006-1069, y 2182-2261 | 1 | x 1018-1062, y 2188-2254, 2,169 px |
| row 7, glyph 2 | x 1080-1133, y 2184-2253 | 1 | x 1087-1126, y 2192-2244, 1,435 px |
| row 7, glyph 3 | x 1139-1185, y 2183-2248 | 0 | none, an open shape |
| row 8, glyph 1 | x 1053-1129, y 2295-2370 | 1 | x 1061-1121, y 2303-2362, 2,822 px |

Read that table as three claims. Row 7's first two glyphs are closed loops with
one counter each and no stem leaving the loop, which is a 0 and not a 6 or a 9.
Row 7's third glyph encloses nothing, which rules out 0, 6, 8 and 9; the stroke
profile in `docs/evidence/t663_ascii.txt` shows a stem in the x 1159-1172
columns from y 2183 to y 2241, a flag that leaves the stem near y 2200 and
descends left to x 1147 by y 2207-2208, thinning to a tip at x 1149-1151, and a
flat base bar x 1139-1185 at y 2242-2244 with an up-tick at its right end. That
is a 1, not a 7. Row 8's single glyph is the same closed loop as row 7's zeros,
one counter, no stem anywhere.

`docs/evidence/t663_ascii.txt` renders both cells at 4x2 px per character so the
shapes can be checked by eye against the same pixels.

`docs/evidence/t663_qc_rows_7_8.jpg` draws each window in green and each measured
box in red on the page at 3x. A visual check of that overlay found each red box
covering its figures only, with no printed rule, no word-cell ink and no
neighbouring row inside, and the digits inside read 001 and 0.

One property of the boxes worth stating: row 8's box is one glyph; row 7's is the
union of three, so it contains the inter-glyph gaps `x 1070-1079` and
`x 1134-1138` as white space by construction. The T578 field set asks for one box
per row, so the union is deliberate.

## 4. The write

`docs/evidence/t663_write_rows.py` asserts eight things before and after it
writes, and stops rather than overwrite:

1. the record on disk is byte-equal to the saved before-copy and hashes to
   `bb9a6a37...`;
2. it carries no `annotations` key;
3. its existing rows are exactly positions 1-6, parties A, AA, AAC, ADC, ADP,
   APC, in that order;
4. positions 7 and 8 are not already present, so a second run refuses;
5. every new row carries exactly the seven T578 fields and its bbox is inside
   the 3072x4096 page;
6. `groundTruthVotes` is not read for a value before the write. The only thing
   taken from the block is a sha256 of its raw text span,
   `ea93a3dfb9cf...76900`, so byte-identity can be asserted without opening a
   value; comparison runs after the write;
7. after the write, rows 1-6 are byte-identical by brace-matching their raw JSON
   text out of the file, without re-serialising;
8. after the write, every byte outside the `rows` array is identical, 1,390 B
   before and after, so `notes` and all ten other keys are untouched.

Position 7, as written. The note string is elided to `...` here for width; the
full text is in the record and in `t663_rows_7_8.json`, and every other field is
verbatim:

```json
{
 "bbox": [1006, 2182, 180, 80],
 "ink": "hand",
 "note": "IN FIGURES '001', a zero-padded three-digit entry: ...",
 "party": "APGA",
 "position": 7,
 "state": "PRESENT",
 "votes": 1
}
```

Position 8, as written:

```json
{
 "bbox": [1053, 2295, 77, 76],
 "ink": "hand",
 "note": "IN FIGURES '0', a single zero, not a zero-padded group: ...",
 "party": "APM",
 "position": 8,
 "state": "PRESENT",
 "votes": 0
}
```

The full notes are in `docs/evidence/t663_rows_7_8.json`, 2,532 B, sha256
`cd73c384721295a02dfb472dd6b75c47b9e81e64839c31afb4f0853e81583e39`, and in the
record itself.

## 5. Verification

### 5.1 Before/after key diff

The ticket asks for a key diff, so the check runs at two levels. Line level: 28
added lines, **0 removed or modified lines**, every existing line surviving
unchanged and in order.

    byte diff: 28 added line(s), 0 removed line(s)
      removed lines: []
      every existing line survives unchanged, in order: True

Key level, from `docs/evidence/t663_checks.txt`:

    before keys: ['filename', 'form_read', 'groundTruthVotes', 'id', 'imageUrl', 'lga', 'notes', 'puCode', 'puName', 'rows', 'ward']
    after  keys: ['filename', 'form_read', 'groundTruthVotes', 'id', 'imageUrl', 'lga', 'notes', 'puCode', 'puName', 'rows', 'ward']
    added: []   removed: []

| Key | Value identical | Raw text identical | Raw bytes |
|---|---|---|---|
| filename | True | True | 14 -> 14 |
| form_read | True | True | 124 -> 124 |
| groundTruthVotes | True | True | 184 -> 184 |
| id | True | True | 2 -> 2 |
| imageUrl | True | True | 124 -> 124 |
| lga | True | True | 10 -> 10 |
| notes | True | True | 728 -> 728 |
| puCode | True | True | 14 -> 14 |
| puName | True | True | 32 -> 32 |
| rows | False | False | 7,030 -> 9,587 |
| ward | True | True | 7 -> 7 |

`rows` differs, as it must. Every other key is identical as a value and as raw
text, `notes` included, so the T414 narrative and its claim that the fifteen row
figures sum to 372 are exactly as they were. No key was added or removed.

### 5.2 groundTruthVotes, after the write

Run only after the file was written, from `docs/evidence/t663_checks.txt`:

    position  7 APGA record   1  groundTruth   1  agree
    position  8 APM  record   0  groundTruth   0  agree
    8 of 8 rows agree
    record rows sum, positions 1-8 367
    record groundTruthVotes block sum 372 (all 15 parties, untouched)

No mismatch was found, so nothing had to be recorded as one. The raw
`groundTruthVotes` block hashes to `ea93a3dfb9cf...76900` before and after, so
the comparison did not mutate what it compared.

### 5.3 C2 and the published schema, before and after

    C2 before FAIL  no annotation pass recorded (no annotator_id, pass number, start/finish timestamps or tool_version); ...
    C2 after  FAIL  no annotation pass recorded (no annotator_id, pass number, start/finish timestamps or tool_version); ...
    schema before 17 error(s)
    schema after  17 error(s)

C2 fails on this record before and after, for the same reason and with the same
reason string, and the record is not schema-valid either side of the write. The
ticket forbids an annotation pass block, which is exactly the missing item C2
names. This ticket adds two audited rows and moves neither C2 nor the schema
error count.

### 5.4 The test the ticket names

    $ python3 -m unittest tests.test_c2_contract
    ..........
    ----------------------------------------------------------------------
    Ran 10 tests in 0.025s

    OK

Exit 0. Transcript `docs/evidence/t663_c2_contract_tests.txt`. The test reads the
published schema and `naijaocr_bench.admissibility` and builds its records
synthetically, so it does not consume `SENT3-13.json`; it proves the six-item C2
contract is intact, not that this record satisfies it.

### 5.5 Nothing else moved

Only `SENT3-13.json` was written (mtime 2026-12-09 21:34:24 local, 20:34:24Z).
Every other record predates it; the newest, `SENT3-12.json`, is 20:19 local from
T648. Unchanged and re-hashed after the write:

| File | sha256 |
|---|---|
| `labels/sentinel3/manifest.json` | `75ac609a39000a2ef0b0a195c67a60bdeeb910177eac66475bd25e33ad9ebc9d` |
| `labels/sentinel3/img/sheet_13.jpg` | `d9c44285c2e80f5ae55240cc36676e2e4f4ec31d6e7e54305d7ed822fdf1489c` |

No network request was made by any script in this ticket; all of them open local
files only.

## 6. Limitations and open questions

1. **The rows array is partial and nothing in the file says so.** It holds
   positions 1-8 of 15. A consumer that sums `rows` gets 367, not the 372 valid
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
7. **Row 7's box is much wider than its neighbours** (180 px against 77 for row
   8) because it holds three glyphs. Its width is the union extent, not a
   per-glyph width.
8. **The figures cells disagree in style across rows.** This enumerator pads row
   7 to three digits (`001`) but wrote row 8 as a bare `0`, the same pattern as
   rows 5 and 6. The transcription is the numeric value, which is the only
   reading that compares across sheets, but it is a judgement and the notes
   record it.
9. **`records_manifest.json` was not regenerated.** It is a generated bundle and
   every earlier row ticket in this sequence left it alone for the same reason;
   any bundle-based CLI run will not see these rows.

## 7. Artifacts

| Item | Path or hash |
|---|---|
| Updated record | `labels/sentinel3/records/SENT3-13.json`, 10,977 B, `2cec773e4e1ebc20009d0ba4601b370878b13af3e95cfac10b28cbeab994badf` |
| Record before | `~/.hermes/cache/scratch/t663/SENT3-13.before.json`, 8,420 B, `bb9a6a37d88a35a36bc457f41a1c6f040c6b9bf4ec938b60350e959256bb227a` |
| Rows 7-8 block | `docs/evidence/t663_rows_7_8.json`, 2,532 B, `cd73c384721295a02dfb472dd6b75c47b9e81e64839c31afb4f0853e81583e39` |
| Blind read record | `~/.hermes/cache/scratch/t663/reads_t663.json`, 979 B, `6b4ed3857f0fee5825378b38f1e9609270a387fe76a0c7d54d7db11a186a174c` |
| Write script and transcript | `docs/evidence/t663_write_rows.py`, `t663_write_rows.txt` |
| Box measurement and output | `docs/evidence/t663_measure_boxes.py`, `t663_measure_boxes.txt` |
| Band and column probe | `docs/evidence/t663_band_probe.py`, `t663_band_probe.txt` |
| ASCII render and stroke profile | `docs/evidence/t663_ascii.py`, `t663_ascii.txt` |
| Independent re-measure | `docs/evidence/t663_remeasure.py`, `t663_remeasure.txt` |
| Record checks | `docs/evidence/t663_checks.py`, `t663_checks.txt` |
| C2 contract tests | `docs/evidence/t663_c2_contract_tests.txt` |
| QC overlay, rows 7-8 | `docs/evidence/t663_qc_rows_7_8.jpg`, 333,448 B, `63d5facd248ff69a...` |
| QC overlay, full page | `docs/evidence/t663_qc_rows_7_8_full.jpg`, 584,275 B, `12b63fb0e5a621af...` |
| Read crops | `~/.hermes/cache/scratch/t663/` (`fig_r7.png`, `words_r7.png`, `fig_r8.png`, `words_r8.png`, `party_sn.png`, `band_r7_r8.png`, `row_r7.png`, `row_r8.png`) |

## 8. What remains

1. The next band on this sheet starts at `y 2405`, and the same method applies to
   positions 9-15.
2. The record needs positions 9-15 before its `rows` sum can be compared with the
   372 the `notes` narrative states.
3. The pass block is still missing and is the only structural thing C2 asks for
   beyond the row boxes.
