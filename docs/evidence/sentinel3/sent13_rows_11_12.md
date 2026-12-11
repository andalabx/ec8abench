# T672: sheet_13 positions 11-12 added to SENT3-13.json

Ticket T672. Date 2026-12-09 (UTC, written 21:15Z). Author: Pierce Anda.
Repo: `/home/pierce/work/naijaocr-bench`.
Scope: read positions 11 and 12 of `labels/sentinel3/img/sheet_13.jpg` (NNPP, PRP)
and append them to the existing `rows` array in
`labels/sentinel3/records/SENT3-13.json` using the T578 per-row field set
(position, party, votes, state, bbox, ink, note), measuring each box by the T637
ink-extent method, with no value reused from `groundTruthVotes` before the write.
Rows 1-10 and every existing key stay byte-identical.
`groundTruthVotes` is comparison-only after the write; a mismatch is recorded,
never edited away. No annotation pass block, no other sheet, no network.

## 1. Result

Two rows were read from the page and appended. The record's sha256 changed from

    8952a4e08e148681fb19105a2aa41a6bbf1085974e7deec3d3cba024ac3fda25   (13,504 B, before)

to

    a06382601a52751c9fb083fa3e1e3aaf6239ae1af9165011ba0ef0b9a72da8c8   (15,614 B, after)

| Position | Party | Votes | State | Ink | bbox [x, y, w, h] | Ink px | Ink fraction |
|---:|---|---:|---|---|---|---:|---:|
| 11 | NNPP | 0 | PRESENT | hand | 1041, 2625, 80, 93 | 2,028 | 0.273 |
| 12 | PRP | 0 | PRESENT | hand | 1046, 2748, 72, 80 | 1,604 | 0.278 |

Both votes agree with `groundTruthVotes` when compared after the write
(section 5.2). No mismatch was found, so nothing had to be recorded as one.

The `rows` array already held positions 1-10 (T652, T655, T659, T663, T666), so
this is an append. The file keeps the canonical `sort_keys=True, indent=1`
serialisation and the same eleven top-level keys. The before/after key diff is
empty apart from `rows` (section 5.1), and rows 1-10 are byte-identical: their
raw row text hashes are unchanged at 1,162 B, 976 B, 1,483 B, 1,359 B, 710 B,
1,313 B, 1,600 B, 949 B, 1,625 B and 894 B, `3eb8c891653a...`,
`8a3b93a120e7...`, `db60c88aed1d...`, `986f425f96de...`, `a9910dcd6f24...`,
`53479fb37513...`, `a401218647ae...`, `39d2a74d6fdc...`, `854ca087ffff...` and
`687abc5110b4...`.

The ticket's named test result line:

    Ran 10 tests in 0.025s
    OK

## 2. What the page says

The image was opened from disk: 3,072 x 4,096 RGB, 3,945,116 B, sha256
`d9c44285c2e80f5ae55240cc36676e2e4f4ec31d6e7e54305d7ed822fdf1489c`. Median
luminance 165, 5th percentile 68, blue-mask fraction 0.0503, the same photograph
T652, T655, T659, T663 and T666 read.

The band probe in `docs/evidence/t672_band_probe.txt` was run over y 2560-3300
rather than trusting T666's note that the band below row 10 opens at y 2625. It
finds, at the figures column x 900-1420:

| Band | y extent | Height | Which row |
|---|---:|---:|---|
| 1 | 2560-2601 (opens above the window) | 42 seen | row 10, BP, already in the record |
| 2 | 2625-2717 | 93 | **row 11, in scope** |
| 3 | 2748-2827 | 80 | **row 12, in scope** |
| 4 | 2857-2945 | 89 | row 13, not in scope |
| 5 | 2977-3058 | 82 | row 14, not in scope |
| 6 | 3078-3170 | 93 | row 15, not in scope |

The two rows in scope are therefore the eleventh and twelfth data rows of
fifteen, read off the printed S/N and party columns, not assumed:

| Position | S/N (printed) | Party (printed) | IN FIGURES | IN WORDS | Record |
|---:|---:|---|---|---|---:|
| 11 | 11 | NNPP | `0`, one glyph | "ZERO", one line | 0 |
| 12 | 12 | PRP | `0`, one glyph | "ZERO", one line | 0 |

