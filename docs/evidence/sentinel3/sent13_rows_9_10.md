# T666: sheet_13 positions 9-10 added to SENT3-13.json

Ticket T666. Date 2026-12-09 (UTC, written 20:52Z). Author: Pierce Anda.
Repo: `/home/pierce/work/naijaocr-bench`.
Scope: read positions 9 and 10 of `labels/sentinel3/img/sheet_13.jpg` (APP, BP)
and append them to the existing `rows` array in
`labels/sentinel3/records/SENT3-13.json` using the T578 per-row field set
(position, party, votes, state, bbox, ink, note), measuring each box by the T637
ink-extent method, with no value reused from `groundTruthVotes` before the write.
Rows 1-8 and every existing key stay byte-identical.
`groundTruthVotes` is comparison-only after the write; a mismatch is recorded,
never edited away. No annotation pass block, no other sheet, no network.

## 1. Result

Two rows were read from the page and appended. The record's sha256 changed from

    2cec773e4e1ebc20009d0ba4601b370878b13af3e95cfac10b28cbeab994badf   (10,977 B, before)

to

    8952a4e08e148681fb19105a2aa41a6bbf1085974e7deec3d3cba024ac3fda25   (13,504 B, after)

| Position | Party | Votes | State | Ink | bbox [x, y, w, h] | Ink px | Ink fraction |
|---:|---|---:|---|---|---|---:|---:|
| 9 | APP | 1 | PRESENT | hand | 1007, 2405, 195, 84 | 3,976 | 0.243 |
| 10 | BP | 0 | PRESENT | hand | 1052, 2521, 77, 81 | 1,775 | 0.285 |

Both votes agree with `groundTruthVotes` when compared after the write
(section 5.2). No mismatch was found, so nothing had to be recorded as one.

The `rows` array already held positions 1-8 from T652, T655, T659 and T663, so
this is an append. The file keeps the canonical `sort_keys=True, indent=1`
serialisation and the same eleven top-level keys. The before/after key diff is
empty apart from `rows` (section 5.1), and rows 1-8 are byte-identical: their raw
row text hashes are unchanged at 1,162 B, 976 B, 1,483 B, 1,359 B, 710 B,
1,313 B, 1,600 B and 949 B, `3eb8c891653a...`, `8a3b93a120e7...`,
`db60c88aed1d...`, `986f425f96de...`, `a9910dcd6f24...`, `53479fb37513...`,
`a401218647ae...` and `39d2a74d6fdc...`.

The ticket's named test result line:

    Ran 10 tests in 0.030s
    OK

## 2. What the page says

The image was opened from disk: 3,072 x 4,096 RGB, 3,945,116 B, sha256
`d9c44285c2e80f5ae55240cc36676e2e4f4ec31d6e7e54305d7ed822fdf1489c`. Median
luminance 165, 5th percentile 68, blue-mask fraction 0.0503, the same photograph
T652, T655, T659 and T663 read.

The band probe in `docs/evidence/t666_band_probe.txt` was run over y 2280-2800
rather than trusting T663's note that the next band after row 8 starts at
y 2405. It finds `y 2295-2370` (row 8, already in the record), then
`y 2405-2488` and `y 2521-2601` as the next two bands, then `y 2625-2717`
opening the band below. The two rows in scope are therefore the ninth and tenth
data rows of fifteen, read off the printed S/N and party columns, not assumed:

| Position | S/N (printed) | Party (printed) | IN FIGURES | IN WORDS | Record |
|---:|---:|---|---|---|---:|
| 9 | 9 | APP | `001`, zero-padded to three digits | "ONE", single line | 1 |
| 10 | 10 | BP | `0`, a single glyph, not padded | "ZERO", single line | 0 |

Two points from the read:

