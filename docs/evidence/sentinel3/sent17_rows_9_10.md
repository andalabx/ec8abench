# SENT3-17 rows 9-10, C2 field set (T714)

Artifact: `docs/evidence/records/SENT3-17.json`
Image: `/home/pierce/work/naijaocr-bench/labels/sentinel3/img/sheet_17.jpg`
3072 x 4096, sha256 `d7785f9f472a47486f55f1738ec21d18402c7d4e11db8e7bb2fb2a929765731e`

## Scope

Rows 9 and 10 only (printed S/N 9 APP, 10 BP), added to the eight rows T703,
T706, T708 and T709 read. The record now carries positions 1-10 with the same
field set; positions 11-15 are still unread and the four summary fields are
still UNREAD with `value: null`, so `status` stays INCOMPLETE (10 of 15 party
rows read). Rows 1-8 were not touched: they compare equal row by row before and
after this ticket (`t714_compare.txt` in `/home/pierce/work/evidence_t714`).

## Method

1. The rules were refit per band for all four rules that bound these rows
   (8/9, 9/10, 10/11, 11/12), not carried forward, because the printed grid's
   twist keeps increasing as it descends: the slopes go -0.02170, -0.02285,
   -0.02447 and -0.02539, i.e. 1.24, 1.31, 1.40 and 1.45 degrees, against
   T709's -0.02146 for the 8/9 rule. Each rule was measured as a line in seven
   100-px windows with left edges at x610, 910, 1110, 1310, 1510, 1710 and 1910
   and fitted by least squares. All four bands used 7 of 7 windows; no window
   was rejected at the 12-px gate.
2. The rule threshold stayed at T709's setting, grey < 150 over more than 75%
   of the window: a printed rule spans the whole window, a stroke does not.
3. Vertical rules re-measured for these bands: x889-891 (party | figures) and
   x1354-1356 (figures | words) for row 9, x889-891 and x1355-1357 for row 10,
   with the column rule at x2067-2068 for row 9 and x2071-2073 for row 10. The
   figures cell is therefore x892-1353 and x892-1354, and the whole sweep was
   run inside that.
4. Ink mask unchanged from T703, T706, T708 and T709: blue where
   `B - max(R,G) > 25` and `B > 50`, 8-connectivity components, minimum size
   1 px.
5. The first scan window was too generous. A +-26 px overlap around each row
   band caught the feet of the row above: three clipped fragments of row 8's
   entry at y2515-2539 (x925-1015, x1037-1117, x1132-1200) inside the row 9
   window, and three of row 9's entry at y2633-2652 inside the row 10 window.
   A fragment that touches the scan window's own edge is not evidence, so each
   row was re-scanned inside a window that begins below the previous row's
   lowest ink and ends above the next rule: y2545-2665 for row 9 and
   y2665-2790 for row 10. Each re-scan returns exactly four components in the
   figures cell - two glyphs and two dashes - which is the proof that nothing
   was clipped and nothing was imported from a neighbouring row.
6. Each figure was read from its own structure: component bounds, enclosed
   counters (background regions not touching the crop border), a run profile
   down the glyph, and IoU against this sheet's own templates - the eight zeros
   already committed at positions 2, 3, 7 and 8, and, for the negative checks,
   position 1's bare `1`s and `7`, and position 6's `9` and `4`. The two
   position-2 templates score 0.529 with each other, which sets the scale for
   "same shape".
7. Each words cell was read from a 3x autocontrast crop, with its component
   inventory measured separately as a check on the letter count. The words were
   used only as a cross-check on the figures, never as their source; the
   figures were settled on counters, run profiles and IoU first.
8. The printed party was read from the printed ink alone (grey < 150,
   components >= 100 px) and counted by letter group and by counter, not taken
   from the set manifest's list order. Neither party cell holds a single blue
   (handwriting) pixel, so the printed reading is not contaminated by the pen.
9. No OCR engine and no trained digit classifier produced any value on these
   rows. Each figure was decided from the blue-mask component tables above -
   bounds, counters, run profile, template IoU - and the 4x crop of the same
   pixels was then opened as a check on that reading. Where a crop and a
   measurement disagree the measurement stands and the disagreement is recorded;
   on these four glyphs they did not disagree.
10. Box = pixel bounds of the union of the glyph components, dashes excluded.
    Both boxes drawn back on the JPEG at 2x and re-inspected before the record
    was written (`t714_qc_rows_9_10.jpg`; red rectangle row 9, green row 10,
    orange per-glyph bounds, blue the dashes).

## Evidence table

