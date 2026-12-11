# SENT3-17 rows 7-8, C2 field set (T709)

Artifact: `docs/evidence/records/SENT3-17.json`
Image: `/home/pierce/work/naijaocr-bench/labels/sentinel3/img/sheet_17.jpg`
3072 x 4096, sha256 `d7785f9f472a47486f55f1738ec21d18402c7d4e11db8e7bb2fb2a929765731e`

## Scope

Rows 7 and 8 only (printed S/N 7 APGA, 8 APM), added to the six rows T703, T706
and T708 read. The record now carries positions 1-8 with the same field set;
positions 9-15 are still unread and the four summary fields are still UNREAD
with `value: null`, so `status` stays INCOMPLETE (8 of 15 party rows read).
Rows 1-6 were not touched: they compare equal row by row before and after this
ticket (`/home/pierce/work/evidence_t709/t709_compare.txt`).

## Method

1. The row rules were refitted per band for all three rules that bound these two
   rows (6/7, 7/8, 8/9), not carried forward, because the printed grid's twist
   keeps increasing as it descends: the slopes go -0.01835, -0.01990 and
   -0.02146, i.e. 1.05, 1.14 and 1.23 degrees, against T708's -0.01816 and
   -0.01988 for the same region. Each rule was measured as a line in seven
   100-px windows with left edges at x610, 910, 1110, 1310, 1510, 1710 and 1910
   and fitted by least squares.
2. A window whose candidate centre fell more than 12 px off the provisional line
   was rejected rather than fitted. The x1460-1560 window on the 7/8 rule
   returned nine candidates, the most of any window, because the handwriting of
   row 7's words cell crosses that rule there; dropping it leaves six windows for
   that band and residuals of 0.76-0.90 px on all three.
3. The rule threshold stayed at T708's setting, grey < 150 over more than 75% of
   the window: a printed rule spans the whole window, a stroke does not.
4. Vertical rules re-measured for these bands: x889-891 (party | figures) and
   x1350-1352 (figures | words) with the column rule at x2058-2059 for row 7, and
   x889-891, x1351-1353 and x2062-2063 for row 8. The figures cell is therefore
   x892-1349 in both rows, and the whole sweep was run over exactly that.
5. Ink mask unchanged from T703, T706 and T708: blue where `B - max(R,G) > 25`
   and `B > 50`, 8-connectivity components, minimum size 1 px. The sweep returns
   five components in row 7 and four in row 8.
6. Row 7's five are: the leading dash, the first figure, the second figure, the
   trailing dash, and two marks that are not part of the entry - a 1-px component
   at (1104,2310) and a 9x17 component at x1172-1180, y2310-2326. The second of
   those is the foot of row 6's `4`, committed by T708 (its `.note` says the 4's
   stem reaches y2326); the first is a print speck, its colour (68,53,94) sitting
   just over the mask threshold (B - max(R,G) = 26) and its position exactly on
   the 6/7 rule, whose fitted centre at x1104 is y2308.4. Both were excluded from
   the box on those grounds, and the exclusion is recorded here rather than
   silently dropped.
7. Row 7's trailing dash is fused to the second figure: ink physically joins them
   at y2367-2373, and a gap test returns 0 px of separation with the dash's whole
   225 px inside the box. The boundary was therefore taken from column structure
   instead of from a gap: the second figure's right wall is a 6-px-wide
   full-height stroke at x1242-1247 (vertical runs 36, 34, 33, 30, 27 and 25 px),
   while the dash beside it is a flat 5-10 px band across 66 px, so the box ends
   where the wall ends, at x1249. Column tables are in `t709_words7.txt`.
8. The box was measured on the **unclipped** mask and then re-measured below the
   band, because row 8's first figure was cut by its band: the trial box stopped
   at y2536 and the component truly runs to y2539. Measured on the unclipped
   mask, its foot tapers over three more rows (18 px at y2539), and the printed
   rule below (fitted centre 2540.1 at x1200) carries its grey ink at y2538-2541
   without tripping the blue mask in that cell, so the last rows are the glyph's
   own ink. The bands located the entries; they did not bound them.
