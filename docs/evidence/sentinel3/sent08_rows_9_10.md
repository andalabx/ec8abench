# T635: sheet_08 rows 9-10 appended to the C2 per-row field set

Ticket T635. Date 2026-12-09 (UTC). Author: Pierce Anda.
Repo: `/home/pierce/work/naijaocr-bench`.
Scope: read positions 9 and 10 of `labels/sentinel3/img/sheet_08.jpg` (APP, BP) and
append them to `labels/sentinel3/records/SENT3-08.json` with the T578 per-row field
set (position, party, votes, state, bbox, ink, note). Rows 1-8 were left exactly as
T603 (1-4), T627 (5-6) and T628 (7-8) wrote them. `groundTruthVotes` untouched, no
annotation pass block, no other sheet, no network request. Proof required:
`python3 -m unittest tests.test_c2_contract` still passes.

## 1. Result

Two rows were read from the page and appended. The record now carries ten `rows`,
positions 1 to 10, each boxed. It still has **no** `annotations` block, because the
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
| **9** | **APP** | **0** | **PRESENT** | **hand** | **944, 2522, 57, 85** | **0.120** | **T635** |
| **10** | **BP** | **0** | **PRESENT** | **hand** | **941, 2645, 74, 80** | **0.112** | **T635** |

Rows 1-8 are byte-identical after this write, proved in section 5. The record grew
from 8,529 B to 11,161 B. Its sha256 changed from
`bd2cd1c7e24a40b39c70ac89d8df0e5fa4e0470f25b6ac27455bdeae4469bacc` to
`f7525bd657dcc01caa60bc6de906838ecbde93c35bab874f459b287d37aa4af5`.

The write script's own transcript (`t635_write_rows.txt`) ends on sha256
`d71cf7ed3f331ff3691dad0d64453dbf4e95c8e186ed345a651fec7c645b88df`, because one
coordinate in row 10's note was wrong on the first pass: the top bar was written as
`x 971-1002` when the measured component is `x 971-1001`. The note on disk was
corrected by a one-token text edit, the record re-serialised nothing else, and the
sha256 above is the value after that correction. The pre-correction copy is kept at
`~/.hermes/cache/scratch/t635/SENT3-08.pre-fix.json`. Rows 1-8 were re-checked
byte-equal against the before-copy after the edit, and the contract test and the
record checks were rerun on the corrected file.

The test the ticket names passes, after the write:

    python3 -m unittest tests.test_c2_contract
    ..........
    ----------------------------------------------------------------------
    Ran 10 tests in 0.027s

    OK

Exit 0. Transcript: `docs/evidence/t635_c2_contract_tests.txt`. The test reads only
the published schema and `naijaocr_bench.admissibility`, and it builds its records
synthetically (`tests/test_c2_contract.py`, `complete_record()`), so it does not
consume `SENT3-08.json` and this run is not evidence that sheet_08 satisfies C2.
It was also run before the write in this session with the same ten tests and `OK`.
That earlier output was not captured to a file; the run after the write is the one
on disk.

**The C2 verdict on this record did not change, and that is the honest headline.**
`check_c2` returns FAIL before and after. The reason is not the rows: it is the
missing pass block, plus the `label_view` projection T578, T603, T627 and T628
documented. Ten rows are on disk and boxed, and C2 cannot see any of them until a
pass exists.

Two consequences worth stating plainly.

- With positions 1-10 transcribed, the ten votes still sum to **480**, which equals
  `groundTruthVotes` and the printed total valid. Nothing was added to the sum by
  this ticket, because both new rows read 0. That is an arithmetic fact about the
  page, not a licence to leave positions 11-15 unannotated: the manifest's zeros for
  NNPP, PRP, SDP, YPP and ZLP are not a reading of those cells.
- Row 9 is the first row on this sheet whose box is deliberately narrower than the
  full spread of its glyph. Section 4 gives the reason: its light right edge shares
  columns with the trailing dash, so a rectangle wide enough to hold the edge would
  also hold dash ink.

## 2. The two record blocks, as written

Extracted from the record, not retyped: `docs/evidence/t635_rows_9_10.json`
(2,026 B, sha256 `f1056e286b0a30f8a30576bd796647ce338d21fd4f26c5448b04cec6591761d1`).

