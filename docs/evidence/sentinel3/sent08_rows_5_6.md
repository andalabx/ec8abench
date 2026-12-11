# T627: sheet_08 rows 5-6 appended to the C2 per-row field set

Ticket T627. Date 2026-12-09 (UTC). Author: Pierce Anda.
Repo: `/home/pierce/work/naijaocr-bench`.
Scope: read positions 5 and 6 of `labels/sentinel3/img/sheet_08.jpg` (ADP, APC) and
append them to `labels/sentinel3/records/SENT3-08.json` with the T578 per-row field
set (position, party, votes, state, bbox, ink, note). Rows 1-4 were left exactly as
T603 wrote them. `groundTruthVotes` untouched, no annotation pass block, no other
sheet, no network request. Proof required: `python3 -m unittest tests.test_c2_contract`
still passes.

## 1. Result

Two rows were read from the page and appended. The record now carries six `rows`,
positions 1 to 6, each boxed. It still has **no** `annotations` block, because the
ticket withheld the pass block.

| Position | Party | Votes | State | Ink | bbox [x, y, w, h] | Ink fraction |
|---:|---|---:|---|---|---|---:|
| 1 | A | 426 | PRESENT | hand | 838, 1624, 183, 93 | 0.092 |
| 2 | AA | 5 | PRESENT | hand | 878, 1757, 61, 72 | 0.191 |
| 3 | AAC | 0 | PRESENT | hand | 920, 1861, 57, 70 | 0.204 |
| 4 | ADC | 5 | PRESENT | hand | 921, 1968, 60, 60 | 0.185 |
| 5 | ADP | 1 | PRESENT | hand | 899, 2093, 12, 60 | 0.385 |
| 6 | APC | 42 | PRESENT | hand | 925, 2187, 137, 84 | 0.120 |

Rows 1-4 are the T603 rows and their serialised text is byte-identical after this
write, proved in section 5. The record grew from 3,979 B to 5,799 B. Its sha256
changed from `df59645d004ff8558bff13f01a961b3ca012402d5e7dbfed586b7cff9088b777` to
`2a592527631fcd78a5489a997b5e53c4f7a4e243512ef96d769b59e60a866ec3`.

The test the ticket names passes:

    python3 -m unittest tests.test_c2_contract
    Ran 10 tests in 0.022s
    OK

That run is exit 0 and its transcript is `docs/evidence/t627_c2_contract_tests.txt`.
It was also run before the write, with the same 10 tests and OK, so the green run is
not produced by this change.

**The C2 verdict on this record did not change, and that is the honest headline.**
`check_c2` returns FAIL before and after, and the admissibility CLI prints the same
`sheet_08` line for both. The reason is not the rows. It is the missing pass block,
plus the same `label_view` projection T578 and T603 documented. Six rows are on disk
and boxed, and C2 cannot see any of them until a pass exists.

## 2. The two record blocks, as written

Extracted from the record, not retyped: `docs/evidence/t627_rows_5_6.json` (1,270 B,
sha256 `7335bd43d57dc71372a1ad8d5b53e916fbfb74ec00cb11b36b8e7341c1e55a98`).

```json
[
 {
  "bbox": [899, 2093, 12, 60],
  "ink": "hand",
  "note": "IN FIGURES a single 1 with a long dash at each side, no leading zero: one near-vertical stem 12 px wide and 60 px tall, no top bar and no base serif, so it reads 1 and not 7. IN WORDS 'One' in cursive. The leading dash runs x 730-890 and the trailing dash x 936-1179, both outside the bbox. Written figure, not a blank.",
  "party": "ADP",
  "position": 5,
  "state": "PRESENT",
  "votes": 1
 },
 {
  "bbox": [925, 2187, 137, 84],
  "ink": "hand",
  "note": "IN FIGURES 42, two digits, a dash at each side, no leading zero: an open-topped 4 whose right stem runs above and below the crossbar, then a 2 with a rounded upper bowl and a long base stroke that ends in a small upward flick at x 1060-1061. IN WORDS 'Fourty Two', the writer's spelling, on one line. Two detached specks sit outside the bbox: 2x1 px at x 1063-1064 y 2238, in the 6-column gap between the base and the trailing dash, and 3x2 px at x 1174-1176 y 2212-2213 just right of that dash (x 1068-1170). The dash rises into the same band as the base stroke, so it can read as a continuation of the 2; the pixel gap says it is not.",
  "party": "APC",
  "position": 6,
  "state": "PRESENT",
  "votes": 42
 }
]
```

The sentence appended to `notes`, verbatim:

> T627 appended positions 5-6 (ADP 1, APC 42) from the same JPEG with the same field
> set and the same measured-box method, leaving the T603 rows 1-4 byte-equal. Both
> figures are on the page and both word cells are filled ('One', 'Fourty Two').
> Positions 7-15 are still unannotated and no pass block was written because the
> ticket withheld it, so C2 stays FAIL on this record: the six rows are transcribed
> and boxed, and the pass block is what is missing. groundTruthVotes was not touched
> and was compared only after the write.

## 3. How the two rows were read

The image was opened from disk: 3,072 x 4,096 RGB, 3,718,473 B, sha256
`58e2d6d6da95c1015ea17b5291e5c264f6cabb95451e764f3d70dbf22f519da8`, the same file
T603 read. The row bands were located from the ink itself, not from the manifest. An
ink row profile over x 830-1135 returns band y 2090-2152 for row 5 and y 2187-2270 for
row 6, with row 4 above at 1968-2027 and row 7 below at 2312-2384. The pitch is about
97 to 118 px.

The party acronyms are printed in black, so the blue mask cannot see them. They were
read from a 4x crop of the printed party column (x 400-720, y 2040-2300), which shows
two rows only, because row 4's ink ends at y 2027 and row 7's starts at y 2312. The
upper row reads ADP and the lower row reads APC.

| Position | Party | IN FIGURES | IN WORDS | Record |
|---:|---|---|---|---:|
| 5 | ADP | single near-vertical stroke, no top bar, dash at each side | "One", cursive | 1 |
| 6 | APC | open-topped 4 then a 2 with a rounded bowl and a long base | "Fourty Two", one line, the writer's spelling | 42 |

Both cells were read three times on separate crops:

- **Pass 1**, 4x crop of the figures column (x 760-1180, y 2040-2300): `1` and `42`,
  with the stray dot next to the `2` noted.
- **Pass 2**, cold, 3x crops at a different geometry (x 820-1150, one crop per row):
  `1` and `42` again. This pass was asked whether the first mark could be a `7` and
  answered no, because there is no top bar.
- **Pass 3**, 6x and 8x crops with the measured box drawn: `1` and `42`.

The word cells were read at 3x. Row 5 reads `One` in cursive with a capital O. Row 6
reads `Fourty Two` on one line, and the misspelling is recorded as written rather than
silently corrected.

**Disclosure.** The digits and words were read through this host's vision tool on
local crops, as they were for T520, T524, T548, T565, T578, T582 and T603. No OCR
package ran, no bench model was invoked and no network request was made. **The read
was not blind:** I read `SENT3-08.json` first, so its `groundTruthVotes` was visible
before I opened the image. The values on disk came from the crops, and the agreement
was computed after the write, but agreement on these two rows is not independent
corroboration.

One disagreement inside the read is worth recording. On the 6x box overlay the vision
tool reported that the `2`'s tail extended past the right edge of the box and that the
box clipped it. The pixels say otherwise: the merged digit component ends at x 1061,
columns 1062 and 1065-1067 are empty, and the trailing dash starts at x 1068. What the
tool saw was the dash, which rises into the same band as the base stroke. The box
follows the pixels and the note states the ambiguity.

## 4. How the two boxes were measured

Every box is an ink extent computed from pixels:

- mask: `(B-R) > 12`, `(B-G) > 8`, luminance < 185, the T508 to T603 parameter set,
  unchanged, and it still separates the blue ink on this dim page (overall mask
  fraction 0.056);
- a fixed window per row that holds the figure and excludes the flanking dashes and
  the two detached specks;
- the box is the union extent of the mask inside that window.

Windows: row 5 x 892-918, y 2086-2160; row 6 x 918-1063, y 2180-2276.

The windows were fixed from the ink, in two steps. First, the column structure of the
mask in x 640-1180 was printed. In row 5 the leading dash runs x 730-890, the figure is
a single component at x 899-910, and the trailing dash runs x 936-1179. In row 6 the
leading dash runs x 749-914, the two digits are one merged component at x 925-1061, a
2x1 px speck sits at x 1063-1064 (y 2238), the trailing dash runs x 1068-1170, and a
second speck sits at x 1174-1176 (y 2212-2213). Second, the windows were set one
column clear of the figure on each side, so the speck at 1063 is outside the row 6
window and the box ends at 1061.

Each window reports its margin to the box and the ink in the row and column just
outside the box. On both rows that ink is 0, so no edge of either window bound the
figure. Rerunning `docs/evidence/t627_measure_boxes.py` reproduces both boxes exactly.
`docs/evidence/t627_qc_rows_5_6.jpg` draws the windows and the boxes on the page at 3x.

Two notes on the boxes:

- **Row 5's ink fraction is the highest of the six (0.385)** because the box holds one
  narrow stem, 12 px wide. A tight box around a single stroke is dense by construction.