Two points from the read:

- **Row 11's zero carries a diagonal stroke.** It is a closed oval with one
  counter, and a straight stroke runs from the loop's top-right shoulder
  down-left across the upper half and ends free inside the loop at y 2663-2664,
  about 8 px clear of the left arc (ASCII render in
  `docs/evidence/t672_ascii.txt`; zoom read of `r11_top.png`). It does not divide
  the counter, does not leave the loop and is not a second glyph - the window
  holds one component - so it is a pen mark inside the zero, not a slash that
  changes the value and not a 6 or a 9 (a 6 or 9 counter would sit in half the
  glyph; this counter spans y 2635-2711 of a box y 2625-2717). It is also why
  row 11's box is 93 px tall against row 12's 80.
- **Row 12's zero is a plain closed oval.** One counter, no interior mark, no
  flanking dash. The words cell for both rows spells "ZERO".

**Disclosure.** The digits and words were read through this host's vision tool on
local crops (section 7), not by unaided eye. No OCR package ran, no bench model
was invoked, and no network request was made. This read was **not blind**:
`groundTruthVotes` was on screen when the record was opened to confirm the
existing row set, and `labels/sentinel3/manifest.json` (which carries the same
fifteen counts) was printed while locating files. No value was copied. The
reading was written to `reads_t672.json` at 21:05:02Z, before the measurement
script ran and before any comparison, and the write script opens
`groundTruthVotes` only through a sha256 of its raw text span (section 4).
Agreement with `groundTruthVotes` is therefore self-consistency, not independent
corroboration.

What is independent is the two-cell check. The figures cell and the words cell
are separate transcriptions by the same enumerator, and both rows spell ZERO for
a written 0. A misread digit would have to be repeated in words in the same row
to go unnoticed.

**A weakness worth naming.** The printed party letters and printed rules fall
outside the blue mask on this page, as measured for rows 5-6 in
`t659_party_check.txt`. So the party readings (NNPP, PRP) and the S/N readings
(11, 12) are visual only and are not corroborated by any pixel measurement in
this ticket. They were read at 3x on `party_sn_11_12.png`, which shows the two
printed cells "11 NNPP" and "12 PRP" in a single crop, so the pairing of number
to party is not a memory step. What the mask does corroborate is the glyph
structure and the box geometry, and the band sequence fixes that these are the
eleventh and twelfth data rows of fifteen.

## 3. How the boxes were measured

Every box is an ink extent computed from pixels, with the mask the T508 to T666
line has used unchanged: `(B-R) > 12`, `(B-G) > 8`, luminance < 185.

- a fixed window per row that holds the figures and nothing else;
- the box is the union extent of the mask inside that window.

Windows: row 11 `x 1025-1140, y 2615-2730`; row 12 `x 1030-1140, y 2738-2840`.

The windows were fixed from the ink, not from an assumed row pitch and not from
any box in the record. The band probe printed the column components of each
band: row 11 has one figure component at `x 1041-1120` (y 2625-2717), ink 2,028;
row 12 has one, at `x 1046-1117` (y 2748-2827), ink 1,604. The words cell starts
at `x 1501` on row 11 and `x 1514` on row 12, and the probe finds no component
at all between x 800 and the figures cell on either band - unlike sheet_08,
there is no flanking dash to allow for. The band above row 11 ends at y 2601 and
the band below row 12 starts at y 2857, so no word-cell ink, no printed rule and
no neighbouring row can enter a window.

Three checks on each box, from `docs/evidence/t672_measure_boxes.txt`:

- **no clipping.** The pixel row and column immediately outside each box, inside
  its window, carry 0 ink on all four sides for both rows. The box is bounded by
  the ink, not by the window.
- **no window contact.** Row 11 sits 16 / 19 / 10 / 12 px inside its window on
  L / R / T / B; row 12 sits 16 / 22 / 10 / 12 px inside. The first and last six
  columns of each window hold 0 ink.