```json
[
 {
  "bbox": [944, 2522, 57, 85],
  "ink": "hand",
  "note": "IN FIGURES a written 0: a closed loop drawn from a thin top bar (x 968-995, y 2522-2527) down a left arc (x 944-961, y 2531-2601) and round a base arc (x 962-999, y 2597-2606). Its right edge is written light and survives the colour threshold only as fragments at x 1007-1017 (y 2537-2578), so at this threshold the loop is open at the lower right and closes only by the pen overlap seen at 10x. IN WORDS 'Zero' in cursive, between pen dashes. A transcribed written zero, so PRESENT with votes 0; an empty cell would be UNREAD. The bbox is the solid loop body only: the trailing dash starts at x 1005, in the same columns as those light fragments, so a rectangle wide enough to hold them would also enclose dash ink. The leading dash runs x 790-943, rising from y 2580 at x 880 to y 2572 at x 943, and merges into the left arc; the trailing dash runs x 1005-1116 at y 2584-2595.",
  "party": "APP",
  "position": 9,
  "state": "PRESENT",
  "votes": 0
 },
 {
  "bbox": [941, 2645, 74, 80],
  "ink": "hand",
  "note": "IN FIGURES a written 0: one loop, x 941-1014, drawn from a thin top bar (x 971-1001, y 2645-2655) down a left arc (x 941-946) and round a base arc (y 2718-2724), with a small pen-start hook inside the upper left. The right edge is written light and survives the threshold only in fragments at x 1010-1014 (y 2668-2675, y 2709-2711) and x 1005-1007 (y 2715-2716); they lie on the loop's path and the trailing dash does not start until x 1027, so they are inside the bbox, as the light right edge was for the APM loop in row 8. At this threshold the loop does not close. IN WORDS 'ZERO' in block capitals, between pen dashes. A transcribed written zero, so PRESENT with votes 0; an empty cell would be UNREAD. The leading dash runs x 812-940 at y 2698-2706 and merges into the left arc; the trailing dash runs x 1027-1148 at y 2683-2702.",
  "party": "BP",
  "position": 10,
  "state": "PRESENT",
  "votes": 0
 }
]
```

The sentence appended to `notes`, verbatim:

> T635 appended positions 9-10 (APP a written 0, BP a written 0) from the same JPEG
> with the same field set and the same measured-box method, leaving the T603 rows 1-4,
> the T627 rows 5-6 and the T628 rows 7-8 byte-equal. Both figures are on the page and
> both word cells are filled ('Zero', 'ZERO'). Positions 11-15 are still unannotated
> and no pass block was written because the ticket withheld it, so C2 stays FAIL on
> this record: the ten rows are transcribed and boxed, and the pass block is what is
> missing. groundTruthVotes was not touched and was compared only after the write.

## 3. How the two rows were read

The image was opened from disk: 3,072 x 4,096 RGB, 3,718,473 B, sha256
`58e2d6d6da95c1015ea17b5291e5c264f6cabb95451e764f3d70dbf22f519da8`, the same file
T603, T627 and T628 read. The row bands came from the ink, not from the manifest. An
ink row profile over x 830-1135 (`docs/evidence/t635_band_probe.txt`) returns band
y 2531-2606 for row 9 and y 2645-2655 with y 2659-2729 for row 10, with row 8 above
at y 2421-2497. The row-start pitch is 125, 109, 110 and 128 px across rows 6 to 10.

The party acronyms are printed in black, so the blue mask cannot see them. They were
read from a 4x crop of the printed party column (x 400-730, y 2520-2745), which shows
two acronym rows and no partial row at either edge: the upper reads **APP**, the lower
**BP**. That is also the ballot order the manifest keeps for id 8, and the printed
order is what the position numbers follow here.

| Position | Party | IN FIGURES | IN WORDS | Record |
|---:|---|---|---|---:|
| 9 | APP | one closed loop drawn from a thin top bar, a light right edge, a dash at each side | "Zero", cursive | 0 |
| 10 | BP | one closed loop drawn from a thin top bar, a light right edge, a dash at each side | "ZERO", block capitals | 0 |

Both cells were read three times on separate crops:

- **Pass 1**, 3x crop of the whole figures column for the two rows (x 740-1200,
  y 2510-2745): two loops read as `0` and `0`. In the same pass I asked explicitly
  whether either mark could be a dash only, and the answer was no, both rows hold a
  loop between the dashes.
- **Pass 2**, cold, one crop per row at 10x: `0` and `0`. This pass was asked directly
  whether either mark could be a `7` (a horizontal top bar plus a descending stem, so
  a 7 would be possible from the top bar alone): no, because the top is a rounded
  curve that closes into a left arc, and the stem expected under a 7 is absent.
