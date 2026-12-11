# T637: sheet_08 rows 11-12 appended to the C2 per-row field set

Ticket T637. Date 2026-12-09 (UTC). Author: Pierce Anda.
Repo: `/home/pierce/work/naijaocr-bench`.
Scope: read positions 11 and 12 of `labels/sentinel3/img/sheet_08.jpg` (NNPP, PRP) and
append them to `labels/sentinel3/records/SENT3-08.json` with the T578 per-row field
set (position, party, votes, state, bbox, ink, note). Rows 1-10 were left exactly as
T603 (1-4), T627 (5-6), T628 (7-8) and T635 (9-10) wrote them. `groundTruthVotes`
untouched, no annotation pass block, no other sheet, no network request. Proof
required: `python3 -m unittest tests.test_c2_contract` still passes.

## 1. Result

Two rows were read from the page and appended. The record now carries twelve `rows`,
positions 1 to 12, each boxed. It still has **no** `annotations` block, because the
ticket withheld the pass block.

| Position | Party | Votes | State | Ink | bbox [x, y, w, h] | Ink fraction | Measured by |
|---:|---|---:|---|---|---|---:|---|
| 1 | A | 426 | PRESENT | hand | 838, 1624, 183, 93 | 0.092 | T603 |
| 2 | AA | 5 | PRESENT | hand | 878, 1757, 61, 72 | 0.191 | T603 |
| 3 | AAC | 0 | PRESENT | hand | 920, 1861, 57, 70 | 0.204 | T603 |
| 4 | ADC | 5 | PRESENT | hand | 921, 1968, 60, 60 | 0.185 | T603 |
| 5 | ADP | 1 | PRESENT | hand | 899, 2093, 12, 60 | 0.385 | T627 |
| 6 | APC | 42 | PRESENT | hand | 925, 2187, 137, 84 | 0.120 | T627 |
| 7 | APGA | 1 | PRESENT | hand | 943, 2312, 14, 73 | 0.369 | T628 |
| 8 | APM | 0 | PRESENT | hand | 938, 2421, 75, 77 | 0.119 | T628 |
| 9 | APP | 0 | PRESENT | hand | 944, 2522, 57, 85 | 0.120 | T635 |
| 10 | BP | 0 | PRESENT | hand | 941, 2645, 74, 80 | 0.112 | T635 |
| **11** | **NNPP** | **0** | **PRESENT** | **hand** | **958, 2765, 82, 87** | **0.169** | **T637** |
| **12** | **PRP** | **0** | **PRESENT** | **hand** | **962, 2891, 85, 80** | **0.157** | **T637** |

Rows 1-10 are byte-identical after this write, proved in section 5. The record grew
from 11,161 B to 13,977 B. Its sha256 changed from
`f7525bd657dcc01caa60bc6de906838ecbde93c35bab874f459b287d37aa4af5` to
`e5ecca46c3ca00e671370868d1136f16e37e0ab66bff410a687eb6c99e827eac`.

The first written version (`03df8d1b...e98b8c`, 13,964 B) recorded row 11's word cell
as `'ZERO'` in block capitals. A tighter 8x crop read it as `Zero` in cursive, capital
Z then lowercase ero, and that is what both word cells say. The note text was
corrected, the record re-serialised with the same settings, and the sha256 above is
the value on disk. The pre-fix copy is kept at
`~/.hermes/cache/scratch/t637/SENT3-08.pre-fix.json`. Rows 1-10 were re-checked
byte-equal against the before-copy after the correction, and the contract test and the
record checks were rerun on the corrected file.

The test the ticket names passes, after the write:

    python3 -m unittest tests.test_c2_contract
    ..........
    ----------------------------------------------------------------------
    Ran 10 tests in 0.027s

    OK

Exit 0. Transcript: `docs/evidence/t637_c2_contract_tests.txt`. The test reads only
the published schema and `naijaocr_bench.admissibility`, and it builds its records
synthetically (`tests/test_c2_contract.py`, `complete_record()`), so it does not
consume `SENT3-08.json` and this run is not evidence that sheet_08 satisfies C2. The
verbose run of the same ten tests (recorded in the same transcript) is also `OK`.

