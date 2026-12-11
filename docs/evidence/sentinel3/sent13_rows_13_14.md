# T691: sheet_13 positions 13-14 added to SENT3-13.json

Ticket T691. Date 2026-12-11 (UTC, written 19:50Z). Author: Pierce Anda.
Repo: `/home/pierce/work/naijaocr-bench`.
Scope: read positions 13 and 14 of `labels/sentinel3/img/sheet_13.jpg` (SDP, YPP)
and append them to the existing `rows` array in
`labels/sentinel3/records/SENT3-13.json` using the T578 per-row field set
(position, party, votes, state, bbox, ink, note), measuring each box by the T637
ink-extent method, with no value reused from `groundTruthVotes` before the write.
Rows 1-12 and every existing key stay byte-identical, proved by a before/after
key diff. `groundTruthVotes` is comparison-only after the write; a mismatch is
recorded, never edited away. Two rows only, no pass block, no other sheet, no
network.

## 1. Result

Two rows were read from the page and appended. The record's sha256 changed from

    a06382601a52751c9fb083fa3e1e3aaf6239ae1af9165011ba0ef0b9a72da8c8   (15,614 B, before)

to

    ca51e71db3da964666997d87c0a6d6d53a86579eebedf89d099207f76e7601ce   (17,570 B, after)

| Position | Party | Votes | State | Ink | bbox [x, y, w, h] | Ink px | Ink fraction |
|---:|---|---:|---|---|---|---:|---:|
| 13 | SDP | 0 | PRESENT | hand | 1040, 2857, 76, 89 | 1,798 | 0.266 |
| 14 | YPP | 0 | PRESENT | hand | 1040, 2977, 80, 82 | 1,950 | 0.297 |

Both votes agree with `groundTruthVotes` when compared after the write
(section 5.2). No mismatch was found, so nothing had to be recorded as one.

The `rows` array already held positions 1-12 (T652, T655, T659, T663, T666,
T672), so this is an append. The file keeps the canonical `sort_keys=True,
indent=1` serialisation and the same eleven top-level keys. The before/after key
diff is empty (section 5.1), and rows 1-12 are byte-identical: their raw row text
hashes are unchanged at 1,162 B, 976 B, 1,483 B, 1,359 B, 710 B, 1,313 B,
1,600 B, 949 B, 1,625 B, 894 B, 1,241 B and 861 B, `3eb8c891653a...`,
`8a3b93a120e7...`, `db60c88aed1d...`, `986f425f96de...`, `a9910dcd6f24...`,
`53479fb37513...`, `a401218647ae...`, `39d2a74d6fdc...`, `854ca087ffff...`,
`687abc5110b4...`, `df7842fcc167...` and `32c9b5d0152c...`.

The ticket's named test result line:

    Ran 10 tests in 0.029s
    OK

## 2. What the page says

The image was opened from disk: 3,072 x 4,096, 3,945,116 B, sha256
`d9c44285c2e80f5ae55240cc36676e2e4f4ec31d6e7e54305d7ed822fdf1489c`. Luminance
median 165, 5th percentile 68, overall mask ink fraction 0.0503 (from the header of
`t691_measure_boxes.txt`) — the same photograph T652, T655, T659, T663, T666 and
T672 read, i.e. positions 1-2, 3-4, 5-6, 7-8, 9-10 and 11-12 in that order.

`docs/evidence/t691_band_probe.py` was run over y 2800-3260 at the figures column
x 900-1420 rather than carrying T672's row-pitch assumption forward. Its output,
`docs/evidence/t691_band_probe.txt`:

| Band | y extent | Height | Which row |
|---|---:|---:|---|
| 1 | 2800-2827 (cut by the top of the scan) | 28 seen | row 12, PRP, already in the record |
| 2 | 2857-2945 | 89 | **row 13, in scope** |
| 3 | 2977-3058 | 82 | **row 14, in scope** |
| 4 | 3078-3170 | 93 | row 15, not in scope |

The two rows in scope are the thirteenth and fourteenth data rows of fifteen. The
S/N and party columns were read off the printed cells, not inferred from the
band position:

| Position | S/N (printed) | Party (printed) | IN FIGURES | IN WORDS | Record |
|---:|---:|---|---|---|---:|
| 13 | 13 | SDP | `0`, one glyph | "ZERO", one line | 0 |
| 14 | 14 | YPP | `0`, one glyph | "ZERO", one line | 0 |

