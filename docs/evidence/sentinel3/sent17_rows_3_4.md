# SENT3-17 rows 3-4, C2 field set (T706)

Artifact: `docs/evidence/records/SENT3-17.json`
Image: `/home/pierce/work/naijaocr-bench/labels/sentinel3/img/sheet_17.jpg`
3072 x 4096, sha256 `d7785f9f472a47486f55f1738ec21d18402c7d4e11db8e7bb2fb2a929765731e`

## Scope

Rows 3 and 4 only (printed S/N 3 AAC, 4 ADC), added to the two rows T703 read.
The record now carries positions 1-4 with the same field set; positions 5-15
are still unread and the four summary fields are still UNREAD with
`value: null`, so `status` stays INCOMPLETE (4 of 15 party rows read).
Rows 1-2 were not touched: they are byte-identical before and after this
ticket.

## Method

1. Row rules found from the pixels: mean grey over the window x1000-1100,
   count rows darker than 135 across more than 55% of the window. That gives
   y1618, y1734, y1849, y1964, y2078, y2194 — the row separators, pitch 115-116
   px, the sheet skewed about 1.5 degrees. The probe also fires at y1783,
   y1893, y1938 and y2032; those are rows of handwriting, not rules: at those
   y the dark fraction is 0.23-0.35 inside the figures and words columns and
   0.05-0.08 in the S/N and party columns, while a real rule spans both.
2. Row 3 band taken as y1854-1959 and row 4 as y1969-2073, i.e. 5 px clear of
   the rules on either side. Cell splits at the measured vertical rules,
   x=884 (party | figures) and x=1344 (figures | words).
3. Ink mask as in T703: blue where B - max(R,G) > 25 and B > 50, connected
   components with 8-connectivity. One sweep of the whole figures cell region
   x884-1344, y1840-2082 at a minimum size of 1 px returns exactly eight
   components, the four glyphs and the four dashes — there is no faint third
   mark to explain.
4. Each figure read from its own structure, not from shape-matching alone:
   component bounds, enclosed counters (background regions that do not touch
   the crop border), and IoU against position 2's two closed ovals, which on
   this sheet are the hand's own zero. The two templates score 0.605 with each
   other, which sets the scale for "same shape".
5. Each words cell read from its letter components, left to right, one letter
   at a time; the word was then used only as a cross-check on the figures,
   never as their source.
6. Box = pixel bounds of the union of the glyph components. Flanking dashes
   are separate components in both rows and stay outside the box; the clear
   paper between dash and box was measured and contains no blue pixel.
7. Both boxes drawn back on the JPEG at 2x and re-inspected before the record
   was written (`t706_qc_rows_3_4.jpg`).

## Evidence table

| pos | party | figures as written | words as written | votes | state | bbox |
|-----|-------|--------------------|------------------|-------|-------|------|
| 3 | AAC | `-00-` | ZERO | 0 | PRESENT | [998, 1887, 199, 58] |
| 4 | ADC | `-02-` | TWO  | 2 | PRESENT | [1069, 2007, 167, 58] |

Measured components, figures column:

| pos | glyph | x | y | size | ink px | counters | IoU vs the two zeroes |
|-----|-------|---|---|------|--------|----------|-----------------------|
| 3 | 1st | 998-1087  | 1887-1944 | 90 x 58 | 2209 | 54x36 at [1013,1902], 29x29 at [1051,1896] | 0.606 / 0.605 |
| 3 | 2nd | 1113-1196 | 1890-1942 | 84 x 53 | 2040 | 51x37 at [1125,1899] | 0.560 / 0.661 |
| 4 | 1st | 1069-1149 | 2007-2058 | 81 x 52 | 1912 | 61x30 at [1080,2022] | 0.604 / 0.704 |
| 4 | 2nd | 1155-1235 | 2009-2064 | 81 x 56 | 1525 | none | 0.251 / 0.308 |

Dashes, gaps and the box:

| pos | leading dash | trailing dash | gaps (dash to box) | blue px in either gap | ink in box |
|-----|--------------|---------------|--------------------|-----------------------|------------|
| 3 | [890,1910,86,24] | [1222,1907,97,14] | 22 px, 25 px | 0, 0 | 4249 / 11542 px = 0.368 |
| 4 | [912,2026,136,23] | [1243,2025,89,20] | 21 px, 7 px | 0, 0 | 3437 / 9686 px = 0.355 |

Glyph check, row 3: both glyphs are closed loops with no stem leaving the loop
above or below, so neither is a 6 or a 9. The first has a second enclosed
pocket of 253 px where the pen doubled the right-hand stroke; that pocket is
inside the outer contour and does not open the loop. Two such loops is the
zero-padded entry 00, value 0. The words cell says ZERO in four letters —
Z (top bar, descending diagonal, bottom bar), E (three arms on a left stem),
R (bowl with a leg leaving it), O (one closed oval) — so the figures and the
words agree.

Glyph check, row 4: the first glyph is a closed loop, one counter sitting
mid-glyph, no stem: 0, and it matches the zero templates at 0.604 and 0.704.
The second glyph has no enclosed counter at all: a rounded top, a right side
running down to y2048, then a base bar sweeping left from [1234,2051] to
[1155,2064]. That is a 2 — its best score against the zeros is 0.251, the
lowest of the four glyphs read in this ticket, so it is not a zero and not a
sloppy 0 with the counter filled in. The words cell says TWO in three letters
(T with its top bar on a centre stem, W with four diagonals and a centre peak,
O one closed oval), which agrees.

Both rows are written entries, so both are PRESENT with a box. Neither cell is
blank; UNREAD is reserved for cells with no ink, and there are none here.

## Commands run