- **Row 9 is `001` in figures and `ONE` in words.** The three figure glyphs are
  two closed loops and then an open glyph. The third glyph is a plain stem with a
  mid-height downward-left flag and a separate base bar, which is a 1. A 7 would
  carry a horizontal top bar across the glyph's width in place of the plain stem
  top and no base bar; the top of this glyph is 3 px wide at x 1188-1190, not a
  bar.
- **Row 10 is a single `0`.** The figures cell holds one closed oval, not a
  zero-padded group and not a dash. The word cell spells `ZERO`. Rule 3.1 of
  `docs/LABELLING_SCHEMA.md` makes a dash zero, but this is a written 0 and it
  carries its own measured box.

**Disclosure.** The digits and words were read through this host's vision tool on
local crops (section 7), not by unaided eye. No OCR package ran, no bench model
was invoked, and no network request was made. The `groundTruthVotes` block was on
screen when I opened the record to confirm the existing row set - opening the
record is the first thing the skill requires - so this read was **not blind to
the answer**. No value was copied from it: the reading was written to
`reads_t666.json` at 20:50:20Z before the measurement script ran and before any
comparison, and the write script opens `groundTruthVotes` only through a sha256
of its raw text span (section 4). Agreement with `groundTruthVotes` is therefore
self-consistency, not independent corroboration.

What is independent is the two-cell check. The figures cell and the words cell
are separate transcriptions by the same enumerator. Row 9 writes `001` and spells
`ONE`; row 10 writes `0` and spells `ZERO`. A misread of the figures would have
to be repeated in a different notation in the same row to go unnoticed.

**A weakness worth naming.** The printed party letters and printed rules fall
outside the blue mask on this page, as measured for rows 5-6 in
`t659_party_check.txt`. So the party readings (APP, BP) and the S/N readings
(9, 10) are visual only and are not corroborated by any pixel measurement in this
ticket. The party readings were taken at 12x and 14x on their own crops
(`party_r9.png`, `party_r10.png`) after a first pass at 10x cut the third letter
of APP and the second letter of BP at the crop edge; both were re-read on the
wider crops. What the mask does corroborate is the glyph structure and the box
geometry, and the band sequence fixes that these are the ninth and tenth data
rows of fifteen.

## 3. How the boxes were measured

Every box is an ink extent computed from pixels, with the mask the T508 to T663
line has used unchanged: `(B-R) > 12`, `(B-G) > 8`, luminance < 185.

- a fixed window per row that holds the figures and nothing else;
- the box is the union extent of the mask inside that window.

Windows: row 9 `x 990-1215, y 2395-2500`; row 10 `x 1040-1145, y 2511-2612`.

The windows were fixed from the ink, not from an assumed row pitch and not from
any box in the record. The band probe printed the column components of each band:
row 9 has three figure components at `x 1007-1075` (y 2414-2488), `x 1078-1137`
(y 2413-2481) and `x 1147-1201` (y 2405-2474); row 10 has one, at `x 1052-1128`
(y 2521-2601). The words cell starts at `x 1542` on row 9 and `x 1505` on row 10,
and nothing sits between the last figure glyph and those cells. The band above
row 9 ends at y 2370 (row 8) and the band below row 10 starts at y 2625, so no
word-cell ink, no printed rule and no neighbouring row can enter a window.

Three checks on each box, from `docs/evidence/t666_measure_boxes.txt`:

- **no clipping.** The pixel row and column immediately outside each box, inside
  its window, carry 0 ink on all four sides for both rows. The box is bounded by
  the ink, not by the window.
- **no window contact.** Row 9 sits 17 / 13 / 10 / 11 px inside its window on
  L / R / T / B; row 10 sits 12 / 16 / 10 / 10 px inside. The first and last six
  columns of each window hold 0 ink.
- **an independent re-measure.** `docs/evidence/t666_remeasure.py` is separate
  code: a per-pixel `getpixel()` loop, no numpy, no scipy, no reuse of the
  measurement script. It returns both boxes exactly.

    position  9  written [1007, 2405, 195, 84]  tight [1007, 2405, 195, 84]  ink  3976  EXACT
    position 10  written [1052, 2521, 77, 81]   tight [1052, 2521, 77, 81]   ink  1775  EXACT

