# T628: sheet_08 rows 7-8 appended to the C2 per-row field set

Ticket T628. Date 2026-12-09 (UTC). Author: Pierce Anda.
Repo: `/home/pierce/work/naijaocr-bench`.
Scope: read positions 7 and 8 of `labels/sentinel3/img/sheet_08.jpg` (APGA, APM) and
append them to `labels/sentinel3/records/SENT3-08.json` with the T578 per-row field
set (position, party, votes, state, bbox, ink, note). Rows 1-6 were left exactly as
T603 (1-4) and T627 (5-6) wrote them. `groundTruthVotes` untouched, no annotation pass
block, no other sheet, no network request. Proof required:
`python3 -m unittest tests.test_c2_contract` still passes.

## 1. Result

Two rows were read from the page and appended. The record now carries eight `rows`,
positions 1 to 8, each boxed. It still has **no** `annotations` block, because the
ticket withheld the pass block.

| Position | Party | Votes | State | Ink | bbox [x, y, w, h] | Ink fraction | Measured by |
|---:|---|---:|---|---|---|---:|---|
| 1 | A | 426 | PRESENT | hand | 838, 1624, 183, 93 | 0.092 | T603 |
| 2 | AA | 5 | PRESENT | hand | 878, 1757, 61, 72 | 0.191 | T603 |
| 3 | AAC | 0 | PRESENT | hand | 920, 1861, 57, 70 | 0.204 | T603 |
| 4 | ADC | 5 | PRESENT | hand | 921, 1968, 60, 60 | 0.185 | T603 |
| 5 | ADP | 1 | PRESENT | hand | 899, 2093, 12, 60 | 0.385 | T627 |
| 6 | APC | 42 | PRESENT | hand | 925, 2187, 137, 84 | 0.120 | T627 |
| **7** | **APGA** | **1** | **PRESENT** | **hand** | **943, 2312, 14, 73** | **0.369** | **T628** |
| **8** | **APM** | **0** | **PRESENT** | **hand** | **938, 2421, 75, 77** | **0.119** | **T628** |

Rows 1-6 are byte-identical after this write, proved in section 5. The record grew
from 5,799 B to 8,529 B. Its sha256 changed from
`2a592527631fcd78a5489a997b5e53c4f7a4e243512ef96d769b59e60a866ec3` to
`bd2cd1c7e24a40b39c70ac89d8df0e5fa4e0470f25b6ac27455bdeae4469bacc`.

The test the ticket names passes, after the write:

    python3 -m unittest tests.test_c2_contract
    ..........
    ----------------------------------------------------------------------
    Ran 10 tests in 0.035s

    OK

Exit 0. Transcript: `docs/evidence/t628_c2_contract_tests.txt`. It was also run
before the write with the same ten tests and the same `OK` (scratch:
`~/.hermes/cache/scratch/t628/c2_before.txt`), so this green run is not produced by
this change.

**The C2 verdict on this record did not change, and that is the honest headline.**
`check_c2` returns FAIL before and after. The reason is not the rows: it is the
missing pass block, plus the `label_view` projection T578, T603 and T627 documented.
Eight rows are on disk and boxed, and C2 cannot see any of them until a pass exists.

One consequence worth stating plainly: with positions 1-8 transcribed, the eight
votes now sum to **480**, which equals both `groundTruthVotes` and the printed total
valid. The remaining seven parties (APP, BP, NNPP, PRP, SDP, YPP, ZLP) all read 0 in
the manifest, so the sheet's arithmetic is now fully accounted for by eight of the
fifteen rows. That is an arithmetic fact about the page, not a licence to leave
positions 9-15 unannotated: the manifest's zeros are not a reading of those cells.

## 2. The two record blocks, as written

Extracted from the record, not retyped: `docs/evidence/t628_rows_7_8.json` (2,040 B,
sha256 `da55062277cae3fd4f1be38e9f61b394d5591f41a8e5e8b113cb4fb990bdcf64`).

