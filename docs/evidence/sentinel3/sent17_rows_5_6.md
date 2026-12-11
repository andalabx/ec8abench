# SENT3-17 rows 5-6, C2 field set (T708)

Artifact: `docs/evidence/records/SENT3-17.json`
Image: `/home/pierce/work/naijaocr-bench/labels/sentinel3/img/sheet_17.jpg`
3072 x 4096, sha256 `d7785f9f472a47486f55f1738ec21d18402c7d4e11db8e7bb2fb2a929765731e`

## Scope

Rows 5 and 6 only (printed S/N 5 ADP, 6 APC), added to the four rows T703 and
T706 read. The record now carries positions 1-6 with the same field set;
positions 7-15 are still unread and the four summary fields are still UNREAD
with `value: null`, so `status` stays INCOMPLETE (6 of 15 party rows read).
Rows 1-4 were not touched: they compare equal row by row before and after this
ticket.

## Method

1. The row rules were refitted for this part of the sheet instead of carrying
   T706's y values forward, because the printed grid twists as it descends:
   the fitted slope goes -0.01532 at the row 4/5 rule to -0.01988 below row 6,
   i.e. about 0.88 to 1.14 degrees. Each rule was measured as a line, in seven
   100-px windows with left edges at x610, 910, 1110, 1310, 1510, 1710 and 1910,
   and fitted by least squares. Residuals are 0.47-1.09 px.
2. The rule threshold had to be raised to grey < 150 over more than 75% of the
   window (T706 used 135 over 55%). Below row 4 the looser setting also fires
   on handwriting: at thr 135 / frac 0.55 the probe returns y2032, y2085 and
   y2201-2203 in some windows only, while the printed rules appear in all seven
   windows at the same fit. A rule spans the full 100-px window; a stroke does
   not.
3. Vertical rules re-measured over y2100-2160: x888-889 (party | figures) and
   x1346-1348 (figures | words), so the figures cell is x891-1344 with 2 px of
   clearance. The same scan also returns x1558-1564, x1614-1619 and
   x1658-1667, which are *not* rules: they are upright strokes of the words
   cell, and a 55-px-tall letter easily covers 75% of a 60-px window. They were
   not used as cell boundaries.
4. Ink mask unchanged from T703 and T706: blue where `B - max(R,G) > 25` and
   `B > 50`, 8-connectivity components. One sweep of the figures cell at a
   minimum size of 1 px returns exactly four components in row 5 and four in
   row 6: two glyphs and two dashes each. There is no third mark to explain.
5. The box was measured on the **unclipped** mask, not inside a band, because
   both entries of row 6 run into the printed rule below the row. The trial band
   stopped at y2302, which cut 8 px off the 9's foot and 24 px off the 4's; the
   strip check below caught it before the record was written. The bands were
   used to locate each entry, not to bound it.
6. Each glyph was read from its own structure: component bounds, enclosed
   counters (background regions that do not touch the crop border), a run
   profile down the glyph (how many separate runs of ink cross each sampled
   row), and IoU against this sheet's own templates - position 2's two closed
   ovals for a zero, and position 1's two bare `1`s and its `7`. The two zero
   templates score 0.615 with each other, which sets the scale for "same
   shape".
7. Each words cell was read from a 3x autocontrast crop, with its component
   inventory measured separately as a check on the letter count. The words were
   then used only as a cross-check on the figures, never as their source.
8. Box = pixel bounds of the union of the glyph components. Flanking dashes are
   separate components in both rows and stay outside the box; the clear paper
   between dash and box was measured and contains no blue pixel.
9. Both boxes drawn back on the JPEG at 2x and re-inspected before the record
   was written (`/home/pierce/work/evidence_t708/t708_qc_rows_5_6.jpg`; red
   rectangle row 5, green row 6, orange per-glyph bounds, blue the dashes).

## Evidence table