| pos | party | figures as written | words as written | votes | state | bbox |
|-----|-------|--------------------|------------------|-------|-------|------|
| 9 | APP | `-00-` | ZERO | 0 | PRESENT | [1020, 2584, 178, 69] |
| 10 | BP | `-00-` | ZERO | 0 | PRESENT | [1060, 2702, 177, 59] |

Both rows are zero-padded two-digit entries, `00`, and are recorded as 0. The
padding is stated here rather than dropped, the way T706 kept `00` for 0, T708
kept `01` for 1 and T709 kept `00` for 0. A written zero is ink: both cells
carry a box, neither is a blank cell, and UNREAD is used nowhere in these two
rows. No figure on either row was transcribed by an OCR engine or a digit
classifier; both were read from the measured component tables.

## Measurements

Row rules, fitted per band (`t714_rules.py` -> `t714_rules_refit.json`;
grey < 150 over more than 75% of a 100-px window, window left edges 610, 910,
1110, 1310, 1510, 1710, 1910). The column is the midpoint of each window's dark
run.

| band | fit | windows used | max residual | window midpoints (x660 ... x1960) |
|------|-----|--------------|--------------|-----------------------------------|
| row 8 / 9 | y = -0.02170x + 2566.21 | 7 of 7 | 1.53 | 2553.0, 2545.5, 2539.5, 2536.5, 2532.0, 2527.5, 2525.0 |
| row 9 / 10 | y = -0.02285x + 2685.40 | 7 of 7 | 1.90 | 2672.0, 2663.5, 2657.0, 2654.0, 2648.5, 2645.0, 2642.5 |
| row 10 / 11 | y = -0.02447x + 2806.36 | 7 of 7 | 2.11 | 2792.0, 2783.0, 2776.0, 2772.5, 2767.0, 2763.0, 2760.5 |
| row 11 / 12 | y = -0.02539x + 2926.17 | 7 of 7 | 2.10 | 2911.0, 2902.0, 2895.0, 2891.0, 2885.5, 2881.0, 2878.5 |

Each rule's own ink is 3-5 px thick where the column is clean (measured at
x700 and x1200: 4, 4, 4, 3, 5, 4, 5 and 3 px), so a centre line is accurate to
about 2 px. At x1700 the 8/9 column returns a 29-px run, not a 4-px one: row 8's
foot crosses the rule there. The residuals above are at or below the line's own
thickness, which is why the bands are described by the fit and not by a y value.

At x1200 the four rules sit at y2540.2, y2658.0, y2777.0 and y2895.7, so the
row 9 band is 117.8 px tall and the row 10 band 119.0 px. The windows used for
locating the entries were y2545-2665 and y2665-2790.

Measured components, figures cell (x892-1353 / x892-1354, min 1 px). Four
components per row, exactly:

| pos | component | x | y | size | ink px |
|-----|-----------|---|---|------|--------|
| 9 | leading dash | 908-993 | 2622-2638 | 86 x 17 | 650 |
| 9 | 1st glyph | 1020-1091 | 2584-2652 | 72 x 69 | 1719 |
| 9 | 2nd glyph | 1126-1197 | 2584-2639 | 72 x 56 | 1424 |
| 9 | trailing dash | 1237-1312 | 2592-2609 | 76 x 18 | 541 |
| 10 | leading dash | 929-1023 | 2732-2750 | 95 x 19 | 688 |
| 10 | 1st glyph | 1060-1147 | 2702-2760 | 88 x 59 | 1980 |
| 10 | 2nd glyph | 1156-1236 | 2703-2755 | 81 x 53 | 1704 |
| 10 | trailing dash | 1253-1338 | 2718-2737 | 86 x 20 | 640 |

Glyph structure (counters are enclosed background regions, slivers included):

| pos | glyph | density | counters (w x h at [x,y], px) | IoU vs the eight zeros |
|-----|-------|---------|-------------------------------|------------------------|
| 9 | 1st | 0.346 | 57x49 at [1032,2595], 2025; 20x20 at [1028,2596], 114 | 0.597 / 0.483 / 0.564 / 0.481 / 0.493 / 0.520 / 0.666 / 0.522 |
| 9 | 2nd | 0.353 | 58x41 at [1132,2592], 1747 | 0.490 / 0.495 / 0.523 / 0.618 / 0.428 / 0.578 / 0.436 / 0.552 |
| 10 | 1st | 0.381 | 67x42 at [1071,2711], 2180 | 0.686 / 0.570 / 0.660 / 0.702 / 0.518 / 0.653 / 0.606 / 0.638 |
| 10 | 2nd | 0.397 | 56x35 at [1174,2711], 1563; 6x13 at [1163,2723], 53 | 0.686 / 0.537 / 0.547 / 0.559 / 0.391 / 0.536 / 0.560 / 0.542 |