- **Row 6's box is the widest (137 px)** because it spans two glyphs. It stops at the
  flick that ends the `2`'s base, 6 empty columns before the speck and 7 before the
  dash.

## 5. Verification

`python3 -m unittest tests.test_c2_contract`: **10 tests, OK, exit 0**
(`docs/evidence/t627_c2_contract_tests.txt`). The same test was run before the write
and passed, so nothing in this change is needed to keep it green. That test proves the
C2 contract is intact; it builds its records synthetically, so it does not prove that
`sheet_08` satisfies C2.

Rows 1-4 byte-equality. The four row objects were brace-matched out of the raw JSON
text of the before-copy and of the record on disk and compared as bytes, and the record
was not re-serialised for the comparison:

    row 1 A     453 B  sha256 before 8fc2ed0d4831  after 8fc2ed0d4831  IDENTICAL
    row 2 AA    366 B  sha256 before 3404e2149864  after 3404e2149864  IDENTICAL
    row 3 AAC   573 B  sha256 before 5513ee29484c  after 5513ee29484c  IDENTICAL
    row 4 ADC   447 B  sha256 before 5b7e4024c308  after 5b7e4024c308  IDENTICAL
    BYTE_EQUAL_ROWS_1_4 True

Row order is `[1, 2, 3, 4, 5, 6]`. The key set is the before set plus `rows`. `notes`
is the old text as a prefix. `groundTruthVotes` is equal to the before-copy and the
`annotations` key is absent.

Record-level checks, `docs/evidence/t627_checks.py`, output in
`docs/evidence/t627_checks.txt`, exit 0:

    before T627            rows in record  4   rows C2 judges 15   boxed 0 of 15
                           C2 FAIL  no annotation pass recorded ...; 15 of 15 transcribed values carry no bbox
                           C3 FAIL  schema-invalid: 43 error(s); 8 of 11 required blocks absent

    after T627             rows in record  6   rows C2 judges 15   boxed 0 of 15
                           C2 FAIL  no annotation pass recorded ...; 15 of 15 transcribed values carry no bbox
                           C3 FAIL  schema-invalid: 43 error(s); 8 of 11 required blocks absent

    after + pass (memory)  rows in record  6   rows C2 judges  6   boxed 6 of 6
                           C2 PASS  human transcription evidenced: 1 complete annotation pass(es) (pierce pass 1); 6 of 6 transcribed values carry a bbox
                           C3 FAIL  schema-invalid: 10 error(s); 9 of 11 required blocks absent

    probe minus APC bbox   rows in record  6   rows C2 judges  6   boxed 5 of 6
                           C2 FAIL  1 of 6 transcribed values carry no bbox (e.g. rows[5].bbox)

    STRUCT OK  rows=6  A/AA/AAC/ADC/ADP/APC  426/5/0/5/1/42  all PRESENT, ink hand, boxed in 3072x4096;
               no annotations key; groundTruthVotes equal; key set = before + rows; notes preserved as a prefix

    independent re-measure (own code, same thresholds):
      row 1 A    bbox [838, 1624, 183, 93]  tight [838, 1624, 183, 93]  EXACT  ink 1571  frac 0.092  edge slack 0 px
      row 2 AA   bbox [878, 1757,  61, 72]  tight [878, 1757,  61, 72]  EXACT  ink  839  frac 0.191  edge slack 0 px
      row 3 AAC  bbox [920, 1861,  57, 70]  tight [920, 1861,  57, 70]  EXACT  ink  815  frac 0.204  edge slack 0 px
      row 4 ADC  bbox [921, 1968,  60, 60]  tight [921, 1968,  60, 60]  EXACT  ink  667  frac 0.185  edge slack 0 px
      row 5 ADP  bbox [899, 2093,  12, 60]  tight [899, 2093,  12, 60]  EXACT  ink  277  frac 0.385  edge slack 0 px
      row 6 APC  bbox [925, 2187, 137, 84]  tight [925, 2187, 137, 84]  EXACT  ink 1386  frac 0.120  edge slack 0 px

The re-measure is deliberately separate code, a per-pixel loop on PIL with no numpy and
no reuse of the measurement script, and it returns all six boxes exactly. None of the
six is padded or clipped.

The CLI before and after is `docs/evidence/t627_cli_sheet08_before.txt` and
`..._after.txt`. The only line that differs is the manifest path and hash line; the
verdict is identical:

    SHEET         C1p   C1f   C2    C3    VERDICT   FIRST  REASON
    sheet_08.jpg  PASS  PASS  FAIL  FAIL  Rejected  C2     no annotation pass recorded ...;
                                                           15 of 15 transcribed values carry no bbox ...