A fourth check is the counter topology. `docs/evidence/t666_measure_boxes.py`
floods the background from outside each glyph box and reports the enclosed
counters:

| Glyph | Extent | Counters | Counter extent and area |
|---|---|---:|---|
| row 9, glyph 1 | x 1007-1075, y 2414-2488 | 1 | x 1014-1068, y 2423-2481, 2,470 px |
| row 9, glyph 2 | x 1078-1137, y 2413-2481 | 1 | x 1086-1130, y 2425-2473, 1,634 px |
| row 9, glyph 3 | x 1147-1201, y 2405-2474 | 0 | none, an open shape |
| row 10, glyph 1 | x 1052-1128, y 2521-2601 | 1 | x 1060-1121, y 2529-2593, 3,181 px |

Read that table as three claims. Row 9's first two glyphs are closed loops with
one counter each and no stem leaving the loop, which is a 0 and not a 6 or a 9.
Row 9's third glyph encloses nothing, which rules out 0, 6, 8 and 9; the stroke
profile in `docs/evidence/t666_ascii.txt` shows a stem that starts 3 px wide at
x 1188-1190 on y 2405 and leans left through the x 1176-1192 columns to y 2474,
a flag that leaves the stem's left side at y 2433 and descends to x 1147 by
y 2445, standing clear of the stem as two runs at y 2442-2445 and separating by
y 2448, and a flat base bar x 1155-1201 at y 2465-2474. That is a 1, not a 7.
Row 10's single glyph is the same closed loop as row 9's zeros, one counter, no
stem anywhere.

`docs/evidence/t666_ascii.txt` renders all four glyphs at 4x2 px per character so
the shapes can be checked by eye against the same pixels.

`docs/evidence/t666_qc_rows_9_10.jpg` draws each window in green and each
measured box in red on the page at 3x. A visual check of that overlay found each
red box covering its figures only, with no printed rule, no word-cell ink and no
neighbouring row inside, and the digits inside read 001 and 0.

One property of the boxes worth stating: row 10's box is one glyph; row 9's is
the union of three, so it contains the inter-glyph gaps `x 1076-1077` and
`x 1138-1146` as white space by construction. The T578 field set asks for one box
per row, so the union is deliberate.

## 4. The write

`docs/evidence/t666_write_rows.py` asserts eight things before and after it
writes, and stops rather than overwrite:

1. the record on disk is byte-equal to the saved before-copy and hashes to
   `2cec773e...`;
2. it carries no `annotations` key;
3. its existing rows are exactly positions 1-8, parties A, AA, AAC, ADC, ADP,
   APC, APGA, APM, in that order;
4. positions 9 and 10 are not already present, so a second run refuses;
5. every new row carries exactly the seven T578 fields and its bbox is inside
   the 3072x4096 page;
6. `groundTruthVotes` is not read for a value before the write. The only thing
   taken from the block is a sha256 of its raw text span,
   `ea93a3dfb9cf...76900`, so byte-identity can be asserted without opening a
   value; comparison runs after the write;
7. after the write, rows 1-8 are byte-identical by brace-matching their raw JSON
   text out of the file, without re-serialising;
8. after the write, every byte outside the `rows` array is identical, 1,390 B
   before and after, so `notes` and all ten other keys are untouched.

**One correction after the first write.** The first write produced
`cff81ff441b4184043bdf3ecaa8e1af07115daa112bf56c2e3d8c9537a1379fb` (13,533 B)
with a clause in row 9's note - "as row 5 of this page would" - that cited a row
which is ADP, not a 7, and so pointed at the wrong evidence for the 1-versus-7
argument. `docs/evidence/t666_fix_note.py` removed that clause by a byte-level
substring replacement, asserting that the substring occurred exactly once, that
only `rows[8].note` changed at the JSON level, that rows 1-8 and row 10 were
byte-identical in raw text, and that every byte outside the rows array was
unchanged. The record is the result: 13,504 B, `8952a4e0...`. The note text as it
now stands is the text in `t666_write_rows.py`.