The eight zeros are, in order: position 2's two ovals, position 3's two,
position 7's two, position 8's two. The two position-2 templates score 0.529
with each other.

IoU against the negative templates, for the same four glyphs: position 6's `9`
scores 0.266, 0.289, 0.323 and 0.303; its `4` 0.133, 0.107, 0.116 and 0.128;
position 1's `7` 0.171, 0.220, 0.232 and 0.225; the three bare `1`s (two from
position 1, one from position 5) 0.344/0.383/0.276, 0.356/0.359/0.231,
0.379/0.406/0.251 and 0.418/0.434/0.333.

The margin over the best negative is not uniform, so it is stated per glyph:
row 9 first figure, lowest zero 0.428 against the best negative 0.383 - a margin
of 0.045; row 9 second figure, 0.428 against 0.359 - 0.069; row 10 first figure,
0.518 against 0.406 - 0.112. Row 10's second figure is the exception: its lowest
zero is 0.391 and a bare `1` scores 0.434, i.e. IoU alone prefers the wrong
shape by 0.043. That glyph is not decided on IoU. It is decided on its counter
(a 56x35 region of 1,563 px that no `1` has), on the three runs at 25% and at 50%
height (a `1` returns one run at every height) and on the 11-px base run, and on
the crop. Every glyph's zero score is also its highest score - 0.666, 0.618,
0.702 and 0.686 respectively - which is the reading, but the bare-`1` column is
the weakest discriminator on this sheet and is not load-bearing.

Run profile down each glyph: how many separate runs of ink cross the row, and
how wide they are.

| pos | glyph | top | 25% | 50% | 75% | foot |
|-----|-------|-----|-----|-----|-----|------|
| 9 | 1st | 1 run, 6 px (x1055) | 4 runs, 7 + 12 + 1 + 8 px | 2 runs, 15 + 3 px | 2 runs, 10 + 3 px | 1 run, 3 px (x1050) |
| 9 | 2nd | 1 run, 13 px (x1160) | 2 runs, 9 + 9 px | 2 runs, 8 + 8 px | 2 runs, 6 + 19 px | 1 run, 15 px (x1141) |
| 10 | 1st | 1 run, 22 px (x1098) | 2 runs, 23 + 14 px | 2 runs, 11 + 10 px | 2 runs, 13 + 14 px | 1 run, 14 px (x1086) |
| 10 | 2nd | 1 run, 5 px (x1177) | 3 runs, 13 + 3 + 14 px | 3 runs, 8 + 7 + 7 px | 2 runs, 19 + 11 px | 1 run, 11 px (x1193) |

Dashes, gaps and the box:

| pos | leading dash | trailing dash | gap (dash to box) | blue px in either gap | ink in box |
|-----|--------------|---------------|-------------------|-----------------------|------------|
| 9 | [908,2622,86,17], 650 px | [1237,2592,76,18], 541 px | 26 px (x994-1019), 39 px (x1198-1236) | 0, 0 | 3143 / 12282 px = 0.256 |
| 10 | [929,2732,95,19], 688 px | [1253,2718,86,20], 640 px | 36 px (x1024-1059), 16 px (x1237-1252) | 0, 0 | 3684 / 10443 px = 0.353 |

Inside the box the two glyphs are separated by clear paper: 34 px on row 9 and
8 px on row 10, 0 blue px in either gap.

Words cells, component inventory (min 200 px, x1360-2060):

| pos | group | x | y | size | ink px | counters |
|-----|-------|---|---|------|--------|----------|
| 9 | 1st | 1464-1581 | 2568-2648 | 118 x 81 | 3621 | none |
| 9 | 2nd | 1606-1695 | 2569-2642 | 90 x 74 | 2717 | none |
| 9 | 3rd | 1712-1792 | 2551-2648 | 81 x 98 | 2432 | 28x47 at [1722,2558], 562 px; 7x13 at [1726,2564], 60 px |
| 9 | 4th | 1796-1868 | 2561-2627 | 73 x 67 | 2420 | 45x41 at [1813,2573], 1334 px; 14x11 at [1806,2611], 60 px |
| 10 | 1st | 1434-1559 | 2665-2754 | 126 x 90 | 2997 | none |
| 10 | 2nd | 1584-1663 | 2682-2764 | 80 x 83 | 2782 | none |
| 10 | 3rd | 1693-1775 | 2666-2755 | 83 x 90 | 2410 | 16x42 at [1714,2677], 294 px; 12x32 at [1704,2679], 268 px |
| 10 | 4th | 1780-1872 | 2679-2746 | 93 x 68 | 2630 | 72x45 at [1792,2691], 2170 px |