**The C2 verdict on this record did not change, and that is the honest headline.**
`check_c2` returns FAIL before and after. The reason is not the rows: it is the
missing pass block, plus the `label_view` projection T578, T603, T627, T628 and T635
documented. Twelve rows are on disk and boxed, and C2 cannot see any of them until a
pass exists.

Two consequences worth stating plainly.

- With positions 1-12 transcribed, the twelve votes still sum to **480**, which equals
  `groundTruthVotes` and the printed total valid. Nothing was added to the sum by
  this ticket, because both new rows read 0. That is an arithmetic fact about the
  page, not evidence that positions 13-15 are empty.
- Row 12 is the first row on this sheet whose right ring carries ink, 8 px. Section 4
  gives the reason: its trailing dash crosses the loop's right arc, so a rectangle
  that holds the arc necessarily holds that dash.

## 2. The two record blocks, as written

Extracted from the record, not retyped: `docs/evidence/t637_rows_11_12.json`
(2,127 B, sha256 `5cc76a6baeaa75a2c6ad59d9b71df2424094a0ccbe632cbfbebb6683efaf128d`).

```json
[
 {
  "bbox": [958, 2765, 82, 87],
  "ink": "hand",
  "note": "IN FIGURES a written 0: a closed loop, x 958-1039, y 2765-2851. Top bar y 2765-2768 across x 990-1011, widening into shoulders that reach x 973 on the left and x 1017 on the right at y 2773-2774. Left arc down the x 958-971 columns from y 2780 to y 2825 (x 958 at y 2790-2805); right arc, the x 1028-1039 columns from y 2788 to y 2846 (x 1039 at y 2816-2817); base arc x 973-1026 at y 2841-2851, closing the loop at y 2846-2851. The leading dash climbs from x 804, y 2862 to x 966, y 2826 and touches the left arc at y 2828-2829 in columns the arc already occupies; its tip also reaches x 958 at y 2826-2830, where the arc has pulled away to x 963-971, so that one column of dash ink sits inside the rectangle. It cannot be cut without clipping the arc. The trailing dash runs x 1048-1177 at y 2801-2825, clear of the right arc's x 1039. IN WORDS 'Zero' in cursive, capital Z then ero, between pen dashes. A transcribed written zero, so PRESENT with votes 0; an empty cell would be UNREAD.",
  "party": "NNPP",
  "position": 11,
  "state": "PRESENT",
  "votes": 0
 },
 {
  "bbox": [962, 2891, 85, 80],
  "ink": "hand",
  "note": "IN FIGURES a written 0: a closed loop, x 962-1046, y 2891-2970. Top of the loop y 2891-2895 across x 998-1026; left arc down to x 962 at y 2934-2935; right arc, the x 1028-1046 columns from y 2896 to y 2945 (x 1046 at y 2937-2945); base arc x 979-1024 at y 2966, closing at y 2967 (x 981-1020). The leading dash runs up from x 814, y 2979 to x 940, y 2950 and stops clear of the left arc's x 962. The trailing dash descends leftward from x 1183, y 2923 to x 1038, y 2951 and crosses the right arc at y 2937-2943: dash pixels at x 1040-1046, y 2937-2951 therefore fall inside the rectangle, because the window has to reach x 1046 to hold the arc. That is the one merge this box cannot avoid. IN WORDS 'Zero' in cursive, between pen dashes. A transcribed written zero, so PRESENT with votes 0; an empty cell would be UNREAD.",
  "party": "PRP",
  "position": 12,
  "state": "PRESENT",
  "votes": 0
 }
]
```

The sentence appended to `notes`, verbatim:

> T637 appended positions 11-12 (NNPP a written 0, PRP a written 0) from the same JPEG
> with the same field set and the same measured-box method, leaving the T603 rows 1-4,
> the T627 rows 5-6, the T628 rows 7-8 and the T635 rows 9-10 byte-equal. Both figures
> are on the page and both word cells are filled ('Zero', 'Zero'). The party cells read
> NNPP and PRP on the printed column. Positions 13-15 are still unannotated and no pass
> block was written because the ticket withheld it, so C2 stays FAIL on this record:
> the twelve rows are transcribed and boxed, and the pass block is what is missing.
> groundTruthVotes was not touched and was compared only after the write.