9. Each figure was read from its own structure: component bounds, enclosed
   counters (background regions not touching the crop border), a run profile down
   the glyph, and IoU against this sheet's own templates - position 2's two
   closed ovals for a zero, and, for the negative checks, position 1's bare `1`s
   and `7` and position 6's `9` and `4`. The two zero templates score 0.615 with
   each other, which sets the scale for "same shape".
10. Each words cell was read from a 3x autocontrast crop, with its component
    inventory measured separately as a check on the letter count. The words were
    used only as a cross-check on the figures, never as their source.
11. The printed party was read from the printed ink alone (grey < 150,
    components >= 100 px) and counted by letter group and by counter, not taken
    from the set manifest's list order. Neither party cell holds a single blue
    (handwriting) pixel, so the printed reading is not contaminated by the pen.
12. Box = pixel bounds of the union of the glyph components, dashes excluded.
    Both boxes drawn back on the JPEG at 2x and re-inspected before the record
    was written (`/home/pierce/work/evidence_t709/t709_qc_rows_7_8.jpg`; red
    rectangle row 7, green row 8, orange per-glyph bounds, blue the dashes).

## Evidence table

| pos | party | figures as written | words as written | votes | state | bbox |
|-----|-------|--------------------|------------------|-------|-------|------|
| 7 | APGA | `-00-` | ZERO | 0 | PRESENT | [1075, 2348, 175, 62] |
| 8 | APM | `-00-` | ZERO | 0 | PRESENT | [1034, 2463, 171, 77] |

Both rows are zero-padded two-digit entries, `00`, and are recorded as 0. The
padding is stated here rather than dropped, the way T706 kept `00` for 0 and
T708 kept `01` for 1. A written zero is ink: both cells carry a box, neither is
a blank cell, and UNREAD is used nowhere in these two rows.

## Measurements

Row rules, fitted per band (`t709_rules_refit.py` -> `t709_rules_refit.json`;
grey < 150 over more than 75% of a 100-px window, window left edges 610, 910,
1110, 1310, 1510, 1710, 1910). The column is the midpoint of each window's dark
run.

| band | fit | windows used | max residual | window midpoints (x610 ... x1910) |
|------|-----|--------------|--------------|-----------------------------------|
| row 6 / 7 | y = -0.01835x + 2328.64 | 7 of 7 | 0.77 | 2318.0, 2312.0, 2307.5, 2304.0, 2301.0, 2298.0, 2293.5 |
| row 7 / 8 | y = -0.01990x + 2446.98 | 6 of 7 | 0.90 | 2435.5, 2429.0, 2424.0, 2420.5, (x1510 rejected), 2413.0, 2409.5 |
| row 8 / 9 | y = -0.02146x + 2565.88 | 7 of 7 | 0.76 | 2553.0, 2547.0, 2541.5, 2537.0, 2533.5, 2529.0, 2525.5 |

Each rule's own ink is 2-4 px thick, so a centre line is accurate to about
1.5 px; the residuals above are smaller than the line is thick, which is why the
bands are described by the fit and not by a y value.

At x1200 the three rules sit at y2306.6, y2423.1 and y2540.1, so the row 7 band
is 116.5 px tall and the row 8 band 117.0 px. The bands used for locating the
entries were y2310-2419 and y2427-2545.

Measured components, figures cell (x891-1349, min 1 px):

| pos | glyph | x | y | size | ink px | density | counters | IoU vs the two zeroes |
|-----|-------|---|---|------|--------|---------|----------|-----------------------|
| 7 | 1st | 1075-1159 | 2348-2409 | 85 x 62 | 1920 | 0.364 | 62x38 at [1086,2365], 1779 px | 0.470 / 0.607 |
| 7 | 2nd | 1166-1249 | 2349-2409 | 84 x 61 | 1746 | 0.341 | 66x47 at [1176,2356], 2211 px | 0.638 / 0.574 |
| 8 | 1st | 1034-1117 | 2463-2539 | 84 x 77 | 2657 | 0.411 | 62x46 at [1048,2483], 2196 px | 0.649 / 0.664 |
| 8 | 2nd | 1130-1204 | 2473-2534 | 75 x 62 | 2031 | 0.437 | 52x34 at [1138,2492], 1430 px | 0.528 / 0.730 |

