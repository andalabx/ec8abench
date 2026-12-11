# T582: sheet_07 rows 5-6 read, and appended to the C2 per-row field set

Ticket T582. Date 2026-12-09 (UTC). Author: Pierce Anda.
Repo: `/home/pierce/work/naijaocr-bench`.
Scope: read positions 5-6 of `labels/sentinel3/img/sheet_07.jpg` (ADP, APC) and
append them to `labels/sentinel3/records/SENT3-07.json` with the same per-row
field set T578 used for rows 1-4 (position, party, votes, state, bbox, ink,
note). `groundTruthVotes` untouched, no annotation pass block, no other sheet,
no network fetch.
Proof required: `python3 -m unittest tests.test_c2_contract` still passes.

## 1. Result

Two party rows were read from the page and appended. The record now carries
`rows` with six entries, positions 1-6, each boxed. It still has **no**
`annotations` block, because the ticket withheld the pass block.

| Position | Party | Votes | State | Ink | bbox [x, y, w, h] | Ink fraction |
|---:|---|---:|---|---|---|---:|
| 5 | ADP | 2 | PRESENT | hand | 1174, 1579, 42, 44 | 0.350 |
| 6 | APC | 63 | PRESENT | hand | 1162, 1655, 76, 49 | 0.374 |

Rows 1-4 are byte-identical to the state T578 left: `rows[:4]` compares equal
before and after the write (`t582_checks.py`, exit 0).

The record grew from 3,479 B to 4,599 B. Its sha256 changed from
`6b79fd6aead9516d640dd1bf420697d3b17be0941efbf1a2461c76e52aa7b60a` to
`a5273fbb3321ed38f25617b9b7271de759a9c50f167a5cd106bb79e417fd62e9`.
`groundTruthVotes` is equal to before and equal to `manifest.json` row 7; the
only keys that changed are `rows` (two appended) and `notes` (one sentence
appended). Key set is unchanged.

**The C2 verdict on this record did not change, and that is the honest
headline.** Before and after, `check_c2` returns FAIL and the admissibility CLI
prints the same line for `sheet_07`, for the same reason T578 recorded: no
annotation pass block exists, and without any label key `label_view()` projects
`groundTruthVotes` (fifteen rows, no bbox) instead of reading `record["rows"]`.
The two new rows are on disk and boxed; the pass block is what is missing, and
the ticket withheld it.

## 2. The two record blocks, as written

Extracted from the record, not retyped: `docs/evidence/t582_rows_5_6.json`
(707 B, sha256 `c1145fd97a2b8dcf81436050e5c27659c2e59928d4b396de8905b808871400c7`).

```json
[
 {
  "bbox": [1174, 1579, 42, 44],
  "ink": "hand",
  "note": "IN FIGURES a single 2 with a dash at each side, no leading zero; IN WORDS 'TWO' between dashes. Written figure, not a blank.",
  "party": "ADP",
  "position": 5,
  "state": "PRESENT",
  "votes": 2
 },
 {
  "bbox": [1162, 1655, 76, 49],
  "ink": "hand",
  "note": "IN FIGURES 63 as two digits set close together, with a dash at each side and no leading zero; IN WORDS 'SIXTY THREE' between dashes. The right dash abuts the 3 and is excluded from the bbox, as is the short stroke running from that dash toward the printed rule below.",
  "party": "APC",
  "position": 6,
  "state": "PRESENT",
  "votes": 63
 }
]
```

The sentence appended to `notes`, verbatim:

> T582 then read positions 5-6 (ADP, APC) the same way and appended them: same
> field set, bbox measured with the same mask
> (docs/evidence/t582_measure_boxes.py). Row 6's right dash abuts the 3 and is
> outside its bbox. Positions 7-15 remain unannotated, still no annotation pass
> block, so C2 stays FAIL on this record. groundTruthVotes was not touched and
> was compared only after the write.

## 3. How the two rows were read

Source: the local JPEG on disk, 3,072 x 4,096 RGB, 3,680,566 B, sha256
`26c22242af3528d3dca93093067cfaa2de511d7833b2548df870e9f6e30671d4` — the same
image T578 read, unchanged. No network request was made.

Row bands were re-derived from the printed horizontal rules, found as row-wide
dark bands in x 400-1800 at `lum < 175`: 1542-1549, 1624-1631, 1705-1714 below
the rows T578 measured. So position 5 sits in y 1550-1623 and position 6 in
y 1632-1704. The row numbering was checked against the printed S/N column (5 and
6), and the acronyms against the printed party column (ADP, APC) — not assumed
from the manifest order.

Reads were local crops of the local JPEG at 4x-12x:

| Position | S/N | Party | IN FIGURES | IN WORDS | Record |
|---:|---|---|---|---|---:|
| 5 | 5 | ADP | single 2, dash at each side, no leading zero | "TWO" between dashes | 2 |
| 6 | 6 | APC | 63, two digits close set, dash at each side | "SIXTY THREE" between dashes | 63 |

Two details the notes carry:

- **Row 6 right dash touches the 3.** At 12x the dash abuts the right side of
  the `3` with no visible gap, and a short stroke runs from that dash down
  toward the printed rule beneath it. Neither is part of the figure, and both
  are outside the bbox. The 6 and the 3 are separated by a clean 2 px column
  gap (x 1195-1196), so they read as two digits, not one glyph.
- **Row 5 is a written 2**, not a blank and not a 1: the arch, the diagonal and
  the flat base are all present at 12x, and the value agrees with the words
  column.

**Disclosure, and the honest weakness.** The digits and words were read through
this host's vision tool on local crops, not by unaided eye, as for T520, T524,
T548, T565 and T578. No OCR package ran, no bench model was invoked. Second, the
read was **not blind**: `SENT3-07.json`, and therefore its `groundTruthVotes`,
was read before the image, because T578's rows had to be preserved. The values
were not copied from that block and the agreement was computed after the write,
but agreement here is not independent corroboration.

The two values agree with `groundTruthVotes` (ADP 2, APC 63). The six
transcribed rows sum to 311; `groundTruthVotes` sums to 314, so 3 votes sit in
positions 7-15 (the manifest's YPP 1 and ZLP 2). That is an arithmetic check,
not a source for the read.

## 4. How the two boxes were measured

Every box is an ink extent computed from pixels, with the T508/T520/T524/T548/
T556/T564/T565/T578 parameter set unchanged:

- mask: `(B-R) > 12`, `(B-G) > 8`, luminance < 185;
- one fixed window per row holding the figure and excluding the flanking
  dashes, the printed rules and row 6's stray stroke;
- the box is the union extent of the mask inside that window.

Windows: row 5 x 1168-1222, y 1572-1623; row 6 x 1155-1238, y 1650-1704.

Script `docs/evidence/t582_measure_boxes.py`, output
`docs/evidence/t582_measure_boxes.txt`; rerunning it reproduces
`[1174, 1579, 42, 44]` and `[1162, 1655, 76, 49]` exactly. QC overlay
`docs/evidence/t582_qc_rows_5_6.jpg` draws windows and boxes on the page at 3x;
each red box covers its figure and no flanking dash or printed rule.

Two notes on the boxes:

- Row 6's window stops at x 1237, one pixel inside the `3`'s right edge, because
  the dash is fused to that edge; the digit's own ink ends at x 1237 and the ink
  beyond it is dash and stray stroke. This is stated in the row note.
- The row-6 box bottom (y 1703) stops one pixel above the printed rule at 1705;
  the ink extent at 1703 is the bottom of the `3`, and the rule is not included.
  The independent ring check in section 5 shows ink in the 14 px band *below*
  the box is the rule's own dark edge, which is why the window is capped.

## 5. Verification

Required proof, run verbatim from the repo root:

    python3 -m unittest tests.test_c2_contract
    .......... Ran 10 tests in 0.027s  OK   EXIT=0

(`docs/evidence/t582_c2_contract_tests.txt`; verbose form in
`docs/evidence/t582_c2_contract_tests_v.txt`, 10 ok, exit 0. Full suite
`python3 -m unittest discover -s tests`: 81 tests, OK.)

That test is the C2 contract itself — six required items, both directions — and
it builds its records synthetically. It proves the contract is intact; it does
not certify `sheet_07`. It would go red only if the contract or the published
schema were bent, neither of which this ticket touched.

Record-level checks, `docs/evidence/t582_checks.py`, output
`docs/evidence/t582_checks.txt`, exit 0:

    before T582            rows in record  4   rows C2 judges 15   boxed 0 of 15
                           C2 FAIL  no annotation pass recorded ...; 15 of 15 transcribed values carry no bbox
                           C3 FAIL  schema-invalid: 43 error(s); 8 of 11 required blocks absent

    after T582             rows in record  6   rows C2 judges 15   boxed 0 of 15
                           C2 FAIL  no annotation pass recorded ...; 15 of 15 transcribed values carry no bbox
                           C3 FAIL  schema-invalid: 43 error(s); 8 of 11 required blocks absent

    after + pass (memory)  rows in record  6   rows C2 judges  6   boxed 6 of 6
                           C2 PASS  human transcription evidenced: 1 complete annotation pass(es) (pierce pass 1); 6 of 6 transcribed values carry a bbox
                           C3 FAIL  schema-invalid: 10 error(s); 9 of 11 required blocks absent

    probe minus APC bbox   rows in record  6   rows C2 judges  6   boxed 5 of 6
                           C2 FAIL  1 of 6 transcribed values carry no bbox (e.g. rows[5].bbox)

    probe minus ADP bbox   rows in record  6   rows C2 judges  6   boxed 5 of 6
                           C2 FAIL  1 of 6 transcribed values carry no bbox (e.g. rows[4].bbox)

    STRUCT OK  rows=6  A/AA/AAC/ADC/ADP/APC  243/2/0/1/2/63  all PRESENT, ink hand, boxed in 3072x4096;
               no annotations key; rows 1-4 byte-equal to before; key set unchanged; notes preserved as a prefix;
               groundTruthVotes equal to before and to manifest row 7, summing 314; transcribed sum 311

The two negative controls matter: they are per-row, so each new box is
load-bearing on its own row and the PASS in the memory probe is not a
side-effect of the four earlier boxes. The probe is in-memory only; no pass
block was written to disk.

The CLI before/after transcripts (`docs/evidence/t582_cli_sheet07_before.txt`,
`..._after.txt`) are identical: `sheet_07.jpg PASS PASS FAIL FAIL Rejected`,
first failing condition C2, `15 of 15 transcribed values carry no bbox`. The
view-projection behaviour described in T578 section 5 is unchanged, and this
ticket did not touch the checker.

Independent re-measure, `docs/evidence/t582_reverify.py`, output
`docs/evidence/t582_reverify.txt`, with separately written mask code:

- `tight == bbox` on **all six** rows, so no box is padded or clipped;
- ink fractions 0.199 / 0.413 / 0.477 / 0.727 / 0.350 / 0.374;
- ink in the 14 px ring around row 5: left 0, above 0, right 16 (the right dash),
  below 162 (the printed rule's dark top edge at y 1624-1631);
- around row 6: left 0, above 0, right 189 (dash plus stray stroke), below 338
  (the rule at y 1705-1714);
- every box sits inside its own row band, between printed rules.

No other record, manifest, schema, test or image byte changed. Hashes after the
write: `SENT3-05.json` `40791e6e3886537c8dcb39cbc52547c7e61c471ea29aa0a9883fdf6181aafa1e`
(unchanged from T578), `manifest.json` `75ac609a39000a2ef0b0a195c67a60bdeeb910177eac66475bd25e33ad9ebc9d`
(unchanged), `sheet_07.jpg` `26c22242…71d4` (unchanged). Only
`SENT3-07.json` was written, mtime 15:18 local.

`t582_write_rows.py` guards the write: it asserts the record on disk still
carries rows 1-4 intact, no `annotations` key, and notes starting with the T578
text. Rerunning it now would append positions 5-6 a second time, so it is not
idempotent — do not rerun it; the record is the artifact.

## 6. Limitations and open questions

1. **C2 still fails on sheet_07, by instruction.** The ticket said no pass
   block, and none was written. Six transcribed, boxed rows that C2 cannot see.
   The memory probe shows C2 would pass at `6 of 6` once a pass block exists.
2. **The `label_view` projection gap is now wider.** Two rounds of boxed rows
   are invisible because the record carries no label key. T578 recorded this as
   a separate fix; this ticket makes it more costly to leave unfixed.
3. **Not blind, one reader, single pass.** `groundTruthVotes` was visible before
   the read; no second annotator; `double_annotated` is not asserted.
4. **Row 6's fused dash is an interpretation.** The window cut at x 1237 rests
   on the 12x reading that the ink beyond it is dash plus a stray stroke. A
   reviewer with a different cut would get a box a few pixels wider.
5. **Rows 7-15 are still unannotated**, so C3 cannot pass and completeness is
   unenforced (no `minItems` on `rows`).
6. **Mask sensitivity.** The colour mask also catches the dark top edge of the
   printed rules; windows are capped one pixel above them on purpose. This is
   visible in the ring counts above rather than hidden.

## 7. Artifacts

| Item | Path or hash |
|---|---|
| Updated record | `labels/sentinel3/records/SENT3-07.json`, 4,599 B, `a5273fbb…62e9` |
| Record before | `~/.hermes/cache/scratch/t582/SENT3-07.before.json`, 3,479 B, `6b79fd6a…b60a` |
| Rows block | `docs/evidence/t582_rows_5_6.json`, 707 B, `c1145fd9…00c7` |
| Write script (and transcript) | `docs/evidence/t582_write_rows.py`, `docs/evidence/t582_write_rows.txt` |
| Box measurement (and output) | `docs/evidence/t582_measure_boxes.py`, `docs/evidence/t582_measure_boxes.txt` |
| QC overlay | `docs/evidence/t582_qc_rows_5_6.jpg` |
| Record checks | `docs/evidence/t582_checks.py`, `docs/evidence/t582_checks.txt` |
| Independent re-measure | `docs/evidence/t582_reverify.py`, `docs/evidence/t582_reverify.txt` |
| C2 contract tests | `docs/evidence/t582_c2_contract_tests.txt`, `docs/evidence/t582_c2_contract_tests_v.txt` |
| CLI before / after | `docs/evidence/t582_cli_sheet07_before.txt`, `docs/evidence/t582_cli_sheet07_after.txt` |
| One-sheet manifests | `~/.hermes/cache/scratch/t582/sheet07_only_{before,after}.json` |
| Read crops | `~/.hermes/cache/scratch/t582/` (`rows56_band.png`, `rows56_left.png`, `rows56_sn_party.png`, `rows56_fig.png`, `rows56_fig_8x.png`, `rows56_words.png`, `row5_zoom12x.png`, `row6_zoom12x.png`) |