Row 9's words span x1464-1868 and row 10's x1434-1872. The scan was x1360-2060,
limited vertically to each row's own ink band - y2551-2648 for row 9 (the extent
of its four groups) and y2665-2764 for row 10 - so that a neighbouring row's
descender cannot be counted as this row's ink. In those windows row 9 holds
11,199 blue px and row 10 10,935, and every one of them lies inside the four
letter groups: 0 px outside the span on either row, 0 px in the left margin
(x1360-1463 / x1360-1433), 0 px in the right margin up to the printed column
rule at x2067 / x2071. The gaps between the groups are 24, 16 and 3 px in row 9
and 24, 29 and 4 px in row 10, and hold no ink except the mark noted below.

Broadening the window upward does pick up ink, and it is not this row's: at
x1689-1729, y2500-2551 there is a 41x52 component of 928 px, the bottom of row
8's words cell, crossing the 8/9 rule (the same crossing that gives the 29-px
rule run at x1700 recorded above; a second fragment of it, 17x10 at x1650-1666,
y2515-2524). It was excluded by measurement, not by eye. One earlier, wider
window over row 9 also reported 5 px at x1526-1530, y2664 - the top of row 10's
Z, i.e. the next row, 1 px above this row's band.

Two marks inside row 10's own band are not letters and were excluded from the
count, recorded here rather than silently dropped:

- row 10: 92 px at [1667,2689,12,15] and 24 px at [1680,2687,12,3], both in the
  29-px gap between E and R - a single stray mark broken into two components,
  below the cap line and touching neither letter.

Row 9 has no such mark inside its band; its only near-miss is the row-8 ink
described above.

Printed party cells (grey < 150, components >= 100 px):

| pos | letters | x | letter widths x heights | counters | gaps |
|-----|---------|---|-------------------------|----------|------|
| 9 | 3 | 587-711 | 45x60, 35x59, 35x57 | 10x18 (97 px), 18x20 (203 px), 16x17 (203 px) | 5, 5 px |
| 10 | 2 | 611-689 | 38x58, 34x57 | 20x16 (241 px) and 19x17 (192 px) in the first; 17x15 (196 px) in the second | 7 px |

Both party cells also return flat slabs 7-12 px tall and 45-307 px wide, sitting
on the rules: y2545-2556 in row 9 (four of them, at x500, x580, x633 and x827),
and y2665-2676 plus one at y2783-2790 in row 10 (three, at x500, x582 and x690).
These are the printed rules crossing the cell, not letters: a slab is 7-12 px
against a letter's 57-60 px, and each sits on a fitted rule (8/9 at y2545-2554
in that x range, 9/10 at y2665-2673, 10/11 at y2783-2793). They were excluded
from the letter count.

## Glyph checks