- **an independent re-measure.** `docs/evidence/t672_remeasure.py` is separate
  code: a per-pixel `getpixel()` loop, no numpy, no scipy, no reuse of the
  measurement script. It returns both boxes exactly.

    position 11  written [1041, 2625, 80, 93]  tight [1041, 2625, 80, 93]  ink  2028  EXACT
    position 12  written [1046, 2748, 72, 80]  tight [1046, 2748, 72, 80]  ink  1604  EXACT
    mismatches: 0

A fourth check is the counter topology. `docs/evidence/t672_measure_boxes.py`
floods the background from outside each glyph box and reports the enclosed
counters:

| Glyph | Extent | Counters | Counter extent and area |
|---|---|---:|---|
| row 11 | x 1041-1120, y 2625-2717 | 1 | x 1048-1113, y 2635-2711, 3,506 px |
| row 12 | x 1046-1117, y 2748-2827 | 1 | x 1054-1110, y 2757-2819, 2,772 px |

Read that table as two claims. Each glyph is a closed loop with exactly one
counter and no stem leaving the loop, which is a 0 and not a 6, a 9 or an 8. One
counter rather than two also means row 11's diagonal does not split the interior,
so it is a mark inside a zero rather than a stroke that closes a second loop.

`docs/evidence/t672_ascii.txt` renders both glyphs at 4x2 px per character so the
shapes can be checked by eye against the same pixels; the diagonal in row 11's
upper half and its free end are visible there, and row 12 is a clean ring.

`docs/evidence/t672_qc_rows_11_12.jpg` draws each window in green and each
measured box in red on the page at 3x. A visual check of that overlay found each
red box covering its figures only, with no printed rule, no word-cell ink and no
neighbouring row inside, and the digits inside read 0 and 0.

## 4. The write

`docs/evidence/t672_write_rows.py` asserts ten things before and after it
writes, and stops rather than overwrite:

1. the record on disk is byte-equal to the saved before-copy and hashes to
   `8952a4e0...`;
2. it carries no `annotations` key;
3. its existing rows are exactly positions 1-10, parties A, AA, AAC, ADC, ADP,
   APC, APGA, APM, APP, BP, in that order;
4. positions 11 and 12 are not already present, so a second run refuses;
5. every new row carries exactly the seven T578 fields and its bbox is inside
   the 3072x4096 page;
6. the votes and party written are the ones in `reads_t672.json`, and the bbox is
   the measured box from `measured_boxes.json`, so the write cannot silently
   substitute another source for a value;
7. `groundTruthVotes` is not read for a value before the write. The only thing
   taken from the block is a sha256 of its raw text span,
   `ea93a3dfb9cf...76900` (184 B), so byte-identity can be asserted without
   opening a value; comparison runs after the write;
8. after the write, rows 1-10 are byte-identical by brace-matching their raw JSON
   text out of the file, without re-serialising;
9. after the write, every byte outside the `rows` array is identical, 1,390 B
   before and after, so `notes` and all ten other keys are untouched;
10. after the write, each row is compared with `groundTruthVotes` and the result
    printed; a mismatch would be reported, not edited away.

Position 11, as written. The note string is elided to `...` here for width; the
full text is in the record and in `~/.hermes/cache/scratch/t672/rows_11_12.json`,
and every other field is verbatim:

```json
{
 "bbox": [1041, 2625, 80, 93],
 "ink": "hand",
 "note": "IN FIGURES '0', a single zero: one closed oval at x 1041-1120, ...",
 "party": "NNPP",
 "position": 11,
 "state": "PRESENT",
 "votes": 0
}
```

Position 12, as written:

```json
{
 "bbox": [1046, 2748, 72, 80],
 "ink": "hand",
 "note": "IN FIGURES '0', a single zero: one closed oval at x 1046-1117, ...",
 "party": "PRP",
 "position": 12,
 "state": "PRESENT",
 "votes": 0
}
```

The full notes are in `~/.hermes/cache/scratch/t672/rows_11_12.json`, 2,085 B,
sha256 `15571becf1818512417dbb1abf84e7f62fe8ed208c1fadfc8ddb6bb041a8fa89`, and in
the record itself.

## 5. Verification

### 5.1 Before/after key diff