Both figures cells are a single closed loop: no interior mark, no flanking dash,
and on both bands the mask carries **0 ink in x 800-999**, so there is no leading
dash anywhere on the row. Both words cells spell ZERO in one line with no dash.
The pairing of figure to word was read in one crop (`band_r13_r14.png`) as well as
in the per-cell crops, so it is not a memory step.

**Disclosure.** The digits and words were read through this host's vision tool on
local crops (section 7), not by unaided eye. No OCR package ran, no bench model
was invoked, and no network request was made. This read was **not blind**: the
ticket requires reading the record on disk first, so `groundTruthVotes` was on
screen when `SENT3-13.json` was opened to confirm the existing row set, and the
fifteen counts are visible in that block. No value was copied from it. The read
was written to `reads_t691.json` at 19:47:07Z, before the measurement script ran
and before any comparison, and the write script opens `groundTruthVotes` only
through a sha256 of its raw text span (section 4). Agreement with
`groundTruthVotes` is therefore self-consistency, not independent corroboration.

What is independent is the two-cell check. The figures cell and the words cell
are separate transcriptions by the same enumerator, and both rows spell ZERO for
a written 0. A misread digit would have to be repeated in words in the same row
to go unnoticed.

**A weakness worth naming.** The printed party letters and printed rules fall
outside the blue mask on this page, as measured for rows 5-6 in
`t659_party_check.txt`. So the party readings (SDP, YPP) and the S/N readings
(13, 14) are visual only and are not corroborated by any pixel measurement in
this ticket. They were read at 3x on `party_sn_13_14.png`, a single crop holding
both printed rows "13 SDP" and "14 YPP".

## 3. How the boxes were measured

Every box is an ink extent computed from pixels, with the mask the T508 to T672
line has used unchanged: `(B-R) > 12`, `(B-G) > 8`, luminance < 185.

- a fixed window per row that holds the figures cell and nothing else;
- the box is the union extent of the mask inside that window.

Windows: row 13 `x 1025-1139, y 2848-2955`; row 14 `x 1025-1139, y 2968-3068`
(inclusive pixel bounds, as the measure script prints them).

The windows were fixed from the ink, not from an assumed row pitch and not from
any box in the record. The band probe printed the column components of each band:
row 13 has one figure component at `x 1040-1115` (y 2857-2945), ink 1,798; row 14
has one at `x 1040-1119` (y 2977-3058), ink 1,950. The words cell starts at
`x 1512` on row 13 and `x 1504` on row 14, and there is no component at all
between x 800 and the figures cell on either band. The band above row 13 ends at
y 2827 and the band below row 14 starts at y 3078, so no word-cell ink, no printed
rule and no neighbouring row can enter a window.

Three checks on each box, from `docs/evidence/t691_measure_boxes.txt`:

- **no clipping.** The pixel row and column immediately outside each box, inside
  its window, carry 0 ink on all four sides for both rows. The box is bounded by
  the ink, not by the window.
- **no window contact.** Row 13 sits 15 / 24 / 9 / 10 px inside its window on
  L / R / T / B; row 14 sits 15 / 20 / 9 / 10 px inside. The first and last six
  columns of each window hold 0 ink.
- **an independent re-measure.** `docs/evidence/t691_remeasure.py` is separate
  code: a per-pixel `getpixel()` loop, no numpy, no scipy, no reuse of the
  measurement script. It returns both boxes exactly.

    position 13  written [1040, 2857, 76, 89]  tight [1040, 2857, 76, 89]  ink  1798  EXACT
    position 14  written [1040, 2977, 80, 82]  tight [1040, 2977, 80, 82]  ink  1950  EXACT
    mismatches: 0

A fourth check is the counter topology. `t691_measure_boxes.py` floods the
background from outside each glyph box and reports the enclosed counters:

| Glyph | Extent | Counters | Counter extent and area |
|---|---|---:|---|
| row 13 | x 1040-1115, y 2857-2945 | 1 | x 1048-1108, y 2868-2937, 3,289 px (61 x 70) |
| row 14 | x 1040-1119, y 2977-3058 | 1 | x 1049-1111, y 2987-3049, 3,161 px (63 x 63) |