```json
[
 {
  "bbox": [943, 2312, 14, 73],
  "ink": "hand",
  "note": "IN FIGURES a single 1 with a dash at each side, no leading zero: one stem leaning right over 14 px, from x 944 at the head (y 2312) to x 954 at the foot (y 2384), 73 px tall, 2 px thick at the head, 6 to 7 px at mid-height, 2 px at the foot, with no top bar and no base serif, so it reads 1 and not 7. IN WORDS 'ONE' in block capitals, with a pen dash before and after it. The leading dash runs x 767-938 and the trailing dash x 963-1156, both outside the bbox; the leading dash rises into the row band at y 2348-2352 and stops 4 empty columns (x 939-942) short of the stem, so the box starts at x 943 and not at the window edge. Written figure, not a blank.",
  "party": "APGA",
  "position": 7,
  "state": "PRESENT",
  "votes": 1
 },
 {
  "bbox": [938, 2421, 75, 77],
  "ink": "hand",
  "note": "IN FIGURES a written 0: one wide loop, 75 px by 77 px at its measured extent (x 938-1012, y 2421-2497), drawn from a thick top bar (x 966-990, y 2421-2425) down a left arc and round a base arc (y 2494-2497). The right edge is written light and survives the colour threshold only in fragments: x 989-991 (y 2425), x 1000-1001 (y 2433-2435), a continuous run x 1005-1009 (y 2444-2477), then x 996-1001 (y 2485-2493) into the base. At this threshold the loop does not close, so the enclosed background count is 1 rather than a true hole: it breaks at the top right (7 rows, y 2426-2432, between x 991 and x 1000), at the right (7 rows, y 2478-2484) and at the top left (3 empty columns, x 963-965, between the bar at x 966 and the arc at x 962). At 8x it reads as a closed oval, which is why it is a 0 and not a 6 or a broken mark. IN WORDS 'Zero' in cursive, with a pen dash before and after. A transcribed written zero, so PRESENT with votes 0; an empty cell would be UNREAD. The leading dash ends at x 931 and the trailing dash starts at x 1020, both outside the bbox.",
  "party": "APM",
  "position": 8,
  "state": "PRESENT",
  "votes": 0
 }
]
```

The sentence appended to `notes`, verbatim:

> T628 appended positions 7-8 (APGA 1, APM a written 0) from the same JPEG with the
> same field set and the same measured-box method, leaving the T603 rows 1-4 and the
> T627 rows 5-6 byte-equal. Both figures are on the page and both word cells are
> filled ('ONE', 'Zero'). The APM cell carries a written zero, not a blank, so it is
> PRESENT with votes 0; an empty cell would be UNREAD. Positions 9-15 are still
> unannotated and no pass block was written because the ticket withheld it, so C2
> stays FAIL on this record: the eight rows are transcribed and boxed, and the pass
> block is what is missing. groundTruthVotes was not touched and was compared only
> after the write.

## 3. How the two rows were read

The image was opened from disk: 3,072 x 4,096 RGB, 3,718,473 B, sha256
`58e2d6d6da95c1015ea17b5291e5c264f6cabb95451e764f3d70dbf22f519da8`, the same file
T603 and T627 read. The row bands came from the ink, not from the manifest. An ink row
profile over x 830-1135 (`docs/evidence/t628_band_probe.txt`) returns band
y 2312-2384 for row 7, y 2421-2497 for row 8, and the next band at y 2531-2606 for
row 9, with row 6 above at y 2187-2270. The row-start pitch is 125, 109 and
110 px across those four bands.

The party acronyms are printed in black, so the blue mask cannot see them. They were
read from a 4x crop of the printed party column (x 400-730, y 2300-2530), which shows
two acronym rows and no partial row at either edge: the upper reads **APGA**, the
lower **APM**. That is also the ballot order the manifest keeps for id 8, and the
printed order is what the position numbers follow here.

| Position | Party | IN FIGURES | IN WORDS | Record |
|---:|---|---|---|---:|
| 7 | APGA | one leaning stem, no top bar, no base serif, a dash at each side | "ONE", block capitals | 1 |
| 8 | APM | one wide open loop, closed at 8x, a dash at each side | "Zero", cursive | 0 |

Both cells were read three times on separate crops:

- **Pass 1**, 3x crop of the whole figures column for the two rows (x 740-1200,
  y 2290-2520): `1` and a loop read as `0`.
- **Pass 2**, cold, one crop per row at 8x: `1` and `0`. This pass was asked directly
  whether the first mark could be a `7` (no top bar, so no) and whether the loop could
  be a `4` or a `6` (no stem, no crossbar, no upper tail, so no).