Row 9, first figure: one closed oval at 72x69 with a single full counter 57x49
holding 2,025 px, plus a 20x20 sliver holding 114 px where the pen doubled the
upper-left wall as the loop starts. The run profile is one 6-px run at the crown
(x1055), four runs at 25% (the doubled wall and its sliver: 7, 12, 1 and 8 px),
two runs at mid and three-quarter height (15 + 3 px, 10 + 3 px, the second run
the thin right wall), and one 3-px run at the base, at x1050 - left of the
glyph's centre. Nothing leaves the loop above or below. It is a 0: a 9 would
still carry its stem on the right at the base, a 6 would carry its counter at
the bottom rather than the top, and an 8 would carry two counters of a size. Its
best zero score is 0.666 (position 8's first figure) against 0.266 for
position 6's 9.

Row 9, second figure: one closed oval at 72x56 with a single counter 58x41
holding 1,747 px, a 13-px crown run at x1160, two walls at 25%, 50% and 75% (9+9,
8+8, 6+19 px), and a 15-px base run at x1141. No stem outside the loop, one
counter: a 0. Its best zero score is 0.618 (position 3's second figure).

Row 10, first figure: one closed oval at 88x59 with a single counter 67x42
holding 2,180 px, a 22-px crown run at x1098, two walls at 25%, 50% and 75% (23+14,
11+10, 13+14 px) and a 14-px base at x1086. No stem above or below, one counter:
a 0. Its best zero score is 0.702 (position 3's second figure) and 0.686 against
two others.

Row 10, second figure: one closed oval at 81x53 with a single counter 56x35
holding 1,563 px plus a 6x13 sliver holding 53 px, where the pen doubled the left
wall - at 25% and 50% the profile shows three runs (13+3+14 and 8+7+7 px), the
middle run being the doubled wall's inner stroke, and at 75% two runs. One
counter, no stem outside the loop: a 0. Its best zero score is 0.686.

Four glyphs, one reading: two closed single-counter ovals per row, both rows
`00`. The negative scores are not close: 0.107-0.323 for the 9, 4 and 7, and
0.231-0.434 for the bare 1s, against 0.391-0.702 for the zeros. The bare-1
comparison is the weakest discriminator on this sheet because a normalised thin
stroke resized to 64x64 spreads into a blob; the counter count and the run
profiles, not the 1-IoU, are what separate a 0 from a 1 here, and neither glyph
is a stroke of constant width at any height (every glyph has two or more runs
through the middle).

Words, row 9: four separate groups for four letters, with no letter joined to
another, and the same pixels measured at 1:1 give one or two runs through every
height of every letter - none is a bare stroke. Z (118x81): 8 ink px in its top
row y2568, a 35-px run at quarter height y2587, a 17-px run at mid height y2607
on the diagonal, a 99-px run at y2627 and its widest run, 100 px, at y2628 on
the bottom bar, no counter. E (90x74): a 13-px run at y2586 (the stem), a 78-px
run at y2599 and a 71-px run at y2605 (top and middle bars), a 15-px run at
y2623, 3 ink px in its bottom row, no counter. R (81x98): runs of 11, 10 and
21 px at y2574, y2599 and y2623, widest 34 px at y2615, counters 28x47 (562 px)
and 7x13 (60 px), a leg reaching y2648 - level with Z's bottom bar and 21 px
below O's - which makes it the tallest group of the four. O (73x67): runs of 23,
15 and 25 px at y2576, y2593 and y2610, widest 53 px at y2572, one 45x41 counter
holding 1,334 px plus a 14x11 sliver where the right wall is doubled. Z-E-R-O.

Words, row 10: four separate groups. Z (126x90): 23 ink px in its top row
y2665, runs of 15, 11 and 30 px at y2686, y2709 and y2731, widest 88 px at y2674,
14 ink px in its bottom row y2754, no counter. E (80x83): an 11-px run at y2701,
49 px at y2722, 11 px at y2743, widest 78 px at y2752 (its bottom bar), no
counter. R (83x90): runs of 9, 12 and 17 px at y2687, y2710 and y2732, widest
79 px at y2724, counters 16x42 (294 px) and 12x32 (268 px), a leg to y2755.
O (93x68): runs of 36, 12 and 19 px at y2695, y2712 and y2729, widest 71 px at
y2736, one 72x45 counter holding 2,170 px. Z-E-R-O.

The letter count is what makes the word ZERO rather than part of it: four
separate components in each cell, each 67-98 px tall, at four different x ranges,
with no join to decompose and no merged pair. The absence of counters in the
first three groups excludes B, D, P and A; the R's two counters plus its leg
exclude P and B; the O's single counter separates it from 8. The word does not
carry a leading or trailing mark in either row.

Figures and words agree in both rows, and the words were not the source of the
figures: the figures were settled on counters, run profiles and IoU before the
words cell was read (both words cells are in a different column, separated by
the printed rule at x1354/x1355).

Both rows are written entries, so both are PRESENT with a box. Neither cell is
blank; UNREAD is reserved for cells with no ink, and there are none here.

## What sits outside the boxes

Each box was checked against a band 30 px wide on every side, with the flanking
dashes counted separately (`t714_verify.py`, `t714_verify.json`):

| pos | strip | band | blue px | of which dash | unexplained |
|-----|-------|------|---------|---------------|-------------|
| 9 | left | x990-1019 | 21 | 21 | 0 |
| 9 | right | x1198-1227 | 0 | 0 | 0 |
| 9 | above | y2554-2583 | 0 | 0 | 0 |
| 9 | below | y2653-2682 | 0 | 0 | 0 |
| 10 | left | x1030-1059 | 0 | 0 | 0 |
| 10 | right | x1237-1266 | 90 | 90 | 0 |
| 10 | above | y2672-2701 | 0 | 0 | 0 |
| 10 | below | y2761-2790 | 0 | 0 | 0 |

Neither dash overlaps either box (both tested as rectangle intersection: false),
so the 21 px on row 9's left strip and the 90 px on row 10's right strip are the
dashes' own ink where they run into the strip band, not the figures'. The 26-px
and 39-px gaps of row 9 and the 36-px and 16-px gaps of row 10 hold 0 blue px.
Row 9's box stops 6 px above the 9/10 rule (rule top y2658 at x1109, fitted
centre y2660.1) and row 10's 15 px above the 10/11 rule (top y2775 at x1148,
centre y2778.3), so no glyph foot touches a rule on either row. Row 8 was not so
lucky: its foot reaches y2539, inside the 8/9 rule's own band (y2539-2543 at
x1130), which is what the 29-px run at x1700 above records.