Read that table as two claims. Each glyph is a closed loop with exactly one
counter and no stem leaving the loop, which is a 0 and not a 6, a 9 or an 8. One
counter rather than two also excludes 8. The row 13 counter is 70 px tall in an
89 px box and the row 14 counter is 63 px in an 82 px box, so the counter fills
the interior instead of sitting in the top or bottom half as a 6 or a 9 would.

`docs/evidence/t691_ascii.txt` renders both glyphs at 4x2 px per character; each
is a symmetric ring with no stem on the right side and no interior stroke.

`docs/evidence/t691_qc_rows_13_14.jpg` draws each window in green and each
measured box in red on the page at 3x. A visual check of that overlay found each
red box covering its figures only, with no printed rule, no word-cell ink and no
neighbouring row inside, and the digits inside read 0 and 0.

## 4. The write

`docs/evidence/t691_write_rows.py` asserts ten things before and after it writes,
and stops rather than overwrite:

1. the record on disk is byte-equal to the saved before-copy and hashes to
   `a0638260...`;
2. it carries no `annotations` key;
3. its existing rows are exactly positions 1-12, parties A, AA, AAC, ADC, ADP,
   APC, APGA, APM, APP, BP, NNPP, PRP, in that order;
4. positions 13 and 14 are not already present, so a second run refuses;
5. every new row carries exactly the seven T578 fields and its bbox is inside the
   3072x4096 page;
6. the votes and party written are the ones in `reads_t691.json`, and the bbox is
   the measured box from `measured_boxes.json`, so the write cannot silently
   substitute another source for a value;
7. `groundTruthVotes` is not read for a value before the write. The only thing
   taken from the block is a sha256 of its raw text span,
   `ea93a3dfb9cf...6900` (184 B), so byte-identity can be asserted without
   opening a value; comparison runs after the write;
8. after the write, rows 1-12 are byte-identical by brace-matching their raw JSON
   text out of the file, without re-serialising;
9. after the write, every byte outside the `rows` array is identical, 1,390 B
   before and after, so `notes` and all ten other keys are untouched;
10. after the write, each row is compared with `groundTruthVotes` and the result
    printed; a mismatch would be reported, not edited away.

Position 13, as written. The note string is elided to `...` here for width; the
full text is in the record and in `~/.hermes/cache/scratch/t691/rows_13_14.json`,
and every other field is verbatim:

```json
{
 "bbox": [1040, 2857, 76, 89],
 "ink": "hand",
 "note": "IN FIGURES '0', a single zero: one closed oval at x 1040-1115, ...",
 "party": "SDP",
 "position": 13,
 "state": "PRESENT",
 "votes": 0
}
```

Position 14, as written:

```json
{
 "bbox": [1040, 2977, 80, 82],
 "ink": "hand",
 "note": "IN FIGURES '0', a single zero: one closed oval at x 1040-1119, ...",
 "party": "YPP",
 "position": 14,
 "state": "PRESENT",
 "votes": 0
}
```

The full notes are in `~/.hermes/cache/scratch/t691/rows_13_14.json`, 1,931 B,
sha256 `4e459d12423ea51cf8942057cb0d9b9b0ad38b47a1aa52506c1c67317db5c4dd`, and in
the record itself (869 B and 745 B of note text on positions 13 and 14).

## 5. Verification

### 5.1 Before/after key diff

Key level, from `docs/evidence/t691_checks.txt`:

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
| rows | False | False | 14,224 -> 16,180 |
| ward | True | True | 7 -> 7 |

`rows` differs, as it must. Every other key is identical as a value and as raw
text, `notes` included, so the narrative it carries — including that the figures
on the page read to 372 — is exactly as it was. No key was added or removed. The
set of keys whose raw text changed is `['rows']` and nothing else:

    keys whose raw text changed: ['rows']

That assertion is enforced in both scripts before they exit.

### 5.2 groundTruthVotes, after the write

Run only after the file was written, from `docs/evidence/t691_write_rows.txt`:

    pos 13 SDP  transcribed   0  groundTruthVotes   0  agree
    pos 14 YPP  transcribed   0  groundTruthVotes   0  agree
    14 of 14 rows agree
    record rows sum, positions 1-14 368
    record groundTruthVotes block sum 372 (all 15 parties, untouched)
    MISMATCHES none

No mismatch was found, so nothing had to be recorded as one. The raw
`groundTruthVotes` block hashes to `ea93a3dfb9cf...6900` before and after, so the
comparison did not mutate what it compared.