- **Pass 3**, 6x crops with the measured box drawn (`qc_zoom_r7.png`, `qc_zoom_r8.png`
  in the scratch dir): `1` and `0`, with the loop confirmed to stay inside the red box
  and the printed dashes confirmed outside it.

The word cells were read at 4x. Row 7 reads `ONE` in block capitals, with a pen dash
before and after the word. Row 8 reads `Zero` in cursive, capital Z then `ero`, also
between pen dashes.

**Disclosure.** The digits and words were read through this host's vision tool on
local crops, as they were for T520, T524, T548, T565, T578, T582, T603 and T627. No
OCR package ran, no bench model was invoked and no network request was made. **The
read was not blind:** I read `SENT3-08.json` first, so its `groundTruthVotes` was
visible before I opened the image. The values on disk came from the crops and the
agreement was computed after the write, but agreement on two rows is not independent
corroboration.

The one ambiguity that survives is in row 8 and it is a threshold artefact, not a
reading. The loop's right edge was written with light pressure: the mask sees it only
as fragments, and the flood fill finds one enclosed background pixel where a closed
loop would give a real hole. At 8x the same ink reads as a closed oval with an
overlap at the upper left. Both facts are in the note. A reader who insists on
topological closure at this threshold would call the cell a broken mark; the row
would then be UNREAD rather than 0. I ruled it a written 0 because the geometry is a
loop, the word cell says `Zero`, and the fragments lie exactly on the loop's path.

## 4. How the two boxes were measured

Every box is an ink extent computed from pixels:

- mask: `(B-R) > 12`, `(B-G) > 8`, luminance < 185, the T508 to T627 parameter set,
  unchanged, still separating the blue ink on this dim page (overall mask fraction
  0.0561, median luminance 184);
- a fixed window per row that holds the figure and excludes the flanking dashes;
- the box is the union extent of the mask inside that window.

Windows: row 7 x 940-961, y 2304-2391; row 8 x 933-1017, y 2413-2501.

The windows were fixed from the ink in two steps. First the column structure of the
mask in x 640-1200 was printed (`t628_band_probe.txt`). In row 7 the leading dash runs
x 767-938, the figure is one component at x 943-956 and the trailing dash x 963-1156.
In row 8 the leading dash ends at x 931, the loop's left arc and top bar run x 938-1001,
its light right edge continues to x 1012, and the trailing dash starts at x 1020.
Second, each window was set one clear column beyond the figure, so the leading dash in
row 7 (which rises into the row band at y 2348-2352) is outside the window and the
trailing dash in row 8 is outside as well.

Each window reports its margin to the box and the ink in the row and column just
outside the box: 0 on all four sides of both rows, so no window edge bound the figure.
Rerunning `docs/evidence/t628_measure_boxes.py` reproduces both boxes exactly.
`docs/evidence/t628_qc_rows_7_8.jpg` draws the windows and the boxes on the page at 3x.

Two notes on the boxes:

- **Row 7's ink fraction is 0.369**, second only to row 5's 0.385, because the box
  holds one narrow stem. A tight box round a single stroke is dense by construction.
- **Row 8's box is the second widest (75 px)** after row 6's 137 px, because it spans
  a wide loop. Its width is set by the light right-edge fragments at x 1008-1012; if
  those are excluded it would be 64 px wide. The record includes them and says so.

## 5. Verification

`python3 -m unittest tests.test_c2_contract`: **10 tests, OK, exit 0**
(`docs/evidence/t628_c2_contract_tests.txt`). The same test passed before the write.
That test builds its records synthetically, so it proves the C2 contract is intact; it
does not prove that `sheet_08` satisfies C2.

Rows 1-6 byte-equality. The six row objects were brace-matched out of the raw JSON
text of the before-copy and of the record on disk and compared as bytes, without
re-serialising either:

    row 1 A     453 B  sha256 before 8fc2ed0d4831  after 8fc2ed0d4831  IDENTICAL
    row 2 AA    366 B  sha256 before 3404e2149864  after 3404e2149864  IDENTICAL
    row 3 AAC   573 B  sha256 before 5513ee29484c  after 5513ee29484c  IDENTICAL
    row 4 ADC   447 B  sha256 before 5b7e4024c308  after 5b7e4024c308  IDENTICAL
    row 5 ADP   484 B  sha256 before d71434e6e7aa  after d71434e6e7aa  IDENTICAL
    row 6 APC   803 B  sha256 before d4dde49aed64  after d4dde49aed64  IDENTICAL
    BYTE_EQUAL_ROWS_1_6 True