## 3. How the two rows were read

The image was opened from disk: 3,072 x 4,096 RGB, 3,718,473 B, sha256
`58e2d6d6da95c1015ea17b5291e5c264f6cabb95451e764f3d70dbf22f519da8`, the same file
T603, T627, T628 and T635 read. The row bands came from the ink, not from the
manifest. An ink row profile over x 830-1135 and y 2700-3300
(`docs/evidence/t637_band_probe.txt`) returns y 2765-2857 for row 11 and
y 2891-2979 for row 12, after row 10's tail at y 2700-2729. That is a row-start pitch
of 120 px from row 10 to 11 and 126 px from 11 to 12, in line with the 101-123 px
pitch of the rows above.

The party acronyms are printed in black, so the blue mask cannot see them. They were
read from 3x crops of the printed party column (`row11_party.png` covers
x 240-800, y 2740-2890; `row12_party.png` x 240-800, y 2870-3010): the upper reads
**NNPP**, the lower **PRP**. The printed order is what the position numbers follow
here, continuing the sequence that ended at BP as position 10.

| Position | Party | IN FIGURES | IN WORDS | Record |
|---:|---|---|---|---:|
| 11 | NNPP | one closed loop, dash at each side, left dash touching the loop at the lower left | "Zero", cursive | 0 |
| 12 | PRP | one closed loop, dash at each side, right dash crossing the loop's lower right | "Zero", cursive | 0 |

Both cells were read on separate crops:

- **Pass 1**, 5x per-row crop of the figures cell (x 740-1240, y 2735-2885 and
  y 2865-3015): one closed loop in each row, `0` and `0`. Asked explicitly whether
  either was two digits or a loop with a tail, the answer was no on both.
- **Pass 2**, cold, 10x crop of each loop (`r11_loop_10x.png`, `r12_loop_10x.png`),
  asked whether the mark could be a `7` (top bar plus descending stem) or a `6` (loop
  plus rising stem): no stem above or below either loop, so `0` and `0`.
- **Pass 3**, 6x whole-row crops including the printed party cell and the words cell,
  no leading instruction: NNPP with `0`, PRP with `0`, both words read `Nil` at that
  scale. The word cells were then re-cropped tight and read at 8x twice
  (`r11_word_8x.png`, `r11_word_8x_wide.png`, `r12_word_8x.png`): `Zero` in cursive,
  capital Z then lowercase e, r, o, followed by a trailing pen dash. The `Nil` reading
  is recorded here as a wide-crop misread; at 8x the letters are `Z-e-r-o` and the
  initial is a cursive capital, not block capitals.

**Disclosure.** The digits and words were read through this host's vision tool on
local crops, as they were for T520, T524, T548, T565, T578, T582, T603, T627, T628 and
T635. No OCR package ran, no bench model was invoked and no network request was made.
**The read was not blind:** `SENT3-08.json` was opened first, so its `groundTruthVotes`
was visible before the image was opened. The values on disk came from the crops and
the agreement was computed after the write, but agreement on two zero rows is weak
corroboration, because a reader expecting 0 is less likely to see a broken mark as a
digit.

The ambiguity that survives is a threshold artefact, not a reading, and it is smaller
than on rows 9-10. Both loops here survive the colour mask as closed curves: row 11
closes at y 2846-2851 (39 mask pixels across x 981-1019 at y 2846), row 12 at y 2967
(40 pixels across x 981-1020). A reader who insists on a clean enclosed background
count will still find the loops irregular, and the pen-lift at the upper left of row 11
is a spur, not a stem. I ruled both a written 0 because the geometry is a closed loop,
both word cells say Zero, and the manifest's zeros for these two rows are consistent
with the page — the last of those three being the weakest, since it was checked after
the read.

## 4. How the two boxes were measured

Every box is an ink extent computed from pixels:

- mask: `(B-R) > 12`, `(B-G) > 8`, luminance < 185, the T508 to T635 parameter set,
  unchanged, still separating the blue ink on this dim page (overall mask fraction
  0.0561, median luminance 184);