Position 9, as written. The note string is elided to `...` here for width; the
full text is in the record and in `t666_rows_9_10.json`, and every other field is
verbatim:

```json
{
 "bbox": [1007, 2405, 195, 84],
 "ink": "hand",
 "note": "IN FIGURES '001', a zero-padded three-digit entry: ...",
 "party": "APP",
 "position": 9,
 "state": "PRESENT",
 "votes": 1
}
```

Position 10, as written:

```json
{
 "bbox": [1052, 2521, 77, 81],
 "ink": "hand",
 "note": "IN FIGURES '0', a single zero, not a zero-padded group: ...",
 "party": "BP",
 "position": 10,
 "state": "PRESENT",
 "votes": 0
}
```

The full notes are in `docs/evidence/t666_rows_9_10.json`, 2,501 B, sha256
`8c37f48b857c853d554dc43be0deb5e544afb39e5c6441b96767d7da2bd2e0cc`, and in the
record itself.

## 5. Verification

### 5.1 Before/after key diff

The ticket asks for a key diff, so the check runs at two levels. Line level: 28
added lines, **0 removed or modified lines**, every existing line surviving
unchanged and in order.

    byte diff: 28 added line(s), 0 removed line(s)
      removed lines: []
      every existing line survives unchanged, in order: True

Key level, from `docs/evidence/t666_checks.txt`:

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
| rows | False | False | 9,587 -> 12,114 |
| ward | True | True | 7 -> 7 |

`rows` differs, as it must. Every other key is identical as a value and as raw
text, `notes` included, so the T414 narrative and its claim that the fifteen row
figures sum to 372 are exactly as they were. No key was added or removed.

### 5.2 groundTruthVotes, after the write

Run only after the file was written, from `docs/evidence/t666_checks.txt`:

    position  9 APP  record   1  groundTruth   1  agree
    position 10 BP   record   0  groundTruth   0  agree
    10 of 10 rows agree
    record rows sum, positions 1-10 368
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
    Ran 10 tests in 0.030s

    OK

Exit 0. Transcript `docs/evidence/t666_c2_contract_tests.txt`. The test reads the
published schema and `naijaocr_bench.admissibility` and builds its records
synthetically, so it does not consume `SENT3-13.json`; it proves the six-item C2
contract is intact, not that this record satisfies it.

### 5.5 Nothing else moved

Only `SENT3-13.json` was written (mtime 2026-12-09 21:52:13 local, 20:52:13Z).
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
   positions 1-10 of 15. A consumer that sums `rows` gets 368, not the 372 valid
   votes the page reports and the `notes` narrative states. There is no
   `rows_complete: false`, and the ticket forbids touching `notes`.
2. **C2 was failing before this ticket and still fails.** Adding rows cannot fix
   an absent `annotations` block, and the ticket rules one out. The record should
   not be used as an admissible label.
3. **The read was not blind.** `groundTruthVotes` was on screen when the record
   was opened to check the existing row set, as disclosed in section 2.
   Agreement with it is self-consistency. The masking, the windows and the boxes
   were derived from pixels and are unaffected; the values are the part that was
   not independently blinded.
4. **The party and S/N readings are visual only.** The printed letters and rules
   fall outside the blue mask, so nothing in this ticket measures them. A wrong
   party on the right row would agree with the wrong `groundTruthVotes` entry and
   look like agreement. APP and BP were re-read at 12x and 14x after a 10x crop
   clipped a letter, which is the only independent check those two strings got.
5. **One reader.** `double_annotated` is not a key on this record and no pass
   block exists, so this is a single read by one person.