- **Pass 3**, 6x crops of the whole row with no other instruction, plus the 3x QC
  overlay with the measured box drawn (`docs/evidence/t635_qc_rows_9_10.jpg`): `0`
  and `0`, with the dashed flanks confirmed outside the red boxes.

The word cells were read at 4x. Row 9 reads `Zero` in cursive, capital Z then `ero`,
between pen dashes. Row 10 reads `ZERO` in block capitals, also between pen dashes.

**Disclosure.** The digits and words were read through this host's vision tool on
local crops, as they were for T520, T524, T548, T565, T578, T582, T603, T627 and
T628. No OCR package ran, no bench model was invoked and no network request was made.
**The read was not blind:** I read `SENT3-08.json` first, so its `groundTruthVotes`
was visible before I opened the image. The values on disk came from the crops and the
agreement was computed after the write, but agreement on two zero rows is weak
corroboration, since a reader expecting 0 is less likely to see a broken mark as a
digit.

The ambiguity that survives is in both rows and it is a threshold artefact, not a
reading. In row 9 the loop's right side was written with light pressure: the mask
sees it only as fragments at x 1007-1017, and the enclosed background count is
therefore not a clean hole. In row 10 the same happens at x 1010-1014 and
x 1005-1007. At 6x and 10x both loops read as closed ovals with a pen overlap at the
lower right. A reader who insists on topological closure at this threshold would call
either cell a broken mark; the row would then be UNREAD rather than 0. I ruled both a
written 0 because the geometry is a loop, both word cells say Zero, and the fragments
lie exactly on the loop's path.

## 4. How the two boxes were measured

Every box is an ink extent computed from pixels:

- mask: `(B-R) > 12`, `(B-G) > 8`, luminance < 185, the T508 to T628 parameter set,
  unchanged, still separating the blue ink on this dim page (overall mask fraction
  0.0561, median luminance 184);
- a fixed window per row that holds the figure and excludes the flanking dashes;
- the box is the union extent of the mask inside that window.

Windows: row 9 x 944-1000, y 2518-2609; row 10 x 941-1019, y 2638-2731.

The windows were fixed from the ink in two steps. First the column structure of the
mask in x 640-1200 was printed for each band (`t635_band_probe.txt`). In row 9 the
leading dash rises from x 790 (y 2580) to x 943 (y 2572) and merges into the loop's
left arc, and the trailing dash runs x 1005-1116 at y 2584-2595. In row 10 the dash
band ends at x 940 (y 2698-2702), the left arc begins at x 941, the light right edge
runs to x 1014, and the trailing dash starts at x 1027. Second, each window was set
one clear column beyond the figure where the page leaves a gap, and at the figure's
own first column where the dash and the arc are one connected component in the mask.

Margins and the clipping scan, from `docs/evidence/t635_measure_boxes.txt`:

- row 9: box margins L 0, R 0, T 4, B 3; ink in the columns and rows just outside the
  box, inside the window, is 0 on top and bottom. The left margin is 0 because the
  leading dash merges into the left arc; the right margin is 0 because the window
  stops at x 1000, one column before the first light right-edge fragment at x 1007.
- row 10: box margins L 0, R 5, T 7, B 7; just outside the box 0 on right, top and
  bottom. The left margin is 0 for the same merged-dash reason.

Rerunning `docs/evidence/t635_measure_boxes.py` reproduces both boxes exactly.
`docs/evidence/t635_qc_rows_9_10.jpg` draws the windows and the boxes on the page
at 3x.

Two notes on the boxes, because they are not measured by the same rule:

- **Row 9's box is 57 px wide and does not reach the loop's light right edge.** The
  fragments at x 1007-1017 sit in the same columns as the trailing dash, which starts
  at x 1005. A rectangle from x 944 to x 1017 would enclose 15 px of that dash, so the
  box holds the solid loop body and the edge stays outside. The alternative box,
  `[944, 2522, 76, 85]`, is defensible on the reading that those fragments are the
  loop's closure and the dash begins from it; it is not the box on disk because it
  puts dash ink inside the bbox, which no earlier row on this sheet does.
- **Row 10's box is 74 px wide and does reach its light right edge.** The fragments
  at x 1010-1014 and x 1005-1007 lie on the loop's path, the nearest dash ink is at
  x 1027, and a box to x 1014 holds no dash ink. This is the same rule T628 applied
  to the APM loop in row 8.

## 5. Verification