| pos | party | figures as written | words as written | votes | state | bbox |
|-----|-------|--------------------|------------------|-------|-------|------|
| 5 | ADP | `-01-` | ONE | 1 | PRESENT | [1060, 2115, 114, 76] |
| 6 | APC | `-94-` | NINETY FOUR | 94 | PRESENT | [1050, 2220, 172, 107] |

Row 5 is a zero-padded single digit, `01`, and is recorded as 1; the padding is
stated here rather than dropped, the way T706 kept `00` for 0.

## Measurements

Row rules, fitted per band from `t708_rules_audit.py` (grey < 150 over more than
75% of a 100-px window, window left edges 610, 910, 1110, 1310, 1510, 1710,
1910). Every band used all seven windows; the column is the midpoint of each
window's dark run.

| band | fit | max residual | window midpoints (x610 ... x1910) |
|------|-----|--------------|-----------------------------------|
| row 4 / 5 | y = -0.01532x + 2094.57 | 0.57 | 2085.0, 2081.0, 2077.5, 2074.0, 2072.0, 2068.5, 2065.0 |
| row 5 / 6 | y = -0.01732x + 2212.16 | 0.47 | 2202.0, 2196.5, 2192.5, 2189.0, 2186.0, 2182.5, 2179.5 |
| row 6 / 7 | y = -0.01816x + 2327.75 | 1.09 | 2317.0, 2311.5, 2306.5, 2304.0, 2300.5, 2297.0, 2293.0 |
| row 7 / 8 | y = -0.01988x + 2446.04 | 0.98 | 2434.5, 2428.0, 2423.0, 2420.0, 2416.0, 2412.0, 2408.5 |

Each rule's own ink is 2-4 px thick, so a centre line is accurate to about
1.5 px; the residuals above are smaller than the line is thick, which is why the
bands are described by the fit and not by a y value.

At x1160 the row 5 band is y2076.8-2192.1 and the row 6 band is
y2192.1-2306.7; at x1175 the same three rules sit at 2076.6, 2191.8 and 2306.4.
The fitted slopes correspond to 0.88, 0.99, 1.04 and 1.14 degrees.

Where each entry actually meets the rule below it, measured against the rule's
ink rather than its centre line (`t708_ruleink.py`, `t708_feet.py`): the rule
under row 5 is at y2191-2194 just left of the `1`, whose lowest blue pixel is
y2190, so that stroke stops 1 px above the rule and never merges with it; the
rule under row 6 is at y2306-2309 between the two glyphs, the 9's stem reaches
y2310 (1 px past its lower edge) and the 4's reaches y2326 (17 px past it).

Measured components, figures cell (x891-1344, min 1 px, four per row):

| pos | glyph | x | y | size | ink px | density | counters | IoU vs the two zeroes |
|-----|-------|---|---|------|--------|---------|----------|-----------------------|
| 5 | 1st | 1060-1134 | 2115-2185 | 75 x 71 | 2386 | 0.448 | 52x43 at [1068,2136] | 0.527 / 0.709 |
| 5 | 2nd | 1158-1173 | 2117-2190 | 16 x 74 | 798 | 0.674 | none | 0.292 / 0.366 |
| 6 | 1st | 1050-1119 | 2220-2310 | 70 x 91 | 2142 | 0.336 | 35x15 at [1064,2237] | 0.316 / 0.333 |
| 6 | 2nd | 1134-1221 | 2228-2326 | 88 x 99 | 2105 | 0.242 | none | 0.138 / 0.153 |

Run profile down each glyph: how many separate runs of ink cross the row, and
how wide they are.