## Commands run

Checker, before this ticket (T709 state, eight rows):

    PYTHONPATH= /usr/bin/python3 -m ec8abench.admissibility \
      /home/pierce/work/evidence_t709/manifest_sent3_17_rows_1_8.json \
      --img-dir /home/pierce/work/naijaocr-bench/labels/sentinel3/img --c4

    MANIFEST /home/pierce/work/evidence_t709/manifest_sent3_17_rows_1_8.json  rows=1  sha256=45462ef72173ed8d8e7898479fe8fec999f373b5826413949ba4e59f8c8a3313  images=/home/pierce/work/naijaocr-bench/labels/sentinel3/img  schema=/home/pierce/work/ec8abench/schema/sheet_label.schema.json
    SHEET         C1p   C1f   C2    C3    VERDICT     FIRST  REASON
    sheet_17.jpg  PASS  PASS  PASS  PASS  Admissible  -      all four conditions met
    SUMMARY sheets=1 admissible=1 rejected=0 first_fail:C1p=0 first_fail:C1f=0 first_fail:C2=0 first_fail:C3=0 fail:C1p=0 fail:C1f=0 fail:C2=0 fail:C3=0
    C4 PASS  sheets=1  duplicates=0  cross_set=0  vote_ties=0  no copy in the set: 1 of 1 distinct on sheet_id 1/1, filename 1/1, puCode 0/1, imageUrl 0/1, (lga, ward, puName) 0/1; image bytes hashed for 1, 1 distinct; no collision with 0 already-counted id(s); 0 vote-vector tie(s) across distinct polling units

Checker, after this ticket (ten rows):

    PYTHONPATH= /usr/bin/python3 -m ec8abench.admissibility \
      /home/pierce/work/evidence_t714/manifest_sent3_17_rows_1_10.json \
      --img-dir /home/pierce/work/naijaocr-bench/labels/sentinel3/img --c4

    MANIFEST /home/pierce/work/evidence_t714/manifest_sent3_17_rows_1_10.json  rows=1  sha256=ebc03df1461b23a4b22a1d8e4ba4aac7d196c0df88a6209b7803a074d923e4fa  images=/home/pierce/work/naijaocr-bench/labels/sentinel3/img  schema=/home/pierce/work/ec8abench/schema/sheet_label.schema.json
    SHEET         C1p   C1f   C2    C3    VERDICT     FIRST  REASON
    sheet_17.jpg  PASS  PASS  PASS  PASS  Admissible  -      all four conditions met
    SUMMARY sheets=1 admissible=1 rejected=0 first_fail:C1p=0 first_fail:C1f=0 first_fail:C2=0 first_fail:C3=0 fail:C1p=0 fail:C1f=0 fail:C2=0 fail:C3=0
    C4 PASS  sheets=1  duplicates=0  cross_set=0  vote_ties=0  no copy in the set: 1 of 1 distinct on sheet_id 1/1, filename 1/1, puCode 0/1, imageUrl 0/1, (lga, ward, puName) 0/1; image bytes hashed for 1, 1 distinct; no collision with 0 already-counted id(s); 0 vote-vector tie(s) across distinct polling units

The admissibility manifest is a one-element JSON list holding this record
verbatim.

C2 and C3 detail, read from the checker's own reasons rather than inferred from
the PASS column (`t714_c2_detail.txt`):

    C1p PASS - image bytes in hand: /home/pierce/work/naijaocr-bench/labels/sentinel3/img/sheet_17.jpg, 3072x4096, EMP2920 EMP2920, DateTimeOriginal 2026:08:15 16:47:00, sha256 d7785f9f472a47486f55f1738ec21d18402c7d4e11db8e7bb2fb2a929765731e
    C1f PASS - page read: EC8A header identified, filled rows observed, read_at 2026-12-11T21:05:00Z
    C2  PASS - human transcription evidenced: 1 complete annotation pass(es) (pierce pass 1); 10 of 10 transcribed values carry a bbox
    C3  PASS - full label record: schema-valid against /home/pierce/work/ec8abench/schema/sheet_label.schema.json (0 errors)