### 5.3 C2 status, before and after

    C2 before FAIL  no annotation pass recorded (no annotator_id, pass number, start/finish timestamps or tool_version); 15 of 15 transcribed values carry no bbox (e.g. rows[0].bbox, rows[1].bbox, rows[2].bbox, ...)
    C2 after  FAIL  no annotation pass recorded (no annotator_id, pass number, start/finish timestamps or tool_version); 15 of 15 transcribed values carry no bbox (e.g. rows[0].bbox, rows[1].bbox, rows[2].bbox, ...)

Transcript `docs/evidence/t691_c2_status.txt`. C2 fails on this record before and
after, for the same reason and with the same reason string. The ticket forbids an
annotation pass block, which is exactly the missing item C2 names. The second
clause is worth reading carefully: `check_c2` projects the record from
`groundTruthVotes` (fifteen values, no boxes) rather than from `rows`, so the
fourteen measured bboxes are not what it inspects. This ticket adds two audited
rows and moves C2 not at all.

### 5.4 The test the ticket names

    $ python3 -m unittest tests.test_c2_contract
    ..........
    ----------------------------------------------------------------------
    Ran 10 tests in 0.029s

    OK

Exit 0. Transcript `docs/evidence/t691_c2_contract_tests.txt`. The test reads the
published schema and `naijaocr_bench.admissibility` and builds its records
synthetically, so it does not consume `SENT3-13.json`; it proves the six-item C2
contract is intact, not that this record satisfies it.