- a fixed window per row that holds the figure and excludes the flanking dashes;
- the box is the union extent of the mask inside that window.

Windows: row 11 x 958-1045, y 2758-2855; row 12 x 958-1046, y 2884-2974.

The windows were fixed from the ink in three steps. First the row profile located the
bands. Second, column runs were printed in slices through each band
(`t637_slices.txt`) and as an ASCII map (`t637_ascii.txt`), which separates the dash
from the arc row by row. Third, each window edge was set one clear column beyond the
figure where the page leaves a gap, and at the figure's own first column where the
dash touches the arc. The trailing dash of row 11 begins at x 1048, so the window can
stop at x 1045 and still hold the right arc's x 1039. The leading dash of row 12 ends
at x 940, so the window's left edge at x 958 is clear of it.

Margins and the clipping scan, from `docs/evidence/t637_measure_boxes.txt`:

- row 11: box margins L 0, R 6, T 7, B 4; ink just outside the box is 0 on right, top
  and bottom. The left margin is 0 because the window starts at the arc's own first
  column, x 958, where the leading dash's tip also arrives.
- row 12: box margins L 4, R 0, T 7, B 4; just outside the box 0 on left, top and
  bottom. The right margin is 0 because the window stops at x 1046, the arc's own last
  column, where the crossing dash is present as well.

Rerunning `docs/evidence/t637_measure_boxes.py` reproduces both boxes exactly.
`docs/evidence/t637_qc_rows_11_12.jpg` draws the windows and the boxes on the page at
3x; `t637_qc_rows_11_12_full.jpg` is the whole page at half scale with both boxes.

Two notes on the boxes, because both carry merged dash ink:

- **Row 11's left ring carries 5 px.** The leading dash climbs from x 804, y 2862 to
  x 966, y 2826. At y 2828-2829 it occupies x 941-965, which is where the left arc is,
  and its tip reaches x 958 at y 2826-2830 while the arc has pulled right to x 963-971.
  The box's left edge is the arc's genuine first column (x 958 at y 2790-2805), so the
  box is not padded; the ring ink is the dash arriving in the same column.
- **Row 12's right ring carries 8 px.** The trailing dash descends from x 1183, y 2923
  to x 1038, y 2951 and crosses the right arc at y 2937-2943. The arc reaches x 1045
  cleanly at y 2926-2931; x 1046 is reached only in the merge zone y 2937-2945, where
  arc and dash cannot be separated at this threshold. The box therefore takes the
  superset, width 85. The alternative, width 84 (`[962, 2891, 84, 80]`), sets its right
  edge on the arc's clean columns and moves those merged pixels into the ring; it is
  the same reading one pixel narrower, and neither box can exclude the dash ink that
  crosses the arc between x 1040 and x 1046 at y 2937-2951.

## 5. Verification

`python3 -m unittest tests.test_c2_contract`: **Ran 10 tests in 0.027s, OK, exit 0**
(`docs/evidence/t637_c2_contract_tests.txt`). That test builds its records
synthetically, so it proves the C2 contract is intact; it does not prove that
`sheet_08` satisfies C2. The record is not on its input path.

Rows 1-10 byte-equality. The ten row objects were brace-matched out of the raw JSON
text of the before-copy and of the record on disk and compared as bytes, without
re-serialising either:

    row  1 A     453 B  sha256 before 8fc2ed0d4831  after 8fc2ed0d4831  IDENTICAL
    row  2 AA    366 B  sha256 before 3404e2149864  after 3404e2149864  IDENTICAL
    row  3 AAC   573 B  sha256 before 5513ee29484c  after 5513ee29484c  IDENTICAL
    row  4 ADC   447 B  sha256 before 5b7e4024c308  after 5b7e4024c308  IDENTICAL
    row  5 ADP   484 B  sha256 before d71434e6e7aa  after d71434e6e7aa  IDENTICAL
    row  6 APC   803 B  sha256 before d4dde49aed64  after d4dde49aed64  IDENTICAL
    row  7 APGA  824 B  sha256 before a08d453f7689  after a08d453f7689  IDENTICAL
    row  8 APM  1233 B  sha256 before 30a5b067b66d  after 30a5b067b66d  IDENTICAL
    row  9 APP  1043 B  sha256 before dfd3aca771fd  after dfd3aca771fd  IDENTICAL
    row 10 BP   1000 B  sha256 before 28e1b9946536  after 28e1b9946536  IDENTICAL
    BYTE_EQUAL_ROWS_1_10 True