`python3 -m unittest tests.test_c2_contract`: **10 tests, OK, exit 0**
(`docs/evidence/t635_c2_contract_tests.txt`). That test builds its records
synthetically, so it proves the C2 contract is intact; it does not prove that
`sheet_08` satisfies C2. The record is not on its input path.

Rows 1-8 byte-equality. The eight row objects were brace-matched out of the raw JSON
text of the before-copy and of the record on disk and compared as bytes, without
re-serialising either:

    row 1 A     453 B  sha256 before 8fc2ed0d4831  after 8fc2ed0d4831  IDENTICAL
    row 2 AA    366 B  sha256 before 3404e2149864  after 3404e2149864  IDENTICAL
    row 3 AAC   573 B  sha256 before 5513ee29484c  after 5513ee29484c  IDENTICAL
    row 4 ADC   447 B  sha256 before 5b7e4024c308  after 5b7e4024c308  IDENTICAL
    row 5 ADP   484 B  sha256 before d71434e6e7aa  after d71434e6e7aa  IDENTICAL
    row 6 APC   803 B  sha256 before d4dde49aed64  after d4dde49aed64  IDENTICAL
    row 7 APGA  824 B  sha256 before a08d453f7689  after a08d453f7689  IDENTICAL
    row 8 APM  1233 B  sha256 before 30a5b067b66d  after 30a5b067b66d  IDENTICAL
    BYTE_EQUAL_ROWS_1_8 True

Byte equality is also asserted inside the write script itself, before it returns
(`t635_write_rows.py`, exit 0). Row order is `[1..10]`. The key set is unchanged.
`notes` is the old text as a prefix. `groundTruthVotes` equals the before-copy and the
`annotations` key is absent.

Record-level checks, `docs/evidence/t635_checks.py`, output
`docs/evidence/t635_checks.txt`, exit 0:

    before T635            rows in record  8   rows C2 judges 15   boxed 0 of 15
                           C2 FAIL  no annotation pass recorded ...; 15 of 15 transcribed values carry no bbox
                           C3 FAIL  schema-invalid: 43 error(s); 8 of 11 required blocks absent

    after T635             rows in record 10   rows C2 judges 15   boxed 0 of 15
                           C2 FAIL  no annotation pass recorded ...; 15 of 15 transcribed values carry no bbox
                           C3 FAIL  schema-invalid: 43 error(s); 8 of 11 required blocks absent

    after + pass (memory)  rows in record 10   rows C2 judges 10   boxed 10 of 10
                           C2 PASS  human transcription evidenced: 1 complete annotation pass(es) (pierce pass 1); 10 of 10 transcribed values carry a bbox
                           C3 FAIL  schema-invalid: 10 error(s); 9 of 11 required blocks absent

    probe minus APP bbox   rows in record 10   rows C2 judges 10   boxed 9 of 10
                           C2 FAIL  1 of 10 transcribed values carry no bbox (e.g. rows[8].bbox)

    STRUCT OK  rows=10  ...APP/BP  0/0  all PRESENT, ink hand, boxed in 3072x4096;
               no annotations key; groundTruthVotes equal; key set unchanged; notes prefix kept

    independent re-measure (own code, PIL pixel loop, same thresholds):
      row  9 APP  bbox [944, 2522, 57, 85]  tight [944, 2522, 57, 85]  EXACT  ink 581  frac 0.120  ring L 10 R 0 T 0 B 0
      row 10 BP   bbox [941, 2645, 74, 80]  tight [941, 2645, 74, 80]  EXACT  ink 661  frac 0.112  ring L  5 R 0 T 0 B 0

The re-measure is deliberately separate code, a per-pixel loop on PIL with no numpy
and no reuse of the measurement script. It returns all ten boxes exactly, so none is
padded. For the two new rows the 1 px ring just outside the box holds ink only on the
left, 10 px for row 9 and 5 px for row 10, and those pixels are the leading dash
running into the left arc, which the mask joins into one component. Right, top and
bottom are 0, so neither box is clipped on those three sides. The ring scan also
re-finds the two pre-existing T603 flags T628 reported, 7 px left of the AAC box and
4 px round the ADC box. Rows 1-8 were byte-equal by instruction, so those boxes were
not changed.

Manifest cross-check, computed after the write and not used as a source: all ten
recorded votes equal `labels/sentinel3/manifest.json` id 8, `groundTruthVotes` in the
record is identical to the manifest row, and the ten rows sum to 480, the manifest
total. Positions 11-15 (NNPP, PRP, SDP, YPP, ZLP) are all 0 in the manifest and are
still unread cells on the page.

