# T556: sheet_05 rows 5-6 read, and the C2 field set written

Ticket T556. Date 2026-12-09 (UTC). Author: Pierce Anda.
Repo: `/home/pierce/work/naijaocr-bench`.
Scope: read positions 5 and 6 of `labels/sentinel3/img/sheet_05.jpg` (ADP, APC),
write both record blocks with the full C2 field set into
`labels/sentinel3/records/SENT3-05.json` before this narrative, then stop. No
test rerun, no admissibility CLI, no pass block, no fetch, no bench model, no
other rows.

## 1. Result

Two rows are in the record with a measured box each: ADP = 1 and APC = 90. The
record was rewritten atomically (`os.replace`), so no partial file can remain.

    before  4,336 B  ccd71f3e895b0dd9c5df7a456ba74eb6a803bec09193ef9f2cf12fbe686daad8
    after   5,094 B  ae62b63847656c13fc3408754d3ddbe1b637c0e9dce247aad5f9c8f13d8b1153

C2's row item holds on every transcribed row: 6 of 6 PRESENT rows carry a box.
The five annotation items are all present (`annotator_id`, `pass`, `started_at`,
`finished_at`, `tool_version`) and `form_read` is unchanged.

## 2. The ticket premise does not hold for this file

The ticket says T553 died at the 1500 s cap before writing any record block for
rows 5-8. The file says otherwise. When this ticket started, `SENT3-05.json`
(4,336 B, mtime 10:54Z) already carried blocks for positions 5-8, its
`annotations[0].finished_at` was `2026-12-09T10:54:00Z`, and its `notes` already
described T553's read of positions 5-8. T553 wrote the record and then died
before writing its evidence document.

This run therefore verified the two blocks rather than creating them. It did not
copy them: positions 5 and 6 were read again from the JPEG and boxed again from
pixels, and both the values and the boxes came out identical, so the write
changed no vote and no box. What the write did change is the annotation
`finished_at` and `minutes` (now covering this session), the `notes`, and the
`ink`/`note`/`state` keys on the two rows, which are now set explicitly rather
than inherited.

Disclosure: the pre-existing blocks were read before the independent read
started, because the ticket's first instruction was to open the record. The
corroboration in section 3 is therefore not blind.

## 3. How rows 5 and 6 were read

The image is the same file T548 used: 3,072 x 4,096 RGB, 4,591,574 B, sha256
`4d41db4453827fcd8031180b354e77f4537fd6f0857b5478585968072251a89b`, matching the
T398 fetch manifest.

The row reader was local crops of the local JPEG. A band crop of the table
(`x 300-2700, y 1950-2500`) bound each row to its printed acronym, then the IN
FIGURES and IN WORDS cells of rows 5 and 6 were cropped separately at 3x to 5x.

| Position | Party | IN FIGURES | IN WORDS | Record |
|---:|---|---|---|---:|
| 5 | ADP | `01`, leading zero, dash at each side | ONE | 1 |
| 6 | APC | `90`, no leading zero, dash at each side | NINETY | 90 |

Two mechanical checks bound the row identity and the cell boundaries. The party
column of row 5 reads ADP in print, and row 6 reads APC. The per-column ink
profile of each row band distinguishes the digits (56 to 78 px tall) from the
flanking dashes (about 30 px tall, 12 px per column) and from the right-hand
slanted mark after row 5's figure, which is separate from the digits at a gap of
40 px.

Disclosure: the digits and words were read through this host's vision tool on
local crops, not by unaided eye. No OCR package ran, no bench model was invoked
and no network request was made. The ticket's "no model call" is read as no bench
model, the same reading T548 took; a reviewer who means the vision tool should
treat the read as disqualified and re-read the two cells.

## 4. How the boxes were measured

Every box is an ink extent computed from pixels:

- mask: `(B-R) > 12`, `(B-G) > 8`, luminance < 185, the T508/T520/T524/T548
  parameters;
- a fixed window per row that holds the digits and excludes the dashes;
- the box is the union extent of the mask inside that window.

| Position | Party | bbox [x, y, w, h] | Ink pixels | Ink fraction |
|---:|---|---|---:|---:|
| 5 | ADP | 964, 2116, 86, 60 | 1,044 | 0.202 |
| 6 | APC | 964, 2208, 144, 78 | 2,373 | 0.211 |

Script `docs/evidence/t556_measure_boxes.py`, output
`docs/evidence/t556_measure_boxes.txt`, both boxes reproducible by rerunning it.
The overlay `docs/evidence/t556_qc_rows_5_6.jpg` draws each box on the page: row
5's box holds `01` only and row 6's holds `90` only, with the dashes outside on
both sides.

Row 6's window starts at x 964 because the left dash stroke ends at about x 963
at a height of 33 px, where the first digit column begins at x 964; starting the
window earlier adsorbed the dash tail and widened the box to 146. That was the
one boundary the first pass got wrong, and the per-column dump fixed it.

## 5. Verification, and what was not run

Run, on the record only:

- `json` parses; 12 top-level keys; `form_read` unchanged from T410.
- Every PRESENT row has four integer `bbox` values: 6 of 6.
- `check_c2`'s row arithmetic, done by hand: rows 1-6 sum to
  109 + 0 + 1 + 5 + 1 + 90 = 206, which equals the printed total valid of 206
  read at T410. This is a consistency check after the read, not a source.
- Rows 5 and 6 reproduce T553's stored values and boxes with a delta of zero on
  every coordinate.

Not run, per the ticket: `tests.test_c2_contract`, the admissibility CLI, any
pass block, any fetch, any bench model, any other row.

## 6. What is still missing from this sheet

1. Positions 7-8 are UNREAD in the record, as T553 left them: the APGA row
   carries no figure and no word, only the diagonal cancellation stroke. The band
   crop for this ticket showed row 7 in that state, which is consistent with the
   entry, but this ticket did not read row 7 and makes no claim about row 8.
2. Positions 9-15 are absent from `rows[]`. The record is still an incomplete
   sheet label, and C2's pass counts the six rows that are listed, not the
   fifteen on the form.
3. The manifest keys still on the record (`groundTruthVotes`, `id`, `imageUrl`,
   `lga`, `puCode`, `puName`, `ward`) are what makes C3 fail; that is unchanged
   here and was out of scope.
4. One reader, one pass. `double_annotated` is not asserted.

## 7. Artifacts

| Item | Path or hash |
|---|---|
| Updated record | `labels/sentinel3/records/SENT3-05.json`, 5,094 B, `ae62b638…1153` |
| Record before | `~/.hermes/cache/scratch/t556/SENT3-05.before.json`, 4,336 B, `ccd71f3e…aad8` |
| Rows 5-6 block, extracted from the record | `docs/evidence/t556_rows_5_6.json`, 444 B, `a3f6f457…cc78` |
| Box measurement | `docs/evidence/t556_measure_boxes.py`, `docs/evidence/t556_measure_boxes.txt` |
| QC overlay | `docs/evidence/t556_qc_rows_5_6.jpg` |
| Read crops | `~/.hermes/cache/scratch/t556/` (`orient.png`, `row5_fig.png`, `row5_words.png`, `row5_party.png`, `row6_fig_grid.png`) |