Why the six rows do not appear in that line: `label_view()` in
`naijaocr_bench/admissibility.py` returns the record itself only when it carries at
least one label key, and SENT3-08 carries none, so the view is a projection of
`groundTruthVotes` with fifteen unboxed rows. The memory-only probe shows what the same
record scores once a pass exists: 6 of 6 boxed, PASS. The negative control, dropping
the APC bbox, turns that into `1 of 6 transcribed values carry no bbox`.

The write script opens with two guards, that the record on disk still equals the
before-copy and that no `annotations` key exists, and both rows 1-4 are re-checked
against the expected party list before anything is written. It writes through a
temporary file and `os.replace`.

No other file under `labels/` changed. The only record modified is `SENT3-08.json`.
`manifest.json` is still sha256
`75ac609a39000a2ef0b0a195c67a60bdeeb910177eac66475bd25e33ad9ebc9d` with its mtime of
2026-12-08 19:57, and `SENT3-05.json` is still
`40791e6e3886537c8dcb39cbc52547c7e61c471ea29aa0a9883fdf6181aafa1e`. `SENT3-07.json`
is `843adced032a05164c05e5fbca697fdf42a37f4c304594daa67022e0f15c4e46` with an mtime of
2026-12-09 17:21, which is earlier than this ticket's first write at 18:06 and is not
mine. Its hash differs from the value quoted in the T603 report, so another ticket
changed sheet_07 between T603 and now. No network request was made: every read is a
local crop of the local JPEG.

## 6. Limitations and open questions

1. **C2 still fails on sheet_08, by instruction.** The ticket said no pass block, so no
   pass block was written, and C2 therefore cannot see the six rows. This is a
   deliberate stop. The next ticket closes it by writing the pass block.
2. **The view projection still hides the rows.** This is the third sheet where boxed
   rows are invisible to the CLI. A one-line fix in `label_view`, preferring a present
   `rows` list, would remove the false reading. It was not done here because it changes
   checker behaviour and is outside this ticket.
3. **The read was not blind.** `groundTruthVotes` was visible before the image was
   opened, as section 3 states. Both values agree with it and that agreement is weak
   evidence.
4. **One reader, not double-annotated.** The three passes are the same reader on fresh
   crops. No second annotator exists for this sheet.
5. **The row 6 base stroke and the trailing dash sit in the same band.** The digit
   component ends at x 1061 and the dash starts at x 1068, so the box is correct on the
   pixels, but a reader at low zoom can see the base as running into the dash. The
   record says both, and the ambiguity is real rather than resolved by the threshold.
6. **The `1` is one stroke.** A single stem with no top bar reads as `1`, and the word
   cell says `One`, so the value is not in doubt. The box is still an interpretation of
   what counts as a figure rather than a rendition of a glyph.
7. **The pass would be partial even when written.** Positions 7-15 are not in `rows[]`,
   so C3 cannot pass and completeness stays unenforced. The manifest still holds 1 vote
   in that range, APGA 1, so the page sum of 480 is not reachable from the record yet.

## 7. Artifacts

| Item | Path or hash |
|---|---|
| Updated record | `labels/sentinel3/records/SENT3-08.json`, 5,799 B, `2a592527...66ec3` |
| Record before | `~/.hermes/cache/scratch/t627/SENT3-08.before.json`, 3,979 B, `df59645d...8b777` |
| Rows block | `docs/evidence/t627_rows_5_6.json`, 1,270 B, `7335bd43...e55a98` |
| Write script (and transcript) | `docs/evidence/t627_write_rows.py`, `docs/evidence/t627_write_rows.txt` |
| Box measurement (and output) | `docs/evidence/t627_measure_boxes.py`, `docs/evidence/t627_measure_boxes.txt` |
| QC overlay | `docs/evidence/t627_qc_rows_5_6.jpg`, 129,550 B |
| Record checks | `docs/evidence/t627_checks.py`, `docs/evidence/t627_checks.txt` |
| C2 contract tests | `docs/evidence/t627_c2_contract_tests.txt` |
| CLI before and after | `docs/evidence/t627_cli_sheet08_before.txt`, `docs/evidence/t627_cli_sheet08_after.txt` |
| One-sheet manifests | `~/.hermes/cache/scratch/t627/sheet08_only_{before,after}.json` |
| Read crops | `~/.hermes/cache/scratch/t627/` (`band_rows4_7.png`, `party_rows5_6.png`, `fig_rows5_6.png`, `cold_r5.png`, `cold_r6.png`, `cold_rows56_wide.png`, `words_r5_zoom2.png`, `words_r6_zoom.png`, `qc_zoom_r5.png`, `qc_zoom_r6.png`) |