| pos | glyph | top | 25% | 50% | 75% | foot |
|-----|-------|-----|-----|-----|-----|------|
| 5 | 1st | 1 run, 11 px (x1094-1104) | 1 run, 62 px | 2 runs, 8 + 16 px | 2 runs, 9 + 14 px | 1 run, 22 px |
| 5 | 2nd | 1 run, 4 px | 1 run, 10 px | 1 run, 13 px | 1 run, 13 px | 1 run, 4 px |
| 6 | 1st | 1 run, 10 px (x1089-1098) | 2 runs, 14 + 19 px | 1 run, 7 px (x1100-1106) | 1 run, 6 px | 1 run, 1 px |
| 6 | 2nd | 1 run, 3 px (x1141-1143) | 2 runs, 12 + 10 px | 1 run, 85 px (the bar) | 1 run, 9 px | 1 run, 3 px |

Second glyph of row 5 against this sheet's own strokes: IoU 0.640 and 0.712
against position 1's two `1`s, and 0.175 against that row's `7`, which carries
the horizontal top bar this glyph does not have.

Dashes, gaps and the box:

| pos | leading dash | trailing dash | gap (dash to box) | blue px in either gap | ink in box |
|-----|--------------|---------------|--------------------|-----------------------|------------|
| 5 | [910,2156,110,18] | [1204,2143,84,20] | 40 px (x1020-1059), 30 px (x1174-1203) | 0, 0 | 3184 / 8664 px = 0.367 |
| 6 | [912,2261,103,19] | [1228,2258,81,17] | 35 px (x1015-1049), 6 px (x1222-1227) | 0, 0 | 4247 / 18404 px = 0.231 |

The row 6 entry was written wide: its trailing gap is 6 px, against 30 px for
row 5, and still holds no ink, so the box and the dash are separate marks.

`t708_final.json` reports these trailing gaps as 31 and 7 px, because that
script subtracted the glyph's right edge from the dash's left edge; the number of
clear columns between the two marks is 30 and 6, which is what `t708_strips.py`
counted column by column and what the record and this table state.

Words cells, component inventory (min 200 px, x1360-2060):

| pos | group | x | y | size | ink px | counters |
|-----|-------|---|---|------|--------|----------|
| 5 | 1st | 1444-1544 | 2107-2178 | 101 x 72 | 2529 | 84x52 at [1451,2115] |
| 5 | 2nd | 1556-1638 | 2102-2182 | 83 x 81 | 1995 | none |
| 5 | 3rd | 1653-1749 | 2107-2165 | 97 x 59 | 2245 | none |
| 6 | 1st | 1394-1474 | 2205-2301 | 81 x 97 | 2234 | none |
| 6 | 2nd | 1506-1519 | 2227-2301 | 14 x 75 | 694 | none |
| 6 | 3rd | 1534-1599 | 2224-2300 | 66 x 77 | 2209 | none |
| 6 | 4th | 1608-1738 | 2216-2291 | 131 x 76 | 3274 | none |
| 6 | 5th | 1738-1840 | 2211-2302 | 103 x 92 | 1869 | none |
| 6 | 6th | 1847-2045 | 2214-2289 | 199 x 76 | 5775 | 31x36 at [1900,2242], 21x24 at [2010,2239], 6x19 at [1984,2245] |

Row 5's words span x1444-1749 and row 6's x1394-2045. Right of x2045 there is
no handwriting: a printed column rule runs at x2050-2053 (bluish grey, dark in
116 of 117 rows at x2055, and dark enough to trip the blue mask in patches), the
paper is blank at x2060-2069, and the neighbouring cell's ink starts at x2070.

## Glyph checks

Row 5, first glyph: one closed oval with a single counter of 52x43 holding
1,801 px. The profile is a single run at the top (the pen landing), two runs
through the middle (the two walls) and one run at the base; no stroke leaves the
loop above or below, so it is not a 6, a 9 or an 8. It matches the zero
templates at 0.527 and 0.709. That is a 0.

Row 5, second glyph: one continuous stroke, a single run at every height
sampled, 4 px wide at the top and at the foot, 13 px at mid, drifting right from
x1158 to x1172, with no top flag and no base bar. That is a 1: 0.640 and 0.712
against the two bare `1`s of position 1, against 0.175 for the `7` whose top bar
it lacks. So the entry is `01`, a zero-padded 1. The foot tapers to y2190, and
the printed rule's ink beside it is at y2191-2194, so the stroke stops 1 px above
the rule and does not merge with it; the box is 76 px tall rather than 74 for
that reason.