The write script opens with guards, that the record on disk still equals the
before-copy, that no `annotations` key exists, that rows 1-8 are the expected parties
in order and that positions 9-10 are absent, then writes through a temporary file and
`os.replace`. It refuses a second run.

No other file under `labels/` changed: `find labels -newermt` since the write names
`SENT3-08.json` only. `manifest.json` is still sha256
`75ac609a39000a2ef0b0a195c67a60bdeeb910177eac66475bd25e33ad9ebc9d`, `SENT3-05.json`
still `40791e6e3886537c8dcb39cbc52547c7e61c471ea29aa0a9883fdf6181aafa1e` and
`SENT3-07.json` still `843adced032a05164c05e5fbca697fdf42a37f4c304594daa67022e0f15c4e46`,
the same values T628 recorded. No network request was made.

## 6. Limitations and open questions

1. **C2 still fails on sheet_08, by instruction.** Ten rows are transcribed and
   boxed, and no pass block exists, so C2 sees none of them. The next ticket closes it.
2. **The view projection still hides the rows.** Fifth sheet in a row where boxed rows
   are invisible to the CLI, because `label_view()` prefers a projection of
   `groundTruthVotes` when no label key is present. The memory probe shows the same
   record scoring 10 of 10 boxed and PASS once a pass exists. Not fixed here: it
   changes checker behaviour and is outside this ticket.
3. **The read was not blind.** `groundTruthVotes` was visible before the image was
   opened. Both values agree with it and that agreement is weak evidence, weaker than
   usual here because both expected values are 0.
4. **One reader, not double-annotated.** The three passes are the same reader on fresh
   crops. No second annotator exists for this sheet.
5. **Neither loop closes at threshold.** Enclosed background is not a clean hole in
   either row, so a stricter reading of the mask would force UNREAD on both. The ruling
   rests on the zoomed appearance, the word cells and the fragments lying on the loop's
   path. This is the place where a reviewer could reasonably disagree.
6. **Row 9's box excludes the loop's light right edge.** With the dash starting at
   x 1005 there is no rectangle that holds the edge and no dash ink. I chose the solid
   loop body. The alternative `[944, 2522, 76, 85]` is stated in section 4 and in the
   note on the row, so a reviewer can see the trade rather than having to find it.
7. **Both new boxes carry ink on their left ring**, 10 px and 5 px, because the
   leading dash merges into the left arc. The box still starts at the arc's first
   column, but a rectangle cannot both hold a merged stroke and exclude the dash that
   touches it.
8. **The pass would be partial even when written.** Positions 11-15 are not in
   `rows[]`, so C3 cannot pass. Their manifest values are all 0, but that is not a
   reading of those cells.

## 7. Artifacts

| Item | Path or hash |
|---|---|
| Updated record | `labels/sentinel3/records/SENT3-08.json`, 11,161 B, `f7525bd6...37aa4af5` |
| Record before | `~/.hermes/cache/scratch/t635/SENT3-08.before.json`, 8,529 B, `bd2cd1c7...4469bacc` |
| Record after the first write, before the note fix | `~/.hermes/cache/scratch/t635/SENT3-08.pre-fix.json`, 11,161 B, `d71cf7ed...5b88df` |
| Rows block | `docs/evidence/t635_rows_9_10.json`, 2,026 B, `f1056e28...6591761d1` |
| Write script (and transcript) | `docs/evidence/t635_write_rows.py`, `docs/evidence/t635_write_rows.txt` |
| Box measurement (and output) | `docs/evidence/t635_measure_boxes.py`, `docs/evidence/t635_measure_boxes.txt` |
| Band and column probe | `docs/evidence/t635_band_probe.py`, `docs/evidence/t635_band_probe.txt` |
| ASCII ink map | `docs/evidence/t635_ascii.py`, `docs/evidence/t635_ascii.txt` |
| Crop builder | `docs/evidence/t635_crops.py` |
| QC overlay | `docs/evidence/t635_qc_rows_9_10.jpg`, 131,682 B |
| Record checks | `docs/evidence/t635_checks.py`, `docs/evidence/t635_checks.txt` |
| C2 contract tests | `docs/evidence/t635_c2_contract_tests.txt` |
| Read crops and zoom QC | `~/.hermes/cache/scratch/t635/` (`party_rows9_10.png`, `fig_rows9_10.png`, `words_rows9_10.png`, `r9_loop_10x.png`, `r10_loop_10x.png`, `r9_whole_6x.png`, `r10_whole_6x.png`, `r9_row_3x.png`, `r10_row_3x.png`) |