Byte equality of rows 1-6 is also asserted inside the write script itself, before it
returns (`t628_write_rows.py`, exit 0). Row order is `[1, 2, 3, 4, 5, 6, 7, 8]`. The
key set is the before set plus `rows`. `notes` is the old text as a prefix.
`groundTruthVotes` equals the before-copy and the `annotations` key is absent.

Record-level checks, `docs/evidence/t628_checks.py`, output
`docs/evidence/t628_checks.txt`, exit 0:

    before T628            rows in record  6   rows C2 judges 15   boxed 0 of 15
                           C2 FAIL  no annotation pass recorded ...; 15 of 15 transcribed values carry no bbox
                           C3 FAIL  schema-invalid: 43 error(s); 8 of 11 required blocks absent

    after T628             rows in record  8   rows C2 judges 15   boxed 0 of 15
                           C2 FAIL  no annotation pass recorded ...; 15 of 15 transcribed values carry no bbox
                           C3 FAIL  schema-invalid: 43 error(s); 8 of 11 required blocks absent

    after + pass (memory)  rows in record  8   rows C2 judges  8   boxed 8 of 8
                           C2 PASS  human transcription evidenced: 1 complete annotation pass(es) (pierce pass 1); 8 of 8 transcribed values carry a bbox
                           C3 FAIL  schema-invalid: 10 error(s); 9 of 11 required blocks absent

    probe minus APGA bbox  rows in record  8   rows C2 judges  8   boxed 7 of 8
                           C2 FAIL  1 of 8 transcribed values carry no bbox (e.g. rows[6].bbox)

    STRUCT OK  rows=8  A/AA/AAC/ADC/ADP/APC/APGA/APM  426/5/0/5/1/42/1/0  all PRESENT, ink hand,
               boxed in 3072x4096; no annotations key; groundTruthVotes equal; key set = before + rows;
               notes preserved as a prefix

    independent re-measure (own code, PIL pixel loop, same thresholds):
      row 1 A    bbox [838, 1624, 183, 93]  tight [838, 1624, 183, 93]  EXACT  ink 1571  frac 0.092  ring ink 0
      row 2 AA   bbox [878, 1757,  61, 72]  tight [878, 1757,  61, 72]  EXACT  ink  839  frac 0.191  ring ink 0
      row 3 AAC  bbox [920, 1861,  57, 70]  tight [920, 1861,  57, 70]  EXACT  ink  815  frac 0.204  ring ink 7  (T603 box)
      row 4 ADC  bbox [921, 1968,  60, 60]  tight [921, 1968,  60, 60]  EXACT  ink  667  frac 0.185  ring ink 4  (T603 box)
      row 5 ADP  bbox [899, 2093,  12, 60]  tight [899, 2093,  12, 60]  EXACT  ink  277  frac 0.385  ring ink 0
      row 6 APC  bbox [925, 2187, 137, 84]  tight [925, 2187, 137, 84]  EXACT  ink 1386  frac 0.120  ring ink 0
      row 7 APGA bbox [943, 2312,  14, 73]  tight [943, 2312,  14, 73]  EXACT  ink  377  frac 0.369  ring ink 0
      row 8 APM  bbox [938, 2421,  75, 77]  tight [938, 2421,  75, 77]  EXACT  ink  686  frac 0.119  ring ink 0

The re-measure is deliberately separate code, a per-pixel loop on PIL with no numpy and
no reuse of the measurement script. It returns all eight boxes exactly, so none is
padded. For the two rows this ticket wrote it also scans the 1 px ring just outside the
box and asserts it holds no ink, so neither box is clipped either.

**A pre-existing finding, reported and not repaired.** The same ring scan finds ink
just outside two of the T603 boxes: 7 px in column x 919 (y 1892-1898) immediately
left of the AAC box, and 4 px round the ADC box (the detached pen speck T603
deliberately excluded, below the bowl). The AAC pixels are the loop's own faint left
fringe at values of B-R 16 to 22, so that box may be 1 px narrow on the left. Rows 1-6
were byte-equal by instruction, so the boxes were not changed; the flag belongs to
whoever next touches the T603 rows.

Manifest cross-check, computed after the write and not used as a source: all eight
recorded votes equal `labels/sentinel3/manifest.json` id 8, and `groundTruthVotes` in
the record is identical to the manifest row.