Row 6, first glyph: a loop across the top, closing at y2262, with one counter
35x15 at [1064,2237], and one stem leaving the loop on its right at x1100-1108
and running to y2310. The profile is the discriminator: a single run at the top
(the crown of the loop), two runs at 25% (left wall x1050-1063, right wall
x1098-1116), then a single 6-7 px run from mid-height all the way to the foot,
continuous with the right wall. A closed loop above with the descending stroke
on its right is a 9; a 6 would carry its stem above the loop on the left. No
other reading fits: the glyph has one counter, so not an 8, and no crossbar, so
not a 4.

Row 6, second glyph: two uprights above (x1134-1146 and x1176-1185), a crossbar
across the full 88 px at y2272-2280, and one upright leaving that bar at
x1172-1180 down to y2326, with no enclosed counter anywhere. That is a 4: not a
1 (no second upright and no bar), not a 7 (no top bar, and this bar sits at half
the height). 88 px is also twice the width of the `1`s on this sheet, which
measure 16 px and 9 px.

No 4 and no 9 has been read earlier on this sheet, so there is no in-sheet
template for either glyph, and unlike 0 and 1 these two readings rest on stroke
topology alone - which is why the words cell matters here more than it did in
T706. It says NINETY FOUR, and its inventory corroborates that: ten letters in
six groups, the last three groups 131, 103 and 199 px wide, each wider than any
single letter in either words cell (the widest, row 5's O, is 101 px), so each
holds more than one letter; and the run carries exactly two letter-sized
counters, 31x36 and 21x24, which the O and the R bowl of FOUR supply. Figures
and words agree.

Both rows are written entries, so both are PRESENT with a box. Neither cell is
blank; UNREAD is reserved for cells with no ink, and there are none here.

## What sits outside the boxes

Each box was checked against a band 30 px wide on every side, with the flanking
dashes counted separately:

| pos | strip | band | blue px | of which dash | unexplained |
|-----|-------|------|---------|---------------|-------------|
| 5 | left | x1030-1059 | 0 | 0 | 0 |
| 5 | right | x1174-1203 | 0 | 0 | 0 |
| 5 | above | y2085-2114 | 0 | 0 | 0 |
| 5 | below | y2191-2220 | 10 | 0 | 10, one row at y2220: the top of row 6's 9 |
| 6 | left | x1020-1049 | 0 | 0 | 0 |
| 6 | right | x1222-1251 | 159 | 159 | 0, the trailing dash entire |
| 6 | above | y2190-2219 | 4 | 0 | 4, the foot of row 5's 1 at y2190 |
| 6 | below | y2327-2356 | 450 | 0 | 450, all of it at y2348 and lower: the printed row 7 entry |

The two boxes do not touch each other: row 5 ends at y2190 and row 6's ink
starts at y2220, 30 px clear, with the printed rule at y2191-2194 between them.
The gap below row 6 is empty from y2327 to y2347; row 7's first ink is at y2348,
so the 4's overrun stops 21 px short of the next entry.

## Commands run

Checker, before this ticket (T706 state, four rows):

    PYTHONPATH= /usr/bin/python3 -m ec8abench.admissibility \
      /home/pierce/work/evidence_t708/manifest_sent3_17_rows_1_4_before.json \
      --img-dir /home/pierce/work/naijaocr-bench/labels/sentinel3/img --c4

    MANIFEST /home/pierce/work/evidence_t708/manifest_sent3_17_rows_1_4_before.json  rows=1  sha256=87501f54a1b8e312458795f8a43e58fd3b2a7c0c3100f20d2a64eeadab8fa844  images=/home/pierce/work/naijaocr-bench/labels/sentinel3/img  schema=/home/pierce/work/ec8abench/schema/sheet_label.schema.json
    SHEET         C1p   C1f   C2    C3    VERDICT     FIRST  REASON
    sheet_17.jpg  PASS  PASS  PASS  PASS  Admissible  -      all four conditions met
    SUMMARY sheets=1 admissible=1 rejected=0 first_fail:C1p=0 first_fail:C1f=0 first_fail:C2=0 first_fail:C3=0 fail:C1p=0 fail:C1f=0 fail:C2=0 fail:C3=0
    C4 PASS  sheets=1  duplicates=0  cross_set=0  vote_ties=0  no copy in the set: 1 of 1 distinct on sheet_id 1/1, filename 1/1, puCode 0/1, imageUrl 0/1, (lga, ward, puName) 0/1; image bytes hashed for 1, 1 distinct; no collision with 0 already-counted id(s); 0 vote-vector tie(s) across distinct polling units

Checker, after this ticket (six rows):

    PYTHONPATH= /usr/bin/python3 -m ec8abench.admissibility \
      /home/pierce/work/evidence_t708/manifest_sent3_17_rows_1_6.json \
      --img-dir /home/pierce/work/naijaocr-bench/labels/sentinel3/img --c4

    MANIFEST /home/pierce/work/evidence_t708/manifest_sent3_17_rows_1_6.json  rows=1  sha256=c15117870d594d33971514a12cf65f405b92d1d3a8163cff86ed5da31482f407  images=/home/pierce/work/naijaocr-bench/labels/sentinel3/img  schema=/home/pierce/work/ec8abench/schema/sheet_label.schema.json
    SHEET         C1p   C1f   C2    C3    VERDICT     FIRST  REASON
    sheet_17.jpg  PASS  PASS  PASS  PASS  Admissible  -      all four conditions met
    SUMMARY sheets=1 admissible=1 rejected=0 first_fail:C1p=0 first_fail:C1f=0 first_fail:C2=0 first_fail:C3=0 fail:C1p=0 fail:C1f=0 fail:C2=0 fail:C3=0
    C4 PASS  sheets=1  duplicates=0  cross_set=0  vote_ties=0  no copy in the set: 1 of 1 distinct on sheet_id 1/1, filename 1/1, puCode 0/1, imageUrl 0/1, (lga, ward, puName) 0/1; image bytes hashed for 1, 1 distinct; no collision with 0 already-counted id(s); 0 vote-vector tie(s) across distinct polling units

The admissibility manifest is a one-element JSON list holding this record
verbatim.

C2 and C3 detail, read from the checker's own reasons rather than inferred from
the PASS column:

    C2 PASS - human transcription evidenced: 1 complete annotation pass(es) (pierce pass 1); 6 of 6 transcribed values carry a bbox
    C3 PASS - full label record: schema-valid against /home/pierce/work/ec8abench/schema/sheet_label.schema.json (0 errors)

(The same call made in-process without `--img-dir` reports C1p FAIL, "no image
bytes", because C1p is precisely the condition that needs the file; that is the
checker working, and the manifest run above is the one that counts.)

Tests:

    PYTHONPATH= /usr/bin/python3 -m unittest tests.test_c2_contract \
      tests.test_schema tests.test_cli tests.test_known_result \
      tests.test_degenerate_pred tests.test_score_table
    Ran 50 tests in 0.766s
    OK

    make check-scores
    PASS  ec8abench verify accepts the bundled report
    PASS  per-sheet rows reconcile with the aggregate
    PASS  docs/SCORES.md is byte-identical to the regenerated table
    SCORECHECK PASS

The published report hash is unchanged, as it must be: this ticket adds a label
record, not a fixture.

## Record

`docs/evidence/records/SENT3-17.json`: 7986 B -> 14190 B.

    before  44c0c4a4f8222358131e822327155dcf42b348fdc2cd1d56776a1b52e2f1c473
    after   1675b31e26ae7e614426b1bdfe4b9e794f84fdcf01e3d3518b7f8136b352b471

Top-level keys whose bytes changed: `rows`, `notes`, `annotations`, `fields`.
Everything else, including `image`, `context`, `quality`, `checks`, `status` and
`form_read`, is unchanged; a canonical key diff proves it, and positions 1-4
compare equal row by row.

Four keys had to move, and each for a stated reason:

- `rows`: two rows appended, same eight keys as rows 1-4 (`position`, `party`,
  `party_printed`, `votes`, `state`, `bbox`, `ink`, `note`).
- `notes`: one appended paragraph recording this ticket's scope and the two
  method deltas. The T703 and T706 text above it is untouched. Leaving the old
  "4 of 15" would have made the record describe a scope it no longer has.
- `annotations[0]`: `finished_at` 2026-12-11T21:30:32Z -> 2026-12-11T21:41:13Z,
  `minutes` 29.8 -> 40.5, `tool_version` 0.3.0 -> 0.4.0. Same single pass 1
  extended over a third sitting, as in T695 and T706. No second pass was
  invented, because no second read happened. The version marks the rule refit
  and the unclipped box, which are changes to the reading procedure.
- `fields`: the four entries' `note` said "not transcribed by T703; only party
  rows 1-2 were read", which stopped being true at T706 and is false now. The
  note was replaced with the current scope. `state` stays UNREAD and `value`
  stays null in all four; nothing was transcribed there and no box was added.

The new boxes were not typed in: each was taken from the measured union in
`t708_final.json`, and the strip check re-read the same pixels to prove that no
ink of the entry lies outside them.

## Uncertainty

- Edge pixels. The mask threshold is a hard cut, so a glyph edge can move 2-3 px
  between runs on the same pixels. The boxes here are the union of whole
  components at 1 px minimum size, so they are stable against threshold drift,
  but the last 2-3 px of a tapering stroke (the `1`'s foot, the `4`'s foot) sit
  where the ink is thin.
- Row 6's box crosses a printed rule. Both glyphs run into the rule below the row
  (its ink at y2306-2309 there): the 9's stem ends 1 px past the rule's lower
  edge, the 4's 17 px past it, and the 4's foot ends 21 px above row 7's first
  ink. An annotator who cut the box inside the band would produce a tighter,
  taller-than-wide box and lose the 4's foot. The crossing is recorded rather
  than trimmed.
- The 9 and the 4 have no in-sheet template. The 9's counter is 35x15, flatter
  than either zero on this sheet (52x43, 61x30): the loop is squashed, and that
  is why the run profile, not the counter, is the discriminating measurement.
  The words cell is the independent check for these two glyphs, and it is a
  weaker check than T706's was: three of row 6's six letter groups are joined,
  so those groups were read from the crop rather than decomposed letter by
  letter, and only the group widths and the two counters were measured. Row 5's
  three letters are separate components and were read individually.
- The 4's bar is only 4-8 px thick across 88 px and its IoU against the zero
  templates is 0.138-0.153, the lowest score in this ticket. If this row is
  re-read, that is the glyph to re-check.
- Both rows were read in one sitting by one annotator, from the full-resolution
  JPEG: the figures as ink masks and component tables at 1:1, the printed party
  from 3x autocontrast crops of the party cell, the words from 3x crops, the
  boxes from a 2x overlay. Nothing here tests inter-annotator agreement.
- `context.form_era` is still E1_2022_governorship for the reason given in the
  T703 note: the schema enum has no 2026 era, and E1 is the governorship
  member.
- The manifest's `groundTruthVotes` were opened only after the record was
  written, for comparison: ADP 1 and APC 94 agree with what was read. They are
  not the source of any value in the record, and a mismatch would have been
  recorded, not edited away.

## What remains

Positions 7-15 (APGA, APM, APP, BP, NNPP, PRP, SDP, YPP, ZLP) are unread, as are
the four summary fields, the accreditation figures and the agent signatures. The
sheet still needs those before `status` can leave INCOMPLETE.