Key level, from `docs/evidence/t672_checks.txt`:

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
| rows | False | False | 12,114 -> 14,224 |
| ward | True | True | 7 -> 7 |

`rows` differs, as it must. Every other key is identical as a value and as raw
text, `notes` included, so the T414 narrative and its claim that the fifteen row
figures sum to 372 are exactly as they were. No key was added or removed. The
set of keys whose raw text changed is `['rows']` and nothing else, and that
assertion is enforced in the write script before it exits.

At the byte level, the write script also reports that all bytes outside the
`rows` array are identical (1,390 B of file text either side), and that each of
rows 1-10 is byte-identical raw JSON.

### 5.2 groundTruthVotes, after the write

Run only after the file was written, from `docs/evidence/t672_write_rows.txt`:

    pos 11 NNPP transcribed   0  groundTruthVotes   0  agree
    pos 12 PRP  transcribed   0  groundTruthVotes   0  agree
    12 of 12 rows agree
    record rows sum, positions 1-12 368
    record groundTruthVotes block sum 372 (all 15 parties, untouched)
    MISMATCHES none

No mismatch was found, so nothing had to be recorded as one. The raw
`groundTruthVotes` block hashes to `ea93a3dfb9cf...76900` before and after, so
the comparison did not mutate what it compared.

### 5.3 C2 status, before and after

    C2 before FAIL  no annotation pass recorded (no annotator_id, pass number, start/finish timestamps or tool_version); 15 of 15 transcribed values carry no bbox ...
    C2 after  FAIL  no annotation pass recorded (no annotator_id, pass number, start/finish timestamps or tool_version); 15 of 15 transcribed values carry no bbox ...

C2 fails on this record before and after, for the same reason and with the same
reason string. The ticket forbids an annotation pass block, which is exactly the
missing item C2 names. The second clause is worth reading carefully: `check_c2`
projects the record from `groundTruthVotes` (fifteen values, no boxes) rather
than from `rows`, so the twelve measured bboxes are not what it inspects. This
ticket adds two audited rows and moves C2 not at all.

### 5.4 The test the ticket names

    $ python3 -m unittest tests.test_c2_contract
    ..........
    ----------------------------------------------------------------------
    Ran 10 tests in 0.025s

    OK

Exit 0. Transcript `docs/evidence/t672_c2_contract_tests.txt`. The test reads the
published schema and `naijaocr_bench.admissibility` and builds its records
synthetically, so it does not consume `SENT3-13.json`; it proves the six-item C2
contract is intact, not that this record satisfies it.

### 5.5 Nothing else moved

Only `SENT3-13.json` was written (mtime 2026-12-09 22:10:13 local, 21:10:13Z,
15,614 B). Every other record predates it; the newest, `SENT3-12.json`, is 20:19
local from T648. Unchanged and re-hashed after the write:

| File | sha256 |
|---|---|
| `labels/sentinel3/manifest.json` | `75ac609a39000a2ef0b0a195c67a60bdeeb910177eac66475bd25e33ad9ebc9d` |
| `labels/sentinel3/img/sheet_13.jpg` | `d9c44285c2e80f5ae55240cc36676e2e4f4ec31d6e7e54305d7ed822fdf1489c` |

No network request was made by any script in this ticket; all of them open local
files only.

## 6. Limitations and open questions

1. **The rows array is still partial and nothing in the file says so.** It holds
   positions 1-12 of 15. A consumer that sums `rows` gets 368, not the 372 valid
   votes the page reports and the `notes` narrative states. There is no
   `rows_complete: false`, and the ticket forbids touching `notes`.
2. **C2 was failing before this ticket and still fails.** Adding rows cannot fix
   an absent `annotations` block, and the ticket rules one out. The record should
   not be used as an admissible label.
3. **The read was not blind.** `groundTruthVotes` was on screen when the record
   was opened to check the existing row set, and the third-party manifest was
   printed while locating files, as disclosed in section 2. Agreement with it is
   self-consistency. The masking, the windows and the boxes were derived from
   pixels and are unaffected; the values are the part that was not independently
   blinded.