WITHHOLD control on the same ten-row record, with row 10's `bbox` removed: the
gate does not pass by construction, it fails on exactly the missing box.

    C2 FAIL - 1 of 10 transcribed values carry no bbox (e.g. rows[9].bbox)
    C3 FAIL - schema-invalid: 1 error(s); first error at rows/9: 'bbox' is a required property

Tests:

    PYTHONPATH= /usr/bin/python3 -m unittest tests.test_c2_contract \
      tests.test_schema tests.test_cli tests.test_known_result \
      tests.test_degenerate_pred tests.test_score_table
    Ran 50 tests in 0.701s
    OK

    make check-scores
    PASS  aggregate sha256 == published constant
    PASS  ec8abench verify accepts the bundled report
    PASS  per-sheet rows reconcile with the aggregate
    PASS  docs/SCORES.md is byte-identical to the regenerated table
    SCORECHECK PASS

The published report hash is unchanged, as it must be: this ticket adds a label
record, not a fixture.

## Record

`docs/evidence/records/SENT3-17.json`: 22689 B -> 30421 B.

    before  cf4a3853661ae31bdc0fa9d1ef601d33a3fa6bdb887fbcee92a686771c94e745
    after   ca71a67a1ac5bb8e145ae84272818e8695946c64b80e8de2395ffaf7d4968c6e

Top-level keys whose bytes changed: `rows`, `notes`, `annotations`, `fields`.
Everything else, including `image`, `context`, `quality`, `checks`, `status`,
`form_read`, `label_version` and `created_at`, is unchanged; positions 1-8
compare equal row by row, dict for dict.

Four keys had to move, and each for a stated reason:

- `rows`: two rows appended, same eight keys as rows 1-8 (`position`, `party`,
  `party_printed`, `votes`, `state`, `bbox`, `ink`, `note`), sorted by position.
- `notes`: one appended paragraph recording this ticket's scope and the three
  method deltas (four-band refit, tight-window rescan, zero-padded `00`). The
  T703, T706, T708 and T709 text above it is untouched. Leaving the old "8 of
  15" would have made the record describe a scope it no longer has.
- `annotations[0]`: `finished_at` 2026-12-11T22:25:17Z -> 2026-12-11T22:42:14Z,
  `minutes` 84.6 -> 101.5, `tool_version` 0.5.0 -> 0.6.0. Same single pass 1
  extended over a fifth sitting, as in T695, T706, T708 and T709. No second pass
  was invented, because no second read happened. The version marks the
  four-band refit and the tight-window rescan, which are changes to the reading
  procedure.
- `fields`: the four entries' `note` said "the party rows were read to position 8
  by T709", which is false now. The note was replaced with the current scope.
  `state` stays UNREAD and `value` stays null in all four; nothing was
  transcribed there and no box was added.

The new boxes were not typed in: each is the union of the measured components in
`t714_rows.json`, and the strip check re-read the same pixels to prove that no
ink of the entry lies outside them.

## Uncertainty

- Edge pixels. The mask threshold is a hard cut, so a glyph edge can move 2-3 px
  between runs on the same pixels. The boxes are the union of whole components at
  1 px minimum size, so they are stable against threshold drift.
- Row 9's first figure has two enclosed pockets: a full 57x49 counter and a
  20x20 sliver of 114 px. The sliver is the doubled upper-left wall, and a
  reader who takes it for an 8's second loop should re-check this glyph first: it
  is one of the two lowest zero-IoU glyphs on the row (0.428, against 0.483-0.666
  for its other seven zero scores). Row 10's second figure has the same artefact
  at 6x13/53 px, and it is the one glyph on this sheet where a bare `1` outscored
  every zero (0.434 against 0.391) - read it on its counter, not its IoU.
- Both rows' words cells were read from 3x crops, letter by letter. The letters
  are separate components, so no join had to be decomposed (unlike row 7, where
  the pen joined Z to E). The four letters are not on one line: row 9's groups
  end at y2648 (Z and R, whose leg reaches it), y2642 (E) and y2627 (O), and
  row 10's at y2764 (E, the lowest), y2755 (R), y2754 (Z) and y2746 (O). That is
  handwriting, not a descender: the R is the tallest group in row 9 (98 px) and
  joint tallest in row 10 (90 px, with the Z).
- Two pieces of ink in the words column were excluded as not letters: the 928 px
  of row 8's own words cell that comes down through the 8/9 rule at
  x1689-1729, y2500-2551, and 92 + 24 px in row 10's E-R gap. In row 9's own
  band there is nothing outside the four letters. If the row-10 mark were a
  punctuation mark the word would still read ZERO, and the figures do not depend
  on the words at all.