IoU against the negative templates, for the same four glyphs: position 6's `9`
scores 0.218/0.300 and 0.289/0.336, its `4` 0.149/0.119 and 0.136/0.125,
position 1's `7` 0.126 against both.

Run profile down each glyph: how many separate runs of ink cross the row, and
how wide they are (`t709_profiles.py`, `t709_profiles.txt`).

| pos | glyph | top | 25% | 50% | 75% | foot |
|-----|-------|-----|-----|-----|-----|------|
| 7 | 1st | 1 run, 4 px (x1107-1110) | 1 run, 60 px | 2 runs, 20 + 14 px | 2 runs, 9 + 12 px | 1 run, 16 px (y2409) |
| 7 | 2nd | 1 run, 1 px (x1221) | 2 runs, 15 + 9 px | 2 runs, 17 + 8 px | 2 runs, 8 + 9 px | 2 runs, 7 + 6 px (y2409) |
| 8 | 1st | 1 run, 3 px (x1072-1074) | 1 run, 64 px | 3 runs, 7 + 11 + 9 px | 2 runs, 11 + 18 px | 1 run, 18 px (y2539) |
| 8 | 2nd | 1 run, 16 px (x1167-1182) | 1 run, 63 px | 3 runs, 7 + 6 + 5 px | 2 runs, 9 + 12 px | 1 run, 14 px (y2534) |

Dashes, gaps and the box:

| pos | leading dash | trailing dash | gap (dash to box) | blue px in either gap | ink in box |
|-----|--------------|---------------|-------------------|-----------------------|------------|
| 7 | [910,2373,114,32], 1116 px | [1250,2366,66,10], fused | 51 px (x1024-1074), 0 px (fused) | 0, n/a | 3666 / 10850 px = 0.338 |
| 8 | [925,2507,92,19], 1043 px | [1216,2487,88,18], 699 px | 17 px (x1017-1033), 11 px (x1205-1215) | 0, 0 | 4688 / 13167 px = 0.356 |

Row 7's trailing gap is not a gap: the dash and the figure share ink over
y2367-2373, so the number in the table is 0 px and the box boundary is the
column-structure split described in Method 7. Row 8's two gaps are 17 px and 11
px, narrower than any earlier row's, and still hold no ink.

Words cells, component inventory (min 200 px, x1360-2055):

| pos | group | x | y | size | ink px | counters |
|-----|-------|---|---|------|--------|----------|
| 7 | 1st | 1410-1655 | 2336-2417 | 246 x 82 | 7289 | none (Z and E joined) |
| 7 | 2nd | 1674-1774 | 2334-2409 | 101 x 76 | 2605 | 22x30 at [1690,2344], 9x15 at [1718,2343] |
| 7 | 3rd | 1776-1875 | 2341-2401 | 100 x 61 | 3033 | 63x33 at [1793,2360], 20x13, 15x13 |
| 8 | 1st | 1433-1558 | 2457-2534 | 126 x 78 | 3068 | none |
| 8 | 2nd | 1565-1666 | 2460-2537 | 102 x 78 | 3045 | none |
| 8 | 3rd | 1689-1781 | 2450-2545 | 93 x 96 | 2767 | 5x15 at [1711,2471], 6x13 at [1721,2457] |
| 8 | 4th | 1790-1882 | 2459-2523 | 93 x 65 | 2887 | 60x35 at [1804,2477], 1728 px |

Row 7's words span x1410-1875 and row 8's x1433-1882. There is no handwriting
left of x1410, right of x1875 or right of x1882 in either row: the cell was
scanned from x1360 to x2055 and the count outside the span is 0 on both sides in
both rows, with the printed column rule at x2058 (row 7) and x2062 (row 8) beyond
it. The number of letter groups is 3 in row 7 and 4 in row 8 for the same four
letters, because the pen joins Z to E in row 7 and not in row 8; row 7's join
shows at y2396, where one 189-px run spans x1465-1653.