Byte equality is also asserted inside the write script itself, before it returns
(`t637_write_rows.py`, exit 0). Row order is `[1..12]`. The key set is unchanged.
`notes` is the old text as a prefix. `groundTruthVotes` equals the before-copy and the
`annotations` key is absent.

Record-level checks, `docs/evidence/t637_checks.py`, output
`docs/evidence/t637_checks.txt`, exit 0:

    before T637            rows in record 10   rows C2 judges 15   boxed 0 of 15
                           C2 FAIL  no annotation pass recorded ...; 15 of 15 transcribed values carry no bbox
                           C3 FAIL  schema-invalid: 43 error(s); 8 of 11 required blocks absent

    after T637             rows in record 12   rows C2 judges 15   boxed 0 of 15
                           C2 FAIL  no annotation pass recorded ...; 15 of 15 transcribed values carry no bbox
                           C3 FAIL  schema-invalid: 43 error(s); 8 of 11 required blocks absent

    after + pass (memory)  rows in record 12   rows C2 judges 12   boxed 12 of 12
                           C2 PASS  human transcription evidenced: 1 complete annotation pass(es) (pierce pass 1); 12 of 12 transcribed values carry a bbox
                           C3 FAIL  schema-invalid: 10 error(s); 9 of 11 required blocks absent

    probe minus NNPP bbox  rows in record 12   rows C2 judges 12   boxed 11 of 12
                           C2 FAIL  1 of 12 transcribed values carry no bbox (e.g. rows[10].bbox)

    STRUCT OK  rows=12  ...APP/BP/NNPP/PRP  0/0/0/0  all PRESENT, ink hand, boxed in 3072x4096;
               no annotations key; groundTruthVotes equal; key set unchanged; notes prefix kept

    independent re-measure (own code, PIL pixel loop, same thresholds):
      row 11 NNPP bbox [958, 2765, 82, 87]  tight [958, 2765, 82, 87]  EXACT  ink 1207  frac 0.169  ring L 5 R 0 T 0 B 0
      row 12 PRP  bbox [962, 2891, 85, 80]  tight [962, 2891, 85, 80]  EXACT  ink 1066  frac 0.157  ring L 0 R 8 T 0 B 0

The re-measure is deliberately separate code, a per-pixel loop on PIL with no numpy
and no reuse of the measurement script. It returns all twelve boxes exactly, so none is
padded. Right, top and bottom of row 11 are clean; left, top and bottom of row 12 are
clean. The ring scan also re-finds the two pre-existing T603 flags T628 reported, 7 px
left of the AAC box and 4 px round the ADC box, and the four left merges T635 recorded
(10 px row 9, 5 px row 10). Rows 1-10 were byte-equal by instruction, so those boxes
were not changed.

Manifest cross-check, computed after the write and not used as a source: all twelve
recorded votes equal `labels/sentinel3/manifest.json` id 8, `groundTruthVotes` in the
record is identical to the manifest row, and the twelve rows sum to 480, the manifest
total. Positions 13-15 (SDP, YPP, ZLP) are all 0 in the manifest and are still unread
cells on the page.

The write script opens with guards, that the record on disk still equals the
before-copy, that no `annotations` key exists, that rows 1-10 are the expected parties
in order and that positions 11-12 are absent, then writes through a temporary file and
`os.replace`. It refuses a second run.

No other file under `labels/` changed: `find labels -newermt` since the write names
`SENT3-08.json` only. `manifest.json` is still sha256
`75ac609a39000a2ef0b0a195c67a60bdeeb910177eac66475bd25e33ad9ebc9d`, `SENT3-05.json`
still `40791e6e3886537c8dcb39cbc52547c7e61c471ea29aa0a9883fdf6181aafa1e` and
`SENT3-07.json` still `843adced032a05164c05e5fbca697fdf42a37f4c304594daa67022e0f15c4e46`,
the same values T635 recorded. No network request was made.