- The printed party letters were read from printed ink: three groups (45, 35 and
  35 px wide) on row 9 with one counter in each, two groups (38 and 34 px) on row
  10 where the first carries two counters - a B, not a P or an 8. No in-sheet
  template for these party strings exists: `party_printed` is the reading of the
  cell, and the row's `party` is the candidate name that matches it. The first
  letter's two counters (20x16 and 19x17) are what separate B from P at this
  resolution.
- Both rows were read in one sitting by one annotator, from the full-resolution
  JPEG: the figures as ink masks and component tables at 1:1, the printed party
  from 3x autocontrast crops of the party cell, the words from 3x crops, the
  boxes from a 2x overlay. Nothing here tests inter-annotator agreement.
- `context.form_era` is still E1_2022_governorship for the reason given in the
  T703 note: the schema enum has no 2026 era, and E1 is the governorship member.
- The set manifest's `groundTruthVotes` were not used as a source. No value on
  these two rows was taken from any list: the parties were read from the printed
  cells (3 letters and 2 letters) and the figures from the blue mask, and the
  record was written before the manifest was opened. After the write it was
  opened for comparison only: APP 0 and BP 0, 10 of 10 rows agree
  (`t714_manifest_compare.json`). A mismatch would have been recorded, not
  edited away.

## Manifest compare

`labels/sentinel3/manifest.json` sha256 `75ac609a39000a2ef0b0a195c67a60bdeeb910177eac66475bd25e33ad9ebc9d`,
PU 29/17/01/001. Opened only after the record was written (record sha256 at
compare `ca71a67a...`), for comparison, never as a source:

| pos | party | record | manifest | agree |
|-----|-------|--------|----------|-------|
| 1 | A | 117 | 117 | yes |
| 2 | AA | 0 | 0 | yes |
| 3 | AAC | 0 | 0 | yes |
| 4 | ADC | 2 | 2 | yes |
| 5 | ADP | 1 | 1 | yes |
| 6 | APC | 94 | 94 | yes |
| 7 | APGA | 0 | 0 | yes |
| 8 | APM | 0 | 0 | yes |
| 9 | APP | 0 | 0 | yes |
| 10 | BP | 0 | 0 | yes |

10 of 10 agree. Neither party name was taken from this list: each was read from
the printed letters in its own row (x587-711 in row 9, x611-689 in row 10), by
letter count and counters, and then checked against the 3x crops. The compare
covers positions 1-10; positions 11-15 are unread here whatever the manifest says
about them.

## Evidence files

All in `/home/pierce/work/evidence_t714`; every one re-runnable with
`PYTHONPATH= /usr/bin/python3 <script>`:

| file | what it holds |
|------|----------------|
| `SENT3-17.before_t714.json` | the record as it stood at 8 rows, sha256 `cf4a3853...` |
| `t714_compare.txt` | rows 1-8 before/after, row by row, plus the keys that changed |
| `t714_rules.py`, `t714_rules_refit.json` | the four refitted rules and their window residuals |
| `t714_measure.py`, `t714_measure.json` | wide component scans of both figures and words cells |
| `t714_templates.json` | the eight zero templates and the negative templates with their IoUs |
| `t714_rows.py`, `t714_rows.json` | tight per-entry measurement: entry components, union box, dashes, gaps |
| `t714_crops.py`, `r9_figures.png`, `r10_figures.png`, `r9_words.png`, `r10_words.png`, `r9_party.png`, `r10_party.png`, `rows910_wide.png` | the crops the readings were checked against |
| `t714_verify.py`, `t714_verify.json` | strip tests around each box, dash-overlap tests, words spans |
| `t714_letters.py` | letter-group bounds, counters and gaps for both words and printed party cells |
| `t714_small.json`, `t714_words_span.json` | sub-100 px components and the in-band ink census of both words cells |
| `t714_qc_rows_9_10.jpg` | both boxes drawn back on the page at 2x, with the dashes marked |
| `manifest_sent3_17_rows_1_10.json` | the record wrapped as a one-element list for the checker, sha256 `ebc03df1...` |
| `t714_c2_detail.txt` | the C1-C3 pass lines plus the withhold control's failures |
| `t714_manifest_compare.json` | the post-write manifest comparison, 10 of 10 agree |

## What remains

Positions 11-15 (NNPP, PRP, SDP, YPP, ZLP) are unread, as are the four summary
fields, the accreditation figures and the agent signatures. The sheet still
needs those before `status` can leave INCOMPLETE.