4. **The party and S/N readings are visual only.** The printed letters and rules
   fall outside the blue mask, so nothing in this ticket measures them. A wrong
   party on the right row would agree with the wrong `groundTruthVotes` entry and
   look like agreement. NNPP and PRP were read once, at 3x, in the same crop that
   shows their S/N cells.
5. **Row 11's value rests on a shape argument, not only on the counter.** The
   diagonal inside the zero is unusual on this page: rows 10 and 12 are plain
   ovals. The value is 0 because the counter spans the full interior height (a
   6 or 9 would leave the counter in half the glyph), because the words cell
   spells ZERO, and because a 0 with a stray stroke inside is still a 0. A reader
   who thinks the stroke is a digit should re-read `r11_top.png`; the cell holds
   one connected component in the blue mask, which is why no split was possible.
6. **One reader.** `double_annotated` is not a key on this record and no pass
   block exists, so this is a single read by one person.
7. **No rotation was applied.** The page is slightly tilted; the boxes are
   axis-aligned extents in image coordinates, which is what a bounding box means
   here, but they are wider and taller than a tilted glyph's own footprint.
8. **Row 11's words cell is four components and row 12's is three.** On row 12
   the last two letters of ZERO are joined in one component (x 1716-1847). That
   is a property of the hand, not a missing letter.
9. **`records_manifest.json` was not regenerated.** It is a generated bundle and
   every earlier row ticket in this sequence left it alone for the same reason;
   any bundle-based CLI run will not see these rows.

## 7. Artifacts

| Item | Path or hash |
|---|---|
| Updated record | `labels/sentinel3/records/SENT3-13.json`, 15,614 B, `a06382601a52751c9fb083fa3e1e3aaf6239ae1af9165011ba0ef0b9a72da8c8` |
| Record before | `~/.hermes/cache/scratch/t672/SENT3-13.before.json`, 13,504 B, `8952a4e08e148681fb19105a2aa41a6bbf1085974e7deec3d3cba024ac3fda25` |
| Rows 11-12 block | `~/.hermes/cache/scratch/t672/rows_11_12.json`, 2,085 B, `15571becf1818512417dbb1abf84e7f62fe8ed208c1fadfc8ddb6bb041a8fa89` |
| Read record | `~/.hermes/cache/scratch/t672/reads_t672.json`, 827 B, `da2adc091b1d06309e3b2a3f9d8e720f220b73366ec5a76211dccd742be0c1b3` |
| Write script and transcript | `docs/evidence/t672_write_rows.py`, `t672_write_rows.txt` |
| Box measurement and output | `docs/evidence/t672_measure_boxes.py`, `t672_measure_boxes.txt` |
| Band and column probe | `docs/evidence/t672_band_probe.py`, `t672_band_probe.txt` |
| Crops | `docs/evidence/t672_crops.py`, `t672_crops.txt` |
| ASCII render | `docs/evidence/t672_ascii.py`, `t672_ascii.txt` |
| Independent re-measure | `docs/evidence/t672_remeasure.py`, `t672_remeasure.txt` |
| Record checks | `docs/evidence/t672_checks.py`, `t672_checks.txt` |
| C2 status before/after | `docs/evidence/t672_c2_status.txt` |
| C2 contract tests | `docs/evidence/t672_c2_contract_tests.txt` |
| QC overlay, rows 11-12 | `docs/evidence/t672_qc_rows_11_12.jpg`, 306,206 B, `4ab0146b729ad91c8551...` |
| QC overlay, full page | `docs/evidence/t672_qc_rows_11_12_full.jpg`, 584,058 B |
| Read crops | `~/.hermes/cache/scratch/t672/` (`fig_r11.png`, `words_r11.png`, `row_r11.png`, `fig_r12.png`, `words_r12.png`, `row_r12.png`, `party_sn_11_12.png`, `band_r11_r12.png`, `r11_top.png`) |

## 8. What remains

1. The next band on this sheet is at `y 2857-2945` (row 13), then `2977-3058`
   (row 14) and `3078-3170` (row 15), and the same method applies.
2. The record needs positions 13-15 before its `rows` sum can be compared with the
   372 the `notes` narrative states.
3. The pass block is still missing and is the only structural thing C2 asks for
   beyond the row boxes.