6. **No rotation was applied.** The page is slightly tilted; the boxes are
   axis-aligned extents in image coordinates, which is what a bounding box means
   here, but they are wider and taller than a tilted glyph's own footprint.
7. **Row 9's box is much wider than row 10's** (195 px against 77) because it
   holds three glyphs. Its width is the union extent, not a per-glyph width.
8. **The figures cells disagree in style across rows.** This enumerator pads row
   9 to three digits (`001`) but wrote row 10 as a bare `0`, the same pattern as
   rows 5 and 8. The transcription is the numeric value, which is the only
   reading that compares across sheets, but it is a judgement and the notes
   record it.
9. **Row 9 carries the same figures and word as row 7.** `001` / `ONE` appears
   twice on this page, on APGA and on APP. Both were read independently from
   their own bands and their boxes differ (180x80 at y 2182 against 195x84 at
   y 2405), so this is not a duplicated copy, but a reader skimming the record
   could mistake one for the other.
10. **`records_manifest.json` was not regenerated.** It is a generated bundle and
    every earlier row ticket in this sequence left it alone for the same reason;
    any bundle-based CLI run will not see these rows.

## 7. Artifacts

| Item | Path or hash |
|---|---|
| Updated record | `labels/sentinel3/records/SENT3-13.json`, 13,504 B, `8952a4e08e148681fb19105a2aa41a6bbf1085974e7deec3d3cba024ac3fda25` |
| Record before | `~/.hermes/cache/scratch/t666/SENT3-13.before.json`, 10,977 B, `2cec773e4e1ebc20009d0ba4601b370878b13af3e95cfac10b28cbeab994badf` |
| Rows 9-10 block | `docs/evidence/t666_rows_9_10.json`, 2,501 B, `8c37f48b857c853d554dc43be0deb5e544afb39e5c6441b96767d7da2bd2e0cc` |
| Read record | `~/.hermes/cache/scratch/t666/reads_t666.json`, 909 B, `e52c0db13b1aaf6be195fbd653d1ba2c203709c2dbeb1acf8ba58cacfdb490a0` |
| Write script and transcript | `docs/evidence/t666_write_rows.py`, `t666_write_rows.txt` |
| Note correction and transcript | `docs/evidence/t666_fix_note.py`, `t666_fix_note.txt` |
| Box measurement and output | `docs/evidence/t666_measure_boxes.py`, `t666_measure_boxes.txt` |
| Band and column probe | `docs/evidence/t666_band_probe.py`, `t666_band_probe.txt` |
| Crops | `docs/evidence/t666_crops.py`, `t666_crops.txt` |
| ASCII render and stroke profile | `docs/evidence/t666_ascii.py`, `t666_ascii.txt` |
| Independent re-measure | `docs/evidence/t666_remeasure.py`, `t666_remeasure.txt` |
| Record checks | `docs/evidence/t666_checks.py`, `t666_checks.txt` |
| C2 contract tests | `docs/evidence/t666_c2_contract_tests.txt` |
| QC overlay, rows 9-10 | `docs/evidence/t666_qc_rows_9_10.jpg`, 300,347 B, `34c4178f6f3de46d...` |
| QC overlay, full page | `docs/evidence/t666_qc_rows_9_10_full.jpg`, 584,209 B, `f0f484d8327df653...` |
| Read crops | `~/.hermes/cache/scratch/t666/` (`fig_r9.png`, `words_r9.png`, `fig_r10.png`, `words_r10.png`, `party_r9.png`, `party_r10.png`, `sn_party_r9.png`, `sn_party_r10.png`, `party_sn.png`, `band_r9_r10.png`, `row_r9.png`, `row_r10.png`) |

## 8. What remains

1. The next band on this sheet starts at `y 2625`, and the same method applies to
   positions 11-15.
2. The record needs positions 11-15 before its `rows` sum can be compared with the
   372 the `notes` narrative states.
3. The pass block is still missing and is the only structural thing C2 asks for
   beyond the row boxes.
