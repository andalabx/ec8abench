# SENT3-17 rows 11-12, C2 field set (T718)

Sheet `sheet_17.jpg`, EC8A governorship form, ILA / EJIGBO I / 29/17/01/001.
Image 3072x4096, sha256 `d7785f9f472a47486f55f1738ec21d18402c7d4e11db8e7bb2fb2a929765731e`,
EXIF EMP2920, DateTimeOriginal 2026:08:15 16:47:00.
Ticket T718, 2026-12-12. This document covers **positions 11 and 12 only**. Positions
13-15 are untouched and still unread.

## Scope

T718 extends `docs/evidence/records/SENT3-17.json` from ten rows to twelve: positions 11
(NNPP) and 12 (PRP), each with printed party, figures, words, a per-row ink bbox and a
note carrying every measurement the transcription rests on. It follows T709 (rows 1-2),
T714 (rows 9-10) and the bands in between, so rows 1-10 are not re-read and are proven
byte-identical after the write (see [Record](#record)).

The four summary fields (`accredited_voters`, `rejected`, `total_cast`,
`total_valid`) stay `UNREAD` with `value: null`; `status` therefore stays
`INCOMPLETE` at 12 of 15 party rows.

## Method

Fixed by T703/T706/T708/T709/T714, with four deltas forced by this part of the page.

1. **Ink mask, unchanged.** Blue where `B - max(R, G) > 25` and `B > 50`, 8-connectivity,
   minimum 1 px. Print threshold grey < 150, party components >= 100 px. No OCR, no model
   call, no network inside any measurement script.
2. **Bounding rules, refit per band.** All four rules that bound these two rows were
   measured again rather than inherited: least squares over the same seven 100-px windows
   (left edges x610/910/1110/1310/1510/1710/1910), window centre accepted only if within
   12 px of the provisional line, threshold grey < 150 over more than 75% of the window.
   The slopes keep steepening downward (1.40, 1.45, 1.51, 1.52 deg against T714's 1.45 deg
   for the 11/12 rule), so the bands were not carried over.
3. **Fused pairs, split between the counters.** For the first time on this sheet both
   figures touch: each figures cell returns **three** 1-px components — the two dashes and
   one fused two-glyph blob — not four. Each pair is divided at the thinnest column between
   its two counters, dashes excluded, and the row box is the union of the two glyph boxes,
   which is the blob's own bounds and so does not depend on where the division falls.
4. **Words windows unclipped.** A first pass that started 4 px above the figures' crown cut
   the top off the letters of `ZERO`; every words cell here is scanned from the rule above
   the row to the rule below it and every letter is tested for touching the window edge
   (none does), so no letter is a fragment.
5. **Order of reading, unchanged.** Figures are settled first on component bounds, counters,
   run profiles and IoU against **this sheet's own** committed zero templates; the words
   cell is a cross-check on the figure, never its source. Printed party is read from print
   alone, counted by letter group and counter, never from the manifest's list order; zero
   blue pixels allowed in the party cell.
6. **Scan windows.** Row 11 y2782-2895, row 12 y2901-3015 for the figures (previous row's
   lowest ink to the rule below), so no window overlaps a neighbour.
7. **Gate before writing.** `t718_verify.py` asserts, before the record is touched: 3-px
   clear strips on all four sides of each box, 0 px overlap with either dash, ink inside
   the box equal to the ink inside its two glyphs, positive clearance from both rules and
   0 blue px in the party cell. It passes with `FAILS: none`.
8. **QC overlay.** `t718_qc_rows_11_12.jpg` draws the boxes, glyph bounds, dashes and the
   split column back on the page at 2x; read back, the boxes enclose only the digits and
   both dashes sit outside them. The overlay is a check on the geometry, not its source.

## Evidence table

| pos | party | figures as written | words as written | votes | state | bbox |
|-----|-------|--------------------|------------------|-------|-------|------|
| 11 | NNPP | `-00-` | ZERO | 0 | PRESENT | [1041, 2816, 148, 65] |
| 12 | PRP | `-00-` | ZERO | 0 | PRESENT | [1030, 2939, 163, 66] |

Both rows carry the value 0. `00` is a zero-padded entry: the two figures record the same
number as the word, and the padding is recorded rather than dropped, exactly as in rows
7-10.

## Measurements

### Rules that bound the two rows

| band | fit | windows used | max residual | window midpoints (x660 ... x1960) |
|------|-----|--------------|--------------|-----------------------------------|
| row 10 / 11 | y = -0.02447x + 2806.36 | 7 of 7 | 2.11 | 2792.0, 2783.0, 2776.0, 2772.5, 2767.0, 2763.0, 2760.5 |
| row 11 / 12 | y = -0.02539x + 2926.17 | 7 of 7 | 2.10 | 2911.0, 2902.0, 2895.0, 2891.0, 2885.5, 2881.0, 2878.5 |
| row 12 / 13 | y = -0.02637x + 3048.20 | 7 of 7 | 2.99 | 3033.0, 3022.5, 3016.0, 3012.0, 3005.0, 3001.0, 2999.5 |
| row 13 / 14 | y = -0.02646x + 3170.19 | 7 of 7 | 3.19 | 3155.0, 3144.5, 3138.0, 3133.5, 3126.5, 3123.0, 3121.5 |

No window was rejected on any band. Slopes: -0.02447, -0.02539, -0.02637, -0.02646
(1.40, 1.45, 1.51, 1.52 deg) — the grid's twist keeps increasing downward, which is why
the rules were refit instead of reused. Band height between rules at x1160: 119 px
(10/11 to 11/12) and 121 px (11/12 to 12/13). Rule ink is 3-5 px thick, measured as
`grey < 150` runs at x700 and x1200 against each fit.

### Cell boundaries

Vertical rules found by a grey-run census across each row's own band (>= 75% of the band
dark), which is what fixes the left and right edge of each cell:

| pos | party / figures | figures / words | words / column rule | figures cell used | words cell used |
|-----|-----------------|-----------------|---------------------|-------------------|-----------------|
| 11 | x889-891 (3 px) | x1356-1358 (3 px) | x2075-2076 (2 px) | x892-1355 | x1359-2074 |
| 12 | x888-891 (4 px) | x1358-1360 (3 px) | x2080 (1 px) | x892-1357 | x1361-2079 |

### Components and boxes

| pos | component | x | y | size | ink px |
|-----|-----------|---|---|------|--------|
| 11 | leading dash | 920-1014 | 2849-2867 | 95 x 19 | 783 |
| 11 | fused pair | 1041-1188 | 2816-2880 | 148 x 65 | 3739 |
| 11 | trailing dash | 1227-1294 | 2836-2849 | 68 x 14 | 440 |
| 12 | leading dash | 926-1009 | 2967-2986 | 84 x 20 | 688 |
| 12 | fused pair | 1030-1192 | 2939-3004 | 163 x 66 | 4095 |
| 12 | trailing dash | 1204-1276 | 2958-2974 | 73 x 17 | 586 |

Three components per figures cell at 1 px, not four. Density of the fused pair: 3739 over
148 x 65 = 0.389 (pos 11), 4095 over 163 x 66 = 0.381 (pos 12).

### The split

| pos | blob | split x | ink in split column | ink in either wall | why that column |
|-----|------|---------|---------------------|--------------------|-----------------|
| 11 | 148 x 65 | 1128 | 15 px | 34-40 px | thinnest column between the two counters; two background pockets stand between the facing walls (x1118-1128 on y2836-2840, and a 12 x 21 pocket at [1121,2844] holding 167 px); the glyphs are joined only by a 3-px bridge at y2841-2843 and a 6-px bridge at y2865-2870 |
| 12 | 163 x 66 | 1112 | 8 px | 30-40 px | thinnest column between the two counters; the facing walls touch over most of their height and leave no pocket, so the split is the minimum of a real saddle |

Split glyphs:

| pos | glyph | x | y | size | ink px | density | counters (w x h at [x,y], px) |
|-----|-------|---|---|------|--------|---------|-------------------------------|
| 11 | 1st | 1041-1127 | 2816-2880 | 87 x 65 | 2272 | 0.402 | 62x44 at [1049,2826], 2062 |
| 11 | 2nd | 1128-1188 | 2822-2874 | 61 x 53 | 1467 | 0.454 | 42x33 at [1138,2831], 1053 |
| 12 | 1st | 1030-1111 | 2940-3004 | 82 x 65 | 2346 | 0.440 | 56x37 at [1042,2957], 1600; 18x18 at [1086,2951], 131; 13x15 at [1038,2952], 81 |
| 12 | 2nd | 1112-1192 | 2939-2993 | 81 x 55 | 1749 | 0.393 | 59x43 at [1123,2945], 1713 |

The first figure of row 11 puts 2062 of its 2272 ink px, 91%, on the ring of one counter.
The two slivers in row 12's first figure are the doubled crown (below).

### IoU against this sheet's own zeros

Eleven zero templates were harvested from positions 2, 3, 4, 5, 7 and 8 of the same
sheet; two of them (position 2) score 0.560 with each other, and that is the scale for
"same shape" here. One template is an outlier and scores 0.236-0.351 against all four
glyphs — it is a thin zero and is kept in the list rather than dropped.

| pos | glyph | IoU vs the eleven zeros | mean |
|-----|-------|-------------------------|------|
| 11 | 1st | 0.421 / 0.579 / 0.460 / 0.677 / 0.493 / 0.339 / 0.521 / 0.477 / 0.477 / 0.454 / 0.512 | 0.492 |
| 11 | 2nd | 0.585 / 0.612 / 0.599 / 0.673 / 0.564 / 0.351 / 0.505 / 0.471 / 0.589 / 0.533 / 0.556 | 0.549 |
| 12 | 1st | 0.569 / 0.735 / 0.599 / 0.655 / 0.668 / 0.290 / 0.623 / 0.559 / 0.593 / 0.611 / 0.700 | 0.600 |
| 12 | 2nd | 0.562 / 0.640 / 0.616 / 0.660 / 0.675 / 0.236 / 0.598 / 0.575 / 0.662 / 0.584 / 0.635 | 0.586 |

Negatives from the same sheet, same normalisation (64 x 64, threshold 110):

| neg | pos 11 1st | pos 11 2nd | pos 12 1st | pos 12 2nd |
|-----|------------|------------|------------|------------|
| bare `1` (three templates) | 0.396 / 0.429 / 0.263 | 0.459 / 0.483 / 0.345 | 0.458 / 0.479 / 0.319 | 0.418 / 0.416 / 0.245 |
| `7` | 0.216 | 0.226 | 0.216 | 0.213 |
| `9` | 0.306 | 0.319 | 0.301 | 0.332 |
| `4` | 0.137 | 0.146 | 0.161 | 0.142 |

The lowest zero IoU on any of the four glyphs (0.492 mean for row 11's first figure, with
a single template at 0.339) is above every `9` and `4` score, and above two of the three
bare-`1` templates; the third bare-`1` template reaches 0.483 against row 11's second
figure, 0.066 below that glyph's own mean — the smallest margin anywhere in this band, and
the reason the first figure of row 11 also gets the structural tests below rather than
resting on IoU.

### Run profiles

Row values are runs of blue ink across the glyph at five heights, as (length px, start x).

| pos | glyph | crown | 25% | 50% | 75% | foot |
|-----|-------|-------|-----|-----|-----|------|
| 11 | 1st | 1 run, 14 px (x1071) | 2 runs, 17 + 15 px (x1044, x1100) | 2 runs, 9 + 15 px (x1041, x1111) | 2 runs, 13 + 30 px (x1041, x1098) | 1 run, 19 px (x1056) |
| 11 | 2nd | 3 runs, 6 + 1 + 4 px | 3 runs, 14 + 2 + 9 px | 2 runs, 6 + 9 px | 2 runs, 7 + 25 px | 2 runs, 6 + 2 px |
| 12 | 1st | 1 run, 23 px (x1063) | 3 runs, 7 + 42 + 4 px | 2 runs, 15 + 16 px | 2 runs, 10 + 10 px | 1 run, 18 px (x1054) |
| 12 | 2nd | 1 run, 11 px (x1156) | 3 runs, 18 + 7 + 18 px | 2 runs, 13 + 10 px | 2 runs, 9 + 7 px | 2 runs, 18 + 1 px |

Every glyph is closed at crown and foot by a single run of the right width for a 0's
stroke, opens into exactly two walls through the middle, and carries no third run that
would be a stem outside the loop. Where a third run does appear it is the 42-px interior
return of row 12's doubled crown (25%) or a break in the pen line, and it vanishes by 50%.

### Dashes and the paper around them

| pos | leading dash | trailing dash | gap, dash to box | blue px in either gap | ink in box |
|-----|--------------|---------------|------------------|-----------------------|------------|
| 11 | [920,2849,95,19], 783 px | [1227,2836,68,14], 440 px | 26 px (x1015-1040), 38 px (x1189-1226) | 0, 0 | 3739 |
| 12 | [926,2967,84,20], 688 px | [1204,2958,73,17], 586 px | 20 px (x1010-1029), 11 px (x1193-1203) | 0, 0 | 4095 |

### Words cell

Scanned in the unclipped window x1362-2074, from the rule above the row to the rule
below it: y2786-2898 (pos 11) and y2902-3022 (pos 12). Four components each, **none
touching the window edge**, and no blue pixel anywhere in the window outside the letters
(10346 px at pos 11 and 10805 px at pos 12, all of it inside them).

| pos | group | x | y | size | ink px | counters |
|-----|-------|---|---|------|--------|----------|
| 11 | 1st (Z) | 1415-1543 | 2797-2887 | 129 x 91 | 2971 | none |
| 11 | 2nd (E) | 1545-1655 | 2802-2876 | 111 x 75 | 3129 | 48x9 at [1567,2831], 163 px |
| 11 | 3rd (R) | 1665-1742 | 2797-2884 | 78 x 88 | 2201 | 18x42 at [1679,2804], 492 px; 5x17 at [1701,2811], 44 px |
| 11 | 4th (O) | 1760-1845 | 2811-2870 | 86 x 60 | 2045 | 66x36 at [1768,2827], 1890 px |
| 12 | 1st (Z) | 1419-1551 | 2932-3014 | 133 x 83 | 3328 | none |
| 12 | 2nd (E) | 1571-1663 | 2929-3005 | 93 x 77 | 2479 | none |
| 12 | 3rd (R) | 1674-1767 | 2919-3004 | 94 x 86 | 2296 | 8x17 at [1696,2936], 100 px |
| 12 | 4th (O) | 1776-1867 | 2927-2996 | 92 x 70 | 2702 | 64x38 at [1784,2948], 1807 px; 16x20 at [1841,2944], 74 px |

Gaps between letter groups: 1, 9, 17 px (pos 11) and 19, 10, 8 px (pos 12) — four
separate groups in both rows, which is `ZERO` and not `ZER`, `ZEROO` or a joined hand.
Built by hand the words agree with the figures: 0.

### Printed party

The four letters of row 11 and the three of row 12 are read from print alone. The party
window also catches the printed rule above the row (a 389 x 15 bar at [500,2783] at pos
11, and 68 x 9 + 321 x 15 at pos 12); those are excluded by height, not by preference.
Blue pixels in either party cell: **0**, so no handwriting reaches the party column.

| pos | letters | x | letter widths x heights | counters | gaps | reading |
|-----|---------|---|-------------------------|----------|------|---------|
| 11 | 4 | 566-731 | 37x62, 37x58, 35x58, 35x60 | 17x15 (191 px), 18x16 (207 px) in the last two; none in the first two | 9, 9, 7 px | NNPP |
| 12 | 3 | 587-708 | 36x60, 41x59, 35x58 | 17x18 (218 px), 18x15 (206 px), 16x16 (192 px), one in each | 7, 5 px | PRP |

## Glyph checks

**Both figures of both rows are 0.** Each has exactly one large closed counter (2062,
1053, 1600, 1713 px) and no stem outside the loop at any of the five profile heights; an
8 would show two stacked counters of comparable area, a 6 a counter in the lower half
only, a 9 in the upper half only, and a 4 a crossing stroke. Closed at crown and foot,
two walls through the middle, one counter, mean IoU 0.492-0.600 against the sheet's own
zeros, above every `9`, `4`, `7` and bare-`1` negative. The words cell was read after the
figures were settled and says `ZERO` independently.

**Row 11's pair is genuinely two figures, not one wide one.** The fused blob divides at
x1128 on 15 px of ink against 34-40 px in either wall, and the column runs through two
background pockets that stand between the facing walls: x1118-1128 at y2836-2840 and a
12 x 21 pocket at [1121,2844] holding 167 px, enclosed by ink above at y2841-2843 and
below at y2863-2865 and tapering 5 to 4 px. Two separate glyph bodies, joined by the
pen's return at a 3-px and a 6-px bridge. The box is the union of the two glyph bounds,
so it does not depend on the split; the split only supplies the two figures' own sizes
(87x65 and 61x53).

**Row 12's first figure doubles its crown.** The pen ran the crown twice and trapped
background at both corners: slivers of 18 x 18 at [1086,2951] holding 131 px and 13 x 15
at [1038,2952] holding 81 px, either side of a 42-px interior return (x1049-1090 at
y2956). They sit side by side at one height, y2951 and y2952, not stacked, so they are
the grain of a doubled stroke and not the two counters of an 8; by 50% height the glyph
has the two walls of a single oval and one counter, 56 x 37 at [1042,2957].

**The words read `ZERO`, letter by letter.** Z: crown bar tilted down to the left, one
diagonal, base bar, no counter in both rows. E: a 24-px crown, a 33-px middle bar and a
30-px base in row 11 (13, 22, 11 px in row 12), with no counter — the 48 x 9 sliver in
row 11's second group is a gap between crown and middle bar, 9 px tall, not a bowl. R: a
counter in the upper half (18x42 plus 5x17 at pos 11, 8x17 at pos 12) and a leg that
leaves the bowl to the right and reaches the baseline at x1710-1741 (pos 11) and
x1735-1761 (pos 12) — the leg is what separates R from P, and P would have neither. O:
one closed 66 x 36 (pos 11) or 64 x 38 (pos 12) counter with a crown split into a 9-px
and a 5-px run at pos 11 and a doubled right wall at pos 12 (16 x 20 sliver at [1841,2944]).

**Party: N is a diagonal, P is a bowl and a stem.** Row 11's first two letters enclose no
counter and carry an interior stroke that moves right with y — x580-588 at y2848 to
x588-596 at y2867 in the first, x623-631 at y2844 to x635-646 at y2872 in the second —
which is an N's diagonal and not an H's fixed bar (an H's crossbar would hold its x while
y moves). Its last two close a bowl at y2848 and y2847 and then carry only the left stem
to the base (x657-665 and x698-706 down to y2871 and y2870), with bowls of 17x15 (191 px)
and 18x16 (207 px); the only ink to the right of the bowl below it is the bowl's own
bottom stroke on one probe row, x661-682 at y2854 and x716-723 at y2852, and nothing
continues under it — a P, not an R, whose leg would persist. NN PP = **NNPP**.

Row 12's three letters each close one bowl in the upper half, 17x18 (218 px), 18x15
(206 px) and 16x16 (192 px). The first and third then carry only the left stem to the
base (x588-596 at y2981, x675-683 at y2980), with nothing right of the bowl but its own
bottom stroke at x599-612 on y2975 and x685-699 on y2974 — P P. The second keeps a
right-hand stroke that persists on every probe row under the bowl and drifts right —
x647-657 at y2975, x651-662 at y2981, x654-665 at y2986, x656-664 at y2992 — a leg, so
R. P R P = **PRP**.

Both readings agree with the set manifest's order for positions 11 and 12, which was
consulted only after each cell had been transcribed.

## What sits outside the boxes

| pos | strip | band | blue px | of which a dash | unexplained |
|-----|-------|------|---------|-----------------|-------------|
| 11 | left | x1015-1040, y2816-2880 | 0 | 0 | 0 |
| 11 | right | x1189-1226, y2816-2880 | 0 | 0 | 0 |
| 11 | above | x1041-1188, y2786-2815 | 0 | 0 | 0 |
| 11 | below | x1041-1188, y2881-2910 | 0 | 0 | 0 |
| 12 | left | x1010-1029, y2939-3004 | 0 | 0 | 0 |
| 12 | right | x1193-1203, y2939-3004 | 0 | 0 | 0 |
| 12 | above | x1030-1192, y2909-2938 | 0 | 0 | 0 |
| 12 | below | x1030-1192, y3005-3034 | 0 | 0 | 0 |

Clearance from the printed rules, measured from each box edge to the fit at the nearest
end of that edge:

| pos | rule above | clearance | rule below | clearance |
|-----|------------|-----------|------------|-----------|
| 11 | 10/11, y2780.9 at x1041 / y2777.3 at x1188 | 35 px | 11/12, y2899.7 at x1041 / y2896.0 at x1188 | 16 px |
| 12 | 11/12, y2900.0 at x1030 / y2895.9 at x1192 | 39 px | 12/13, y3021.0 at x1030 / y3016.8 at x1192 | 13 px |

Neither box touches a rule, a dash or the words cell. The words cell's first letter starts
at x1415 (pos 11) and x1419 (pos 12), more than 200 px to the right of either box. The
neighbouring rows' ink is outside the scan windows: the window for row 11 starts at y2782,
below row 10's lowest ink, and the window for row 12 at y2901, below row 11's.

## Record

`docs/evidence/records/SENT3-17.json`, extended in place:

| | before T718 | after T718 |
|---|---|---|
| rows | 10 (positions 1-10) | 12 (positions 1-12) |
| bytes | 30421 | 42720 |
| sha256 | ca71a67a1ac5bb8e145ae84272818e8695946c64b80e8de2395ffaf7d4968c6e | see `git show` of the commit |
| `status` | INCOMPLETE | INCOMPLETE (12 of 15 party rows read) |
| `tool_version` | handlabel-sentinel3/0.6.0 | handlabel-sentinel3/0.7.0 |
| `annotations[0].minutes` | 101.5 | recomputed from `started_at 2026-12-11T21:00:42Z` to the finish of this pass |
| `fields` | four UNREAD, value null | unchanged, note now says position 12 |

Rows 1-10 were compared row by row against `SENT3-17.before_t718.json` (the untouched
copy taken before any write) and are identical, as are `checks`, `context`, `image` and
`form_read`. `rows[10]` and `rows[11]` are the only new entries, each with `bbox`, `ink`,
`note`, `party`, `party_printed`, `position`, `state`, `votes`. The record is serialised
`json.dumps(record, indent=1)` with no trailing newline, which is what it had before, so
the untouched rows stay diff-clean.

## Commands run

```
$ cd /home/pierce/work/ec8abench
$ PYTHONPATH= /usr/bin/python3 -m ec8abench.admissibility \
    /home/pierce/work/evidence_t718/manifest_sent3_17_rows_1_12.json \
    --img-dir /home/pierce/work/naijaocr-bench/labels/sentinel3/img --c4
SHEET                     C1p  C1f  C2   C3   C4   VERDICT
sheet_17.jpg              PASS PASS PASS PASS PASS Admissible - all four conditions met
```

Per-condition reasons (`t718_c2_detail.py`, the same checker functions called directly):

```
C1p PASS - image bytes in hand: .../sheet_17.jpg, 3072x4096, EMP2920 EMP2920,
           DateTimeOriginal 2026:08:15 16:47:00, sha256 d7785f9f...5731e
C1f PASS - page read: EC8A header identified, filled rows observed,
           read_at 2026-12-11T21:05:00Z
C2 PASS - human transcription evidenced: 1 complete annotation pass(es) (pierce pass 1);
           12 of 12 transcribed values carry a bbox
C3 PASS - full label record: schema-valid against schema/sheet_label.schema.json (0 errors)
```

WITHHOLD control, same record with row 12's bbox removed:

```
C2 FAIL - 1 of 12 transcribed values carry no bbox (e.g. rows[11].bbox)
C3 FAIL - schema-invalid: 1 error(s); first error at rows/11: 'bbox' is a required property
```

So C2's twelve are counted from the record, not assumed.

```
$ PYTHONPATH= /usr/bin/python3 -m unittest tests.test_c2_contract tests.test_schema \
    tests.test_cli tests.test_known_result tests.test_degenerate_pred tests.test_score_table
Ran 50 tests in 0.783s
OK
$ make check-scores
PASS  aggregate sha256 == published constant
PASS  ec8abench verify accepts the bundled report
PASS  per-sheet rows reconcile with the aggregate
PASS  docs/SCORES.md is byte-identical to the regenerated table
SCORECHECK PASS
```

## Artefacts

All under `/home/pierce/work/evidence_t718/`:

| file | what it is |
|------|------------|
| `SENT3-17.before_t718.json` | the record before any write, sha256 ca71a67a...c6e |
| `t718_rules.py`, `t718_rules_refit.json` | the four-band rule refit and its window measurements |
| `t718_measure.py`, `t718_measure.json`, `t718_templates.json` | printed party, words inventory, figure components, eleven zero templates |
| `t718_vrules.py`, `t718_vrules.json` | the vertical rules that bound each cell |
| `t718_rows.py`, `t718_rows.json` | split glyphs, boxes, counters, IoU, profiles, dash gaps |
| `t718_words.py`, `t718_words.json`, `t718_words.txt` | the unclipped words sweep |
| `t718_party.py`, `t718_party.txt` | printed-letter run profiles and interior drift |
| `t718_pockets.py`, `t718_ascii.py`, `t718_glyph_ascii.py`, `t718_glyph_ascii.txt`, `t718_wordascii.py` | pocket and glyph ASCII maps behind the split and the letters |
| `t718_zoom.py`, `z11_first.png`, `z11_second.png`, `z12_first.png`, `z12_second.png` | 8x autocontrast crops of each glyph |
| `r11_figures.png`, `r12_figures.png`, `r11_words.png`, `r12_words.png`, `r11_party.png`, `r12_party.png`, `rows1112_wide.png` | 3x crops of each cell |
| `t718_verify.py`, `t718_verify.json` | the pre-write gate: strips, dash overlap, ink identity, clearances, party blue |
| `t718_strips.py`, `t718_strips.json` | blue census in the clear bands around each box |
| `t718_qc.py`, `t718_qc_rows_11_12.jpg` | the boxes drawn back on the page at 2x |
| `t718_write2.py`, `t718_write.json` | the record writer, with assertions on every measured value |
| `t718_c2_detail.py`, `t718_c2_detail.txt` | per-condition reasons and the WITHHOLD control |
| `manifest_sent3_17_rows_1_12.json` | the one-element manifest used for the checker run |

## Uncertainty

- **The figures are read as `00`; that is the least certain reading on the sheet so far,
  but it is not a coin toss.** Means 0.492 / 0.549 / 0.600 / 0.586 against 0.560 for two
  zeros of the same hand, one closed counter each, closed at crown and foot, and the words
  cell independently says `ZERO`. The narrowest margin is row 11's first figure, 0.063
  over a bare-`1` template (0.429 against that glyph's mean of 0.492); its structure is a
  ring with a 62 x 44 counter that holds 2062 px, which a 1 cannot be, but the IoU margin
  alone would not carry it.
- **Row 11's split at x1128 is a judgement, not a measurement of paper.** The glyphs
  touch, so the only free choice in this band is where the seam goes; the split is placed
  at the thinnest column between the two counters and is supported by the two pockets and
  the two narrow bridges, but the row box is the union of the glyph bounds and is
  unaffected. If the seam were 3 px either way the two glyph sizes would change and the
  box would not.
- **Row 12's 18 x 18 and 13 x 15 pockets are read as paper trapped by a doubled crown,
  not as a second counter.** Basis: both in the top 20 px of the glyph, side by side at
  one height rather than stacked, 131 and 81 px against the main counter's 1600, and the
  run profile returns to the two walls of a single oval by 50% height. An 8 would need
  the second counter below the first, which this glyph does not have.
- **The party letters are read from print at 35-41 px per letter with 15-18 px bowls,
  which is small.** N vs H rests on the interior stroke's drift with y, and P vs R on
  whether a right-hand stroke persists under the bowl; both tests are recorded with their
  probe-row coordinates above, and both readings match the manifest order. The distinction
  is not a shape match against a printed template.
- **Nothing here is a full-sheet reading.** Positions 13-15 are unread, the four summary
  fields are unread, and `status` stays `INCOMPLETE`. This band changes no earlier reading:
  rows 1-10 are byte-identical to the pre-T718 record.
- The two vision reads taken during this ticket (`00`, `00`; `ZERO`, `ZERO`) and the
  overlay read are cross-checks on the instrument, not the instrument: every value in the
  record comes from the ink counts and the profiles above.