One environment note, recorded because it changes what the command does: in this
session's `PATH` a bare `python3` resolves to a Hermes shim
(`/opt/hermes-agent/shared-tools/python-3.14.9.../bin/python3`) that has no PIL,
so the first attempt died at import with `ModuleNotFoundError: No module named
'PIL'` (saved as `t691_c2_contract_tests_before.txt`, then overwritten by the real
run; the failure text is reproduced here rather than hidden). The project's
interpreter is `/usr/bin/python3` 3.12.3, which is what `Makefile`'s `PYTHON ?=
python3` picks up on a normal login. The recorded run is
`PATH=/usr/bin:/bin python3 -m unittest tests.test_c2_contract`; the same suite
under `python3.12` gives the same ten passes (`t691_c2_contract_tests_py312.txt`).

### 5.5 Nothing else moved

Only `SENT3-13.json` was written (mtime 2026-12-11 20:48:44 local, 19:48:44Z,
17,570 B). Every other record predates it; the newest, `SENT3-12.json`, is
2026-12-09T20:19:21 local from T648. Unchanged and re-hashed after the write:

| File | sha256 |
|---|---|
| `labels/sentinel3/manifest.json` | `75ac609a39000a2ef0b0a195c67a60bdeeb910177eac66475bd25e33ad9ebc9d` |
| `labels/sentinel3/img/sheet_13.jpg` | `d9c44285c2e80f5ae55240cc36676e2e4f4ec31d6e7e54305d7ed822fdf1489c` |

No network request was made by any script in this ticket; all of them open local
files only.

## 6. Limitations and open questions

1. **The rows array is still partial and nothing in the file says so.** It holds
   positions 1-14 of 15. Its sum is 368, against the 372 the page reports and the
   `notes` narrative states; the 4-vote difference is arithmetic on the untouched
   `groundTruthVotes` block, and it belongs to position 15, which this ticket does
   not read. There is no `rows_complete: false` key, and the ticket forbids
   touching `notes`.
2. **C2 was failing before this ticket and still fails.** Adding rows cannot fix
   an absent `annotations` block, and the ticket rules one out. The record should
   not be used as an admissible label.
3. **The read was not blind.** `groundTruthVotes` was on screen when the record
   was opened to check the existing row set, as disclosed in section 2. Agreement
   with it is self-consistency. The masking, the windows and the boxes were
   derived from pixels and are unaffected; the values are the part that was not
   independently blinded.
4. **The party and S/N readings are visual only.** The printed letters and rules
   fall outside the blue mask, so nothing in this ticket measures them. A wrong
   party on the right row would agree with the wrong `groundTruthVotes` entry and
   look like agreement. SDP and YPP were read once, at 3x, in the same crop that
   shows their S/N cells.
5. **Both new values are zeros, so the two rows cannot discriminate a bad reader.**
   A reader that answered 0 to every cell would pass this pair. What the ticket
   does show is the shape argument: one counter per glyph, filling the interior,
   plus the words cell spelling ZERO. The falsifiable part of this ticket is the
   box geometry, not the arithmetic.
6. **One reader.** `double_annotated` is not a key on this record and no pass
   block exists, so this is a single read by one person.
7. **No rotation was applied.** The page is slightly tilted; the boxes are
   axis-aligned extents in image coordinates, which is what a bounding box means
   here, but they are wider and taller than a tilted glyph's own footprint.
8. **The words cells have four components for a four-letter word, with an
   uneven width split** (row 13: 112, 59, 59, 59 px; row 14: 103, 73, 74, 56 px by
   the probe's x extents). The wide first component may carry two letters where
   they touch; the note records the measured extents and does not claim a
   one-component-per-letter split.
9. **`records_manifest.json` was not regenerated.** It is a generated bundle and
   every earlier row ticket in this sequence left it alone for the same reason;
   any bundle-based CLI run will not see these rows.

## 7. Artifacts

| Item | Path or hash |
|---|---|
| This document | `docs/evidence/sent13_rows_13_14.md` |
| Updated record | `labels/sentinel3/records/SENT3-13.json`, 17,570 B, `ca51e71db3da964666997d87c0a6d6d53a86579eebedf89d099207f76e7601ce` |
| Record before | `~/.hermes/cache/scratch/t691/SENT3-13.before.json`, 15,614 B, `a06382601a52751c9fb083fa3e1e3aaf6239ae1af9165011ba0ef0b9a72da8c8` |
| Rows 13-14 block | `~/.hermes/cache/scratch/t691/rows_13_14.json`, 1,931 B, `4e459d12423ea51cf8942057cb0d9b9b0ad38b47a1aa52506c1c67317db5c4dd` |
| Read record | `~/.hermes/cache/scratch/t691/reads_t691.json`, 951 B, `d89322745bbab2171d322156dbc36de3e709393bcd185be15c97f70ea67e2ac8` |
| Measured boxes | `~/.hermes/cache/scratch/t691/measured_boxes.json`, 82 B, `ef602f241e2933436fef5f85bd09fc40bd99182b74a0c2204fdd91681240dfe0` |
| Write script and transcript | `docs/evidence/t691_write_rows.py`, `t691_write_rows.txt` |
| Box measurement and output | `docs/evidence/t691_measure_boxes.py`, `t691_measure_boxes.txt` |
| Band and column probe | `docs/evidence/t691_band_probe.py`, `t691_band_probe.txt` |
| Crops | `docs/evidence/t691_crops.py`, `t691_crops.txt` |
| ASCII render | `docs/evidence/t691_ascii.py`, `t691_ascii.txt` |
| Independent re-measure | `docs/evidence/t691_remeasure.py`, `t691_remeasure.txt` |
| Record checks | `docs/evidence/t691_checks.py`, `t691_checks.txt` |
| C2 status before/after | `docs/evidence/t691_c2_status.txt` |
| C2 contract tests | `docs/evidence/t691_c2_contract_tests.txt` |
| QC overlay, rows 13-14 | `docs/evidence/t691_qc_rows_13_14.jpg`, 300,030 B, `62bea908d90baf8215fde0f1148cb80283310752e1a3989e9d08628ef7e5c740` |
| QC overlay, full page | `docs/evidence/t691_qc_rows_13_14_full.jpg`, 584,125 B, `40e601286b1d6266ee9e6a64cbf0f87c57cf35e3252f04f58a2c71b60b527fc2` |
| Read crops | `~/.hermes/cache/scratch/t691/` (`fig_r13.png`, `fig_r14.png`, `words_r13.png`, `words_r14.png`, `row_r13.png`, `row_r14.png`, `party_sn_13_14.png`, `band_r13_r14.png`) |

## 8. What remains

1. Position 15 sits on the band at `y 3078-3170`, the last data row on this sheet;
   the probe (`t691_band_probe.txt`) already shows three figure components on that
   band at `x 978-1035`, `x 1040-1114` and `x 1128-1206`, so it is not a single
   glyph and would need its own read.
2. The record needs position 15 before its `rows` sum can be compared with the 372
   the `notes` narrative states.
3. The pass block is still missing and is the only structural thing C2 asks for
   beyond the row boxes.