Checker, before this ticket (T703 state, two rows):

    PYTHONPATH= /usr/bin/python3 -m ec8abench.admissibility \
      /home/pierce/.hermes/cache/scratch/s17/manifest_before.json \
      --img-dir /home/pierce/work/naijaocr-bench/labels/sentinel3/img --c4

    MANIFEST .../manifest_before.json rows=1
      sha256=c05f8c156be2508ac2a92a5ec37a404dc06224bcc6c64a59e441371ad39f50e7
    sheet_17.jpg  PASS  PASS  PASS  PASS  Admissible  -  all four conditions met
    C4 PASS  sheets=1  duplicates=0  cross_set=0  vote_ties=0

Checker, after this ticket (four rows):

    PYTHONPATH= /usr/bin/python3 -m ec8abench.admissibility \
      /home/pierce/work/evidence_t706/manifest_sent3_17_rows_1_4.json \
      --img-dir /home/pierce/work/naijaocr-bench/labels/sentinel3/img --c4

    MANIFEST .../manifest_sent3_17_rows_1_4.json rows=1
      sha256=87501f54a1b8e312458795f8a43e58fd3b2a7c0c3100f20d2a64eeadab8fa844
    SHEET         C1p   C1f   C2    C3    VERDICT     FIRST  REASON
    sheet_17.jpg  PASS  PASS  PASS  PASS  Admissible  -      all four conditions met
    SUMMARY sheets=1 admissible=1 rejected=0 first_fail:C1p=0 first_fail:C1f=0
            first_fail:C2=0 first_fail:C3=0 fail:C1p=0 fail:C1f=0 fail:C2=0 fail:C3=0
    C4 PASS  sheets=1  duplicates=0  cross_set=0  vote_ties=0

The admissibility manifest is a one-element JSON list holding this record
verbatim.

C2 detail, read from the checker itself rather than inferred from the PASS:

    human transcription evidenced: 1 complete annotation pass(es)
    (pierce pass 1); 4 of 4 transcribed values carry a bbox

Tests:

    PYTHONPATH= /usr/bin/python3 -m unittest tests.test_c2_contract \
      tests.test_schema tests.test_cli tests.test_known_result \
      tests.test_degenerate_pred tests.test_score_table
    Ran 50 tests in 0.853s
    OK

`tests.test_c2_contract` alone is 10 tests, all OK, as in T703.

## Record

`docs/evidence/records/SENT3-17.json`: 4787 B -> 7986 B.

    before  92aa8bc924d5efec79a91da8c49166bfeec997f4794f0dd5b6de4ba24e55a8e0
    after   44c0c4a4f8222358131e822327155dcf42b348fdc2cd1d56776a1b52e2f1c473

Top-level keys whose bytes changed: `rows`, `notes`, `annotations`. Everything
else, including `image`, `context`, `fields`, `quality`, `checks`, `status` and
`form_read`, is unchanged; a canonical key diff proves it, and positions 1-2
compare equal row by row.

Three keys had to move, and each for a stated reason:

- `rows`: two rows appended, same eight keys as rows 1-2 (`position`, `party`,
  `party_printed`, `votes`, `state`, `bbox`, `ink`, `note`).
- `notes`: one appended paragraph recording this ticket's scope and method; the
  T703 text above it is untouched. Leaving it as "T703 scope: rows 1-2 only"
  would have made the record describe a scope it no longer has.
- `annotations[0]`: `finished_at` 2026-12-11T21:16:00Z -> 2026-12-11T21:30:32Z
  and `minutes` 15.3 -> 29.8, the same single pass 1 extended over a second
  sitting, as in T695 for sheet 13. No second pass was invented, because no
  second read happened.

The write was guarded: it refused to run unless the file was still T703's
(sha256 and byte count), unless rows were exactly 1-2 with parties A and AA and
one recorded pass, and unless each new box equalled the measured union in
`t706_reads.json`. One correction was applied afterwards to my own new text —
the word cell of row 4 runs to y2072, not y2069 — and nothing else moved.

## Uncertainty

- Edge pixels. The mask threshold is a hard cut, so a glyph edge can move 2-3 px
  between runs on the same pixels depending on how the crop is cut. For the
  check I re-measured positions 1-2 with this ticket's code: the widths come out
  identical to T703's published boxes, but the leading `1` of row 1 stops at
  y1724 where T703 recorded y1712, and the union ends at y1731 where T703
  recorded y1733 (their box height is 89, mine 87). That is the bottom edge of
  the `7`, under 3 px. Rows 1-2 were left exactly as T703 published them rather
  than re-cut, and the same 2-3 px applies to the four new edges.
- Row 3 first glyph. Its doubled stroke leaves two enclosed pockets, which is
  why it was looked at again: a 6 would have one pocket low and close against
  the left, and this second pocket sits at the top inside the loop. The words
  cell, read independently as four letters including a final closed oval, is
  what settles 0 rather than 6.
- Both rows were read in one sitting by one annotator, from the full-resolution
  JPEG: the figures as ink masks and component tables at 1:1, the printed party
  from 2x autocontrast crops of the party cell, the boxes from a 2x overlay.
  Nothing here tests inter-annotator agreement.
- `context.form_era` is still E1_2022_governorship for the reason given in the
  T703 note: the schema enum has no 2026 era, and E1 is the governorship
  member.
- The manifest's `groundTruthVotes` were opened only after the record was
  written, for comparison: A 117, AA 0, AAC 0, ADC 2, all four agree with what
  was read. They are not the source of any value in the record, and a mismatch
  would have been recorded, not edited away.

## What remains

Positions 5-15 (ADP, APC, APGA, APM and the rest) are unread, as are the four
summary fields, the accreditation figures and the agent signatures. The sheet
still needs those before `status` can leave INCOMPLETE.