## 6. Limitations and open questions

1. **C2 still fails on sheet_08, by instruction.** Twelve rows are transcribed and
   boxed, and no pass block exists, so C2 sees none of them. Only positions 13-15
   remain before a pass can be attempted.
2. **The view projection still hides the rows.** Sixth sheet in a row where boxed rows
   are invisible to the CLI, because `label_view()` prefers a projection of
   `groundTruthVotes` when no label key is present. The memory probe shows the same
   record scoring 12 of 12 boxed and PASS once a pass exists. Not fixed here: it
   changes checker behaviour and is outside this ticket.
3. **The read was not blind.** `groundTruthVotes` was visible before the image was
   opened. Both values agree with it and that agreement is weak evidence, weaker than
   usual here because both expected values are 0.
4. **One reader, not double-annotated.** The passes are the same reader on fresh
   crops. No second annotator exists for this sheet.
5. **The word cells were misread once.** A 6x whole-row crop read both as `Nil`; tight
   8x crops read `Zero` in cursive. The figures, not the words, decide the value, and
   both figures are closed loops. The `Zero` reading is recorded in the row notes.
6. **Row 12's trailing dash crosses the right arc.** The box therefore contains
   x 1040-1046, y 2937-2951 of that dash, and the right ring carries 8 px. A width-84
   box (`[962, 2891, 84, 80]`) would move the merged column into the ring but could not
   exclude the crossing ink. This is the first crossing rather than flanking merge on
   the sheet, and it is stated in the row note so a reviewer can recompute it.
7. **Row 11's left ring carries 5 px** because the leading dash's tip arrives in the
   arc's first column. The box is still the tight arc extent; the ring ink is the dash
   in the same column.
8. **The pass would be partial even when written.** Positions 13-15 are not in
   `rows[]`, so C3 cannot pass. Their manifest values are all 0, but that is not a
   reading of those cells.

## 7. Artifacts

| Item | Path or hash |
|---|---|
| Updated record | `labels/sentinel3/records/SENT3-08.json`, 13,977 B, `e5ecca46...9e827eac` |
| Record before | `~/.hermes/cache/scratch/t637/SENT3-08.before.json`, 11,161 B, `f7525bd6...37aa4af5` |
| Record after the first write, before the word-note fix | `~/.hermes/cache/scratch/t637/SENT3-08.pre-fix.json`, 13,964 B, `03df8d1b...e98b8c` |
| Rows block | `docs/evidence/t637_rows_11_12.json`, 2,127 B, `5cc76a6b...efaf128d` |
| Write script (and transcript) | `docs/evidence/t637_write_rows.py`, `docs/evidence/t637_write_rows.txt` |
| Box measurement (and output) | `docs/evidence/t637_measure_boxes.py`, `docs/evidence/t637_measure_boxes.txt` |
| Band and column probe | `docs/evidence/t637_band_probe.py`, `docs/evidence/t637_band_probe.txt` |
| Per-slice column runs | `docs/evidence/t637_slices.py`, `docs/evidence/t637_slices.txt` |
| ASCII ink map | `docs/evidence/t637_ascii.py`, `docs/evidence/t637_ascii.txt` |
| Crop builder | `docs/evidence/t637_crops.py`, `docs/evidence/t637_crops.txt` |
| QC overlay | `docs/evidence/t637_qc_rows_11_12.jpg`, 139,478 B; `docs/evidence/t637_qc_rows_11_12_full.jpg`, 526,137 B |
| Record checks | `docs/evidence/t637_checks.py`, `docs/evidence/t637_checks.txt` |
| C2 contract tests | `docs/evidence/t637_c2_contract_tests.txt` |
| Read crops and zoom QC | `~/.hermes/cache/scratch/t637/` (`row11_figures.png`, `row12_figures.png`, `row11_words.png`, `row12_words.png`, `row11_party.png`, `row12_party.png`, `r11_loop_10x.png`, `r12_loop_10x.png`, `r11_word_8x.png`, `r11_word_8x_wide.png`, `r12_word_8x.png`, `r11_row_6x.png`, `r12_row_6x.png`) |