Printed party cells (grey < 150, components >= 100 px):

| pos | letters | x | letter widths x heights | counters | gaps |
|-----|---------|---|-------------------------|----------|------|
| 7 | 4 | 562-739 | 46x57, 35x59, 42x59, 43x55 | 11x15 (97 px), 18x19 (211 px), none, 13x18 (113 px) | 4, 4, 4 px |
| 8 | 3 | 583-716 | 45x58, 34x58, 45x56 | 12x20 (96 px), 16x16 (187 px), none | 5, 5 px |

Row 8's party cell also returns three 4-5 px tall slabs at x520-676, y2435-2439,
which are the ink of the 7/8 rule crossing the cell, not letters: they are 1/12th
the height of a letter and sit exactly on the fitted rule. They were excluded.

## Glyph checks

Row 7, first figure: one closed oval, a single counter 62x38 holding 1,779 px,
a 4-px crown at the top, two walls at mid-height (20 px and 14 px) meeting at
y2403 into one 51-px base run, and nothing leaving the loop above or below. Not
a 6, not a 9 (no stem outside the loop), not an 8 (one counter, not two). It
matches the zero templates at 0.470 and 0.607.

Row 7, second figure: the same shape at 84x61, one counter 66x47 holding 2,211
px (bigger than the glyph's own 1,746 px of ink, which is what a thin, open loop
looks like),
a 55-px crown run at y2355, two walls through the middle (17 px and 8 px), a
46-px base at y2403, and a 1-px first row at x1221 where the pen landed. One
counter, no stem outside the loop: a 0. It matches the zero templates at 0.638
and 0.574. Its last row is two runs (x1199-1205, x1207-1212) instead of one, i.e.
the loop closes 1 px above the box's bottom edge and the pen overshot; the walls
are closed from y2394 up, so the reading does not turn on that row.

Row 8, first figure: one closed oval at 84x77, one counter 62x46 holding 2,196
px, a 3-px crown at y2463 widening to 64 px by y2482, three runs at mid-height
(7, 11 and 9 px - left wall, a spur, right wall), and a single base run tapering
from 54 px at y2531 to 18 px at y2539. No stem above or below, one counter: a 0,
at IoU 0.649 and 0.664 against the zero templates. This is the glyph whose box
the band would have cut at y2536.

Row 8, second figure: one closed oval at 75x62 whose right side the pen doubled.
At mid-height three runs: x1131-1137 (left wall), x1188-1193 and x1200-1204 (two
strokes of the right wall). That leaves, besides the main counter 52x34 holding
1,430 px, two slivers - 11x20 at [1189,2491] and 25x4 at [1160,2481] - between
the doubled strokes; both are enclosed by ink and neither is a second counter of
the size the zero templates carry (52x43, 61x30), so the glyph stays a 0 and the
slivers are recorded rather than read as an 8. IoU 0.528 and 0.730; the lower
score of the two is the doubled wall narrowing the overlap, not a different
digit.

Four glyphs, one reading: two closed single-counter ovals per row, both rows
`00`. Nothing on either row is a 6, 9, 8 or 4 under the negative templates, and
the scores are not close (0.47-0.73 against 0.12-0.34).