The write script opens with two guards, that the record on disk still equals the
before-copy and that no `annotations` key exists, re-checks rows 1-6 against the
expected party list before writing, and writes through a temporary file and
`os.replace`, so no partial record can remain. It refuses a second run.

No other file under `labels/` changed. `manifest.json` is still sha256
`75ac609a39000a2ef0b0a195c67a60bdeeb910177eac66475bd25e33ad9ebc9d`, `SENT3-05.json`
still `40791e6e3886537c8dcb39cbc52547c7e61c471ea29aa0a9883fdf6181aafa1e` and
`SENT3-07.json` still `843adced032a05164c05e5fbca697fdf42a37f4c304594daa67022e0f15c4e46`,
the same values T627 recorded. No network request was made: every read is a local crop
of the local JPEG.

## 6. Limitations and open questions

1. **C2 still fails on sheet_08, by instruction.** Eight rows are transcribed and
   boxed, and no pass block exists, so C2 sees none of them. The next ticket closes it.
2. **The view projection still hides the rows.** Fourth sheet in a row where boxed rows
   are invisible to the CLI, because `label_view()` prefers a projection of
   `groundTruthVotes` when no label key is present. The memory probe shows the same
   record scoring 8 of 8 boxed and PASS once a pass exists. Not fixed here: it changes
   checker behaviour and is outside this ticket.
3. **The read was not blind.** `groundTruthVotes` was visible before the image was
   opened. Both values agree with it and that agreement is weak evidence.
4. **One reader, not double-annotated.** The three passes are the same reader on fresh
   crops. No second annotator exists for this sheet.
5. **Row 8's loop is not closed at threshold.** The enclosed-background count is 1, and
   a stricter reading of the mask would call the cell a broken mark and force UNREAD.
   The ruling rests on the 8x appearance, the word cell and the fragments lying on the
   loop's path. This is the one place where a reviewer could reasonably disagree.
6. **The APGA box is 14 px wide.** A single stem is a thin thing to box; the value is
   not in doubt (`ONE` in the word cell, no top bar) but the box is an interpretation
   of what counts as a figure rather than a rendition of a glyph.
7. **Rows 3 and 4 carry ink 1 px outside their boxes**, as section 5 records. Not this
   ticket's rows, not changed.
8. **The pass would be partial even when written.** Positions 9-15 are not in `rows[]`,
   so C3 cannot pass. Their manifest values are all 0, but that is not a reading.

## 7. Artifacts

| Item | Path or hash |
|---|---|
| Updated record | `labels/sentinel3/records/SENT3-08.json`, 8,529 B, `bd2cd1c7...69bacc` |
| Record before | `~/.hermes/cache/scratch/t628/SENT3-08.before.json`, 5,799 B, `2a592527...a866ec3` |
| Rows block | `docs/evidence/t628_rows_7_8.json`, 2,040 B, `da550622...90bdcf64` |
| Write script (and transcript) | `docs/evidence/t628_write_rows.py`, `docs/evidence/t628_write_rows.txt` |
| Box measurement (and output) | `docs/evidence/t628_measure_boxes.py`, `docs/evidence/t628_measure_boxes.txt` |
| Band and column probe | `docs/evidence/t628_band_probe.py`, `docs/evidence/t628_band_probe.txt` |
| ASCII ink map | `docs/evidence/t628_ascii.py`, `docs/evidence/t628_ascii.txt` |
| Per-scanline runs | `docs/evidence/t628_runs.py`, `docs/evidence/t628_runs.txt` |
| Crop builder | `docs/evidence/t628_crops.py`, `docs/evidence/t628_crops.txt` |
| QC overlay | `docs/evidence/t628_qc_rows_7_8.jpg`, 124,962 B |
| Record checks | `docs/evidence/t628_checks.py`, `docs/evidence/t628_checks.txt` |
| C2 contract tests | `docs/evidence/t628_c2_contract_tests.txt` |
| Read crops and zoom QC | `~/.hermes/cache/scratch/t628/` (`party_rows7_8.png`, `fig_rows7_8.png`, `r7_fig_8x.png`, `r8_fig_8x.png`, `r7_words_4x.png`, `r8_words_4x.png`, `qc_zoom_r7.png`, `qc_zoom_r8.png`) |
