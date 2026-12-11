# SENT3-17 rows 1-2, C2 field set (T703)

Artifact: `docs/evidence/records/SENT3-17.json`
Image: `/home/pierce/work/naijaocr-bench/labels/sentinel3/img/sheet_17.jpg`
3072 x 4096, sha256 `d7785f9f472a47486f55f1738ec21d18402c7d4e11db8e7bb2fb2a929765731e`

## Scope

Rows 1 and 2 only (printed S/N 1 A, 2 AA). Positions 3-15 were not read,
and the four summary fields were not transcribed; they are recorded UNREAD
with `value: null`. `status` is INCOMPLETE to describe that partial scope.

## Method

1. Whole page resized to 768 x 1024 to locate the party table and the columns.
2. Party/S-N column and the two vote cells cropped at 3x to 6x and read one
   glyph at a time, left to right.
3. Boxes measured on the JPEG, not drawn by eye: blue-minus-red mask
   (B - max(R,G) > 25 and B > 50), connected components, union of the digit
   strokes only. Flanking dashes lie outside the union.
4. Each box drawn back on the crop and re-inspected before the record was
   written.

## Evidence table

| pos | party | figures as written | words as written | votes | state | bbox |
|-----|-------|--------------------|------------------|-------|-------|------|
| 1 | A  | `-117-` | ONE HUNDRED / AND SEVENTEEN | 117 | PRESENT | [985, 1645, 188, 89] |
| 2 | AA | `-00-`  | ZERO | 0 | PRESENT | [982, 1779, 206, 56] |

Glyph check, row 1: two bare vertical strokes (no top flag, no base bar) then
a glyph with a horizontal top bar and a diagonal descending left and no base
bar, i.e. 7 not 1. The words line agrees.

Glyph check, row 2: two closed ovals, neither with a stem leaving the loop,
so neither is a 6 or a 9; the second oval runs into the trailing dash. Two
zeros is the zero-padded entry 00, value 0. A written zero is PRESENT; a
blank cell would be UNREAD.

## Commands run

    python3 -m unittest tests.test_c2_contract
    Ran 10 tests in 0.031s
    OK

    python3 -m ec8abench.admissibility \
      /home/pierce/.hermes/cache/scratch/s17/manifest_sent3_17_rows_1_2.json \
      --img-dir /home/pierce/work/naijaocr-bench/labels/sentinel3/img \
      --schema schema/sheet_label.schema.json --c4

    MANIFEST .../manifest_sent3_17_rows_1_2.json rows=1
      sha256=c05f8c156be2508ac2a92a5ec37a404dc06224bcc6c64a59e441371ad39f50e7
    SHEET         C1p   C1f   C2    C3    VERDICT     FIRST  REASON
    sheet_17.jpg  PASS  PASS  PASS  PASS  Admissible  -      all four conditions met
    SUMMARY sheets=1 admissible=1 rejected=0 first_fail:C2=0 fail:C2=0
    C4 PASS  sheets=1  duplicates=0  cross_set=0  vote_ties=0

The admissibility manifest is a one-element JSON list holding this record
verbatim.

C2 detail: `human transcription evidenced: 1 complete annotation pass(es)
(pierce pass 1); 2 of 2 transcribed values carry a bbox`.

## Record

sha256 of `docs/evidence/records/SENT3-17.json`:

    92aa8bc924d5efec79a91da8c49166bfeec997f4794f0dd5b6de4ba24e55a8e0

## Uncertainty

- `context.form_era` is E1_2022_governorship. The schema enum has no 2026
  era and E1 is the governorship member; this follows the convention already
  used for sheet 12 in this set. The printed election title is 2026 Osun
  governorship.
- `quality.band` is "sharp" by inspection, not by a computed blur statistic.
- The manifest's groundTruthVotes for A and AA (117 and 0) were read only
  after transcription and agree; they are not the source of any value in the
  record.