Words, row 7: three groups for four letters. The first group is 246 px wide -
wider than any single letter on this sheet, whose widest letter (row 5's O) is
101 px - and the shape inside it is a Z and an E sharing their baseline: an 84-px
top bar at y2348, a diagonal descending left to x1411, a bottom bar at y2396, and
a stem at x1571-1585 carrying three rightward bars 46, 70 and 24 px wide. The
column table in `t709_words7.txt` puts the clear paper between the two letters at
x1656-1672, inside the 246-px mass, not between components. The second group
(101x76) is a stem with a bowl above a leg, two counters 22x30 and 9x15, the stem
continuing below the bowl: an R. The third (100x61) is a closed oval with one
63x33 counter and a doubled right wall: an O. Z-E-R-O.

Words, row 8: four separate groups, which is the check the two-digit reading
needs, because here the letters are not joined. Z (126x78): a top bar, a diagonal
to the left, a 78-px bottom bar at y2515, no counter. E (102x78): a stem at
x1571-1592 with three rightward bars (81 px at y2464, 65 px at y2484, 65 px at
y2516), no counter. R (93x96): two small counters 5x15 and 6x13 with a leg
running to y2545, below the baseline of the other letters. O (93x65): one 60x35
counter holding 1,728 px. Z-E-R-O.

Figures and words agree in both rows, and the words were not the source of the
figures: the figures were settled on counters, run profiles and IoU before the
words cell was read (both words cells are 100+ px away from the figures cell, in
a different column, separated by the printed rule at x1350/x1351).

Both rows are written entries, so both are PRESENT with a box. Neither cell is
blank; UNREAD is reserved for cells with no ink, and there are none here.

## What sits outside the boxes

Each box was checked against a band 30 px wide on every side, with the flanking
dashes counted separately (`t709_verify.py`, `t709_verify.txt`):

| pos | strip | band | blue px | of which dash | unexplained |
|-----|-------|------|---------|---------------|-------------|
| 7 | left | x1045-1074 | 0 | 0 | 0 |
| 7 | right | x1250-1279 | 225 | 225 | 0, the fused dash entire |
| 7 | above | y2318-2347 | 51 | 0 | 51, all of it at y2318-2326: the foot of row 6's `4` |
| 7 | below | y2410-2439 | 0 | 0 | 0 |
| 8 | left | x1004-1033 | 78 | 78 | 0, the end of the leading dash |
| 8 | right | x1205-1234 | 144 | 144 | 0, the start of the trailing dash |
| 8 | above | y2433-2462 | 0 | 0 | 0 |
| 8 | below | y2540-2569 | 0 | 0 | 0 |

Neither dash overlaps either box (both tested as rectangle intersection: false),
so the 225 px on row 7's right strip are the dash's own ink, not the figure's.
The 51 px above row 7 is T708's already-committed 4, which reaches y2326; row 7's
own ink starts at y2348, 21 px below that foot and 42 px below the printed rule.
Row 8's box clears its dashes by 17 px and 11 px. Its foot ends at y2539 in blue
ink, and the printed rule's fitted centre at that column (x1075) is y2542.8, 3-4
px lower; the strip below the box holds 0 blue px. At x1066-1083 the pen's dark
ink and the rule's own ink do meet (grey < 150 runs to y2543-2544), which is why
the box was measured unclipped and the rule was not used as its lower bound.

## Commands run

Checker, before this ticket (T708 state, six rows):

    PYTHONPATH= /usr/bin/python3 -m ec8abench.admissibility \
      /home/pierce/work/evidence_t708/manifest_sent3_17_rows_1_6.json \
      --img-dir /home/pierce/work/naijaocr-bench/labels/sentinel3/img --c4

    MANIFEST /home/pierce/work/evidence_t708/manifest_sent3_17_rows_1_6.json  rows=1  sha256=c15117870d594d33971514a12cf65f405b92d1d3a8163cff86ed5da31482f407  images=/home/pierce/work/naijaocr-bench/labels/sentinel3/img  schema=/home/pierce/work/ec8abench/schema/sheet_label.schema.json
    SHEET         C1p   C1f   C2    C3    VERDICT     FIRST  REASON
    sheet_17.jpg  PASS  PASS  PASS  PASS  Admissible  -      all four conditions met
    SUMMARY sheets=1 admissible=1 rejected=0 first_fail:C1p=0 first_fail:C1f=0 first_fail:C2=0 first_fail:C3=0 fail:C1p=0 fail:C1f=0 fail:C2=0 fail:C3=0
    C4 PASS  sheets=1  duplicates=0  cross_set=0  vote_ties=0  no copy in the set: 1 of 1 distinct on sheet_id 1/1, filename 1/1, puCode 0/1, imageUrl 0/1, (lga, ward, puName) 0/1; image bytes hashed for 1, 1 distinct; no collision with 0 already-counted id(s); 0 vote-vector tie(s) across distinct polling units

Checker, after this ticket (eight rows):

    PYTHONPATH= /usr/bin/python3 -m ec8abench.admissibility \
      /home/pierce/work/evidence_t709/manifest_sent3_17_rows_1_8.json \
      --img-dir /home/pierce/work/naijaocr-bench/labels/sentinel3/img --c4

    MANIFEST /home/pierce/work/evidence_t709/manifest_sent3_17_rows_1_8.json  rows=1  sha256=45462ef72173ed8d8e7898479fe8fec999f373b5826413949ba4e59f8c8a3313  images=/home/pierce/work/naijaocr-bench/labels/sentinel3/img  schema=/home/pierce/work/ec8abench/schema/sheet_label.schema.json
    SHEET         C1p   C1f   C2    C3    VERDICT     FIRST  REASON
    sheet_17.jpg  PASS  PASS  PASS  PASS  Admissible  -      all four conditions met
    SUMMARY sheets=1 admissible=1 rejected=0 first_fail:C1p=0 first_fail:C1f=0 first_fail:C2=0 first_fail:C3=0 fail:C1p=0 fail:C1f=0 fail:C2=0 fail:C3=0
    C4 PASS  sheets=1  duplicates=0  cross_set=0  vote_ties=0  no copy in the set: 1 of 1 distinct on sheet_id 1/1, filename 1/1, puCode 0/1, imageUrl 0/1, (lga, ward, puName) 0/1; image bytes hashed for 1, 1 distinct; no collision with 0 already-counted id(s); 0 vote-vector tie(s) across distinct polling units

The admissibility manifest is a one-element JSON list holding this record
verbatim.

C2 and C3 detail, read from the checker's own reasons rather than inferred from
the PASS column:

    C1p PASS - image bytes in hand: /home/pierce/work/naijaocr-bench/labels/sentinel3/img/sheet_17.jpg, 3072x4096, EMP2920 EMP2920, DateTimeOriginal 2026:08:15 16:47:00, sha256 d7785f9f472a47486f55f1738ec21d18402c7d4e11db8e7bb2fb2a929765731e
    C1f PASS - page read: EC8A header identified, filled rows observed, read_at 2026-12-11T21:05:00Z
    C2  PASS - human transcription evidenced: 1 complete annotation pass(es) (pierce pass 1); 8 of 8 transcribed values carry a bbox
    C3  PASS - full label record: schema-valid against /home/pierce/work/ec8abench/schema/sheet_label.schema.json (0 errors)

(The same call made in-process without `--img-dir` reports C1p FAIL, "no image
bytes", because C1p is precisely the condition that needs the file; that is the
checker working, and the manifest run above is the one that counts. The detail
lines above were produced with the image directory passed, so all four reasons
come from one evaluation.)

Tests:

    PYTHONPATH= /usr/bin/python3 -m unittest tests.test_c2_contract \
      tests.test_schema tests.test_cli tests.test_known_result \
      tests.test_degenerate_pred tests.test_score_table
    Ran 50 tests in 0.731s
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

`docs/evidence/records/SENT3-17.json`: 14190 B -> 22689 B.

    before  1675b31e26ae7e614426b1bdfe4b9e794f84fdcf01e3d3518b7f8136b352b471
    after   cf4a3853661ae31bdc0fa9d1ef601d33a3fa6bdb887fbcee92a686771c94e745

Top-level keys whose bytes changed: `rows`, `notes`, `annotations`, `fields`.
Everything else, including `image`, `context`, `quality`, `checks`, `status`,
`form_read`, `label_version` and `created_at`, is unchanged; positions 1-6
compare equal row by row (`t709_compare.txt`).

Four keys had to move, and each for a stated reason:

- `rows`: two rows appended, same eight keys as rows 1-6 (`position`, `party`,
  `party_printed`, `votes`, `state`, `bbox`, `ink`, `note`), sorted by position.
- `notes`: one appended paragraph recording this ticket's scope and the three
  method deltas. The T703, T706 and T708 text above it is untouched. Leaving the
  old "6 of 15" would have made the record describe a scope it no longer has.
- `annotations[0]`: `finished_at` 2026-12-11T21:41:13Z -> 2026-12-11T22:25:17Z,
  `minutes` 40.5 -> 84.6, `tool_version` 0.4.0 -> 0.5.0. Same single pass 1
  extended over a fourth sitting, as in T695, T706 and T708. No second pass was
  invented, because no second read happened. The version marks the per-band rule
  refit and the column-structure split of a fused dash, which are changes to the
  reading procedure.
- `fields`: the four entries' `note` said "the party rows were read to position 6
  by T708", which is false now. The note was replaced with the current scope.
  `state` stays UNREAD and `value` stays null in all four; nothing was transcribed
  there and no box was added.

The new boxes were not typed in: each was taken from the measured union in
`t709_final.json`, and the strip check re-read the same pixels to prove that no
ink of the entry lies outside them.

## Uncertainty

- Edge pixels. The mask threshold is a hard cut, so a glyph edge can move 2-3 px
  between runs on the same pixels. The boxes are the union of whole components at
  1 px minimum size, so they are stable against threshold drift, but the last 2-3
  px of a tapering stroke (row 7's second figure's foot, row 8's first figure's
  foot) sit where the ink is thin.
- Row 8's first figure crosses nothing but sits 1 px above a printed rule. Its
  foot ends at y2539 and the rule's ink starts at y2540 in the same column. A
  band-clipped box would have lost 3 px of that foot; the unclipped measurement
  is the one recorded, and the rule's ink does not trip the blue mask, so the two
  marks are separable there.
- Row 7's trailing dash is fused to the figure. The split at x1249 rests on
  column structure (a 6-px full-height wall against a flat 5-10 px bar), not on
  clear paper, so it is the least mechanical boundary in this ticket. The 225 px
  it moves stay outside the box either way; if the split were taken 6 px right,
  the box would be 181 px wide and would still read `00`.
- The doubled right wall of row 8's second figure produces two enclosed slivers
  (11x20 and 25x4). They are too small to be a counter of any digit on this
  sheet, but a reader who takes them for an 8's second loop should re-check this
  glyph first: it has the lower zero-IoU of the four (0.528).
- Both rows' words cells were read from 3x crops, letter by letter. Row 7's Z and
  E are joined, so that group was decomposed from column tables rather than from
  separate components; row 8's letters are separate, and all four were read
  individually. The R in row 8 reaches y2545, 16 px below the rule that bounds the
  row, and its bowls are the smallest counters in either words cell (5x15, 6x13);
  the word reading rests on the four separate groups, not on that letter alone,
  and the figures do not depend on the words at all.
- The printed party letters were read from printed ink, and the two cells are
  42-46 px and 34-45 px wide per letter, four and three groups. No in-sheet
  template for these party strings exists: `party_printed` is the reading of the
  cell, and the row's `party` is the candidate name that matches it. A party with
  the same letter count and similar widths would be indistinguishable at this
  resolution; none of the fifteen is.
- Both rows were read in one sitting by one annotator, from the full-resolution
  JPEG: the figures as ink masks and component tables at 1:1, the printed party
  from 3x autocontrast crops of the party cell, the words from 3x crops, the
  boxes from a 2x overlay. Nothing here tests inter-annotator agreement.
- `context.form_era` is still E1_2022_governorship for the reason given in the
  T703 note: the schema enum has no 2026 era, and E1 is the governorship member.
- The set manifest's `groundTruthVotes` were opened only after the record was
  written, for comparison: APGA 0 and APM 0 agree with what was read
  (`t709_manifest_compare.json`, 8 of 8 rows agree). They are not the source of
  any value in the record, and a mismatch would have been recorded, not edited
  away. In particular the party names were not taken from that list's order: the
  letters were counted in the printed cell first (4 groups row 7, 3 groups row 8)
  and the names fitted after.

## What remains

Positions 9-15 (APP, BP, NNPP, PRP, SDP, YPP, ZLP) are unread, as are the four
summary fields, the accreditation figures and the agent signatures. The sheet
still needs those before `status` can leave INCOMPLETE.