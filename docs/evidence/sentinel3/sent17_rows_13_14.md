# sheet_17 rows 13-14: C2 annotation evidence (T722)

Ticket T722. Two rows, positions 13 and 14, of the Sentinel-3 sheet `sheet_17`,
transcribed to the T578 C2 field set (`position, party, votes, state, bbox,
ink, note`) by hand from the image, with every box measured by the T637 method.
No other sheet, no pass block, no other record key touched.

```
image      labels/sentinel3/img/sheet_17.jpg
           3,072 x 4,096 RGB, 3,972,053 bytes
           sha256 d7785f9f472a47486f55f1738ec21d18402c7d4e11db8e7bb2fb2a929765731e
record     docs/evidence/records/SENT3-17.json  (ec8abench, committed copy)
           before  42,720 B  12 rows   sha256 62e501e75e53112f93226a342874868a6b50d2557bc63efa98666dbbfe1b8479
           after   52,345 B  14 rows   sha256 894f8766b1882a54a2a960113a136e1b67304a9a550c0080d6db0cc5ab1ed211
```
## Protocol

Written before measuring:

1. Read only the two rows whose printed party cells sit between the 13/14 and
   14/15 and 15/summary rules, i.e. the band x560-2094, y3054-3256.
2. No value in either row may come from the set manifest. The party is read
   from the printed letters; the figures from their counters and run profiles;
   the words from the blue handwriting. `groundTruthVotes` is read only after
   the record is written, and only to report agreement (see "Comparison").
3. Boxes are measured with the T637 method and mask, quoted verbatim from
   `docs/evidence/sentinel3/sent08_rows_13_15.md:21`:
   "the blue-minus-red mask `(B-R) > 12`, `(B-G) > 8`, luminance `< 185`".
   The record's own box rule `B - max(R,G) > 25` and `B > 50` (described in the
   existing rows' notes) is run on the same windows as a cross-check, and both
   results are reported.
4. No OCR package, no model call and no network is used by any measurement
   script. The vision tool is used only to cross-check a crop after the numbers
   exist; no number in the record comes from it.
5. Rows 1-12 and every other top-level key stay byte-identical, proved on the
   raw text (below).

## Method

Eight steps per row, the same sequence as T637/T641:

1. Band probe (`t722_band_probe.py`, `t722_band_probe.txt`): luminance histogram
   and inked-row profile over x560-2094. Figure bands at y3068-3133 and
   y3181-3253; words bands y3153-3256 and y3035-3135. Blue fraction of the
   whole crop 0.0938, median luminance 172.
2. Rule fits (`t722_rules.py`, `t722_rules_refit.txt`): seven windows per rule,
   7/7 accepted, residuals under 4.3 px.

   ```
   12/13   y = -0.02662 x + 3048.40   max |residual| 2.78 px
   13/14   y = -0.02697 x + 3170.58   max |residual| 3.28 px
   14/15   y = -0.02551 x + 3291.76   max |residual| 4.24 px
   ```
   Band heights at x1160: 121.8 px (12/13 to 13/14) and 122.9 px (13/14 to 14/15).
3. Vertical rules (`t722_measure.py`): figures-cell left x888-891; figures/words
   divider x1360-1362 (row 14: x1361-1363); words-cell right x2086-2087
   (row 14: x2091-2092); interior rules x1586-1589 and x1701-1704 (row 14:
   x1593-1599 w 7, x1716-1723 w 8).
4. Per-row run tables (`t722_slices.py`, `t722_slices_r13.txt`,
   `t722_slices_r14.txt`) and coarse ASCII maps (`t722_ascii_coarse.py`).
5. Component inventory under both masks in the columns between the figures-cell
   left rule and the figures/words divider, 1-px connectivity, components of
   40 px or more (`t722_measure_final.py`, `t722_boxes.py`,
   `t722_t637_boxes.py`).
6. Tight ink extent per component; box = union of the figure extents; density
   and ink count under both masks (`t722_numbers.py`, `t722_numbers.txt`).
7. Words cell: the four letters are handwritten blue and are separated on the
   blue mask only (`t722_words_blue.py`), because `lum < 150` joins all four
   through the paper shading (one 713-px and one 717-px span, no gaps).
8. Party cell: printed letters under `lum < 150`, components of 100 px or more,
   per-letter tight box, counters and six probe rows (`t722_party2.py`), plus a
   print-only requirement that the cell contain **0 blue px**.

Then the whole set is re-checked by an 8-condition gate
(`t722_verify.py`) and independently re-measured with PIL alone
(`t722_numbers.py` section 7).

## Evidence table

```
pos  party  state    votes  bbox [x,y,w,h]     ink px  density  window                   dashes
13   SDP    PRESENT  0      [937, 3073, 194, 61]  4,220   0.357  x892-1359 y3035-3146    lead fused at x937, trail 49 px clear
14   YPP    PRESENT  0      [992, 3181, 188, 73]  5,912   0.431  x892-1359 y3150-3262    both clear (16 px, 35 px)
```

`ink px` is under the T637 mask, matching the mask used for the box. The
record's own rule gives 3,501 px (density 0.296) and 5,067 px (density 0.369)
for the same two boxes; both numbers are in the notes.

Component inventory in the figures cell, T637 mask (top) and record rule
(bottom), components >= 40 px:

```
pos 13  T637   x894-1026 y3079-3133  133x55  2,446   fused leading dash + first figure
               x1051-1130 y3073-3127   80x55  2,129   second figure
               x1180-1308 y3067-3099  129x33  2,170   trailing dash
        rule   x938-1025 y3080-3132    88x53  1,727
               x1052-1129 y3074-3126   78x53  1,769
               x1181-1307 y3068-3098  127x31  1,973
pos 14  T637   x892-975  y3217-3241    84x25    814   leading dash
               x992-1179  y3181-3253  188x73  5,912   the two figures, fused
               x1215-1316 y3195-3222  102x28    981   trailing dash
        rule   x892-974  y3218-3240    83x23    648
               x993-1179  y3182-3252  187x71  5,067
               x1216-1315 y3196-3218  100x23    799
```

Glyph geometry, T637 mask:

```
pos 13  a  x937-1026  y3079-3133   90x55  2,091 ink   counter 68x37 at [952,3086]  1,837 px
        b  x1051-1130 y3073-3127   80x55  2,129       counter 61x31 at [1061,3086] 1,397 px
pos 14  a  x992-1099  y3181-3253  108x73  3,786       counter 73x45 at [1006,3195] 2,234 px
        b  x1100-1179 y3184-3240   80x57  2,126       counter 64x37 at [1108,3195] 1,779 px
```

Record-rule ink identity (disjoint glyph boxes):

```
pos 13  3,501 = 1,732 (x937-1026) + 1,769 (x1051-1130)
pos 14  5,067 = 3,292 (x992-1099) + 1,775 (x1100-1179)
```

Rule clearance and dash gaps:

```
pos 13  crown y3073  54.7 px below the 12/13 rule (y3018.3 at x1130)
        foot  y3133  12.3 px clear of the 13/14 rule (y3145.3 at x937)
        trailing dash gap 49 px (x1131-1179 free of blue ink)
pos 14  crown y3181  42.2 px below the 13/14 rule (y3138.8 at x1179)
        foot  y3253  13.5 px clear of the 14/15 rule (y3266.5 at x992)
        leading dash gap 16 px (x976-991), trailing gap 35 px (x1180-1214)
```

Words cell, blue mask, four letters per row:

```
pos 13  window x1363-2086 y3028-3146   12,253 blue px
        Z 151x90 y3045-3134 (no counter)
        E  95x79 y3049-3127 (no counter)
        R  94x86 y3037-3122  counter 34x50 at [1708,3043]  1,038 px
        O  96x75 y3036-3110  counter 56x38 at [1814,3064]  1,710 px
                             sliver  61x34 at [1804,3050]    476 px (doubled left wall)
        gaps 5, 24, 3 px
pos 14  window x1364-2091 y3146-3268    9,791 blue px
        Z 124x98 y3154-3251 (no counter)
        E  86x79 y3163-3241 (no counter)
        R  85x92 y3163-3254  counter 23x49 at [1725,3169]    856 px
        O  90x68 y3173-3240  counter 72x52 at [1820,3182]  2,790 px
        gaps 25, 33, 15 px
```

Party cell, printed (black) letters, 0 blue px in x560-800 both rows:

```
pos 13  x585-621 y3059-3118 37x60 1,247   no counter            -> S
        x628-666 y3061-3119 39x59 1,347   counter 19x36 [638,3072] y19-78%  -> D
        x673-707 y3059-3118 35x60 1,077   counter 15x16 [682,3070] y18-43%  -> P
pos 14  x583-624 y3181-3241 42x61   864   no counter, two arms meeting at y3208  -> Y
        x629-663 y3182-3241 35x60 1,113   counter 17x18 [637,3191] y15-43%  -> P
        x671-705 y3180-3240 35x61 1,094   counter 16x15 [680,3192] y20-43%  -> P
```

D against P is the only pair on these rows that needs an argument, and it is
decided by the bowl's extent and what is left below it. Both cells' second
letter candidates carry a tall bowl: on row 13 the middle letter's counter spans
19-78 percent of the letter's height and the bowl closes on a 31-px run at 88
percent, after which only the 10-px stem reaches the baseline - a D. Its third
letter's counter spans 18-43 percent only, closes on a 32-px run at 45 percent,
and 68/88/98 percent carry nothing but an 8-px left stem - a P. On row 14 the
first letter has no counter and its two arms meet in one 17-px run at 45 percent
then continue as one 8-px stem - a Y; the other two letters repeat row 13's P
pattern (bowl closed at 45 percent, stem only below).

## Record write

Append only. The two notes are the transcription narrative; no other key is
written, so `notes`, `status`, `fields`, `checks`, `quality` and the rest keep
their bytes. Serialisation is the file's own, established by round-trip before
this ticket: `json.dumps(record, indent=1, sort_keys=True)`, no trailing
newline (round-trip reproduced 42,720 B exactly).

Two rows appended:

```
pos 13  5,226 B  sha256(span) a5ca6221a2a1
pos 14  4,391 B  sha256(span) 890ef7edce7f
```

### Before/after key diff (raw text, no re-serialisation)

`keydiff.py` scans both files as text, takes each top-level key's exact byte
span, and compares. `rows` is then split at its own element boundaries so every
row is compared separately. Output, verbatim:

```
top-level keys before: 14  after: 14
key            bytes     chars     verdict
annotations    206       206 B     identical
checks         121       121 B     identical
context        220       220 B     identical
created_at     22        22 B      identical
fields         749       749 B     identical
filename       14        14 B      identical
form_read      124       124 B     identical
image          310       310 B     identical
label_version  7         7 B       identical
notes          8362      8362 B    identical
quality        22        22 B      identical
rows           41961     41961     GROWS 12 -> 14 rows
  row 1  854       854 B     854 B     identical  191aa04377ac/191aa04377ac
  row 2  802       802 B     802 B     identical  8a7f13915219/8a7f13915219
  row 3  1381      1381 B     1381 B    identical  d7b7c513a188/d7b7c513a188
  row 4  1193      1193 B     1193 B    identical  c808f525e147/c808f525e147
  row 5  2119      2119 B     2119 B    identical  0e640c20d274/0e640c20d274
  row 6  2685      2685 B     2685 B    identical  b8143d11df64/b8143d11df64
  row 7  3479      3479 B     3479 B    identical  bebe9f3db138/bebe9f3db138
  row 8  3541      3541 B     3541 B    identical  2764cd23a830/2764cd23a830
  row 9  3365      3365 B     3365 B    identical  4b97683768e9/4b97683768e9
  row 10 2958      2958 B     2958 B    identical  9ed8424ac1c2/9ed8424ac1c2
  row 11 5013      5013 B     5013 B    identical  548db6351827/548db6351827
  row 12 4895      4895 B     4895 B    identical  b7ee351aa91a/b7ee351aa91a
  row 13 NEW       5226 B  sha a5ca6221a2a1
  row 14 NEW       4391 B  sha 890ef7edce7f
sheet_id       10        10 B      identical
status         13        13 B      identical

keys differing or missing: 0
rows 1-12 byte-identical: YES
```

Thirteen existing keys, all identical; twelve existing rows, all identical;
the only change is two appended elements.

## Verification

Gate `t722_verify.py` over the written record and the image, eight conditions,
exit 0:

```
[1] bbox parity        pos 13 and pos 14: record == measured          OK
[2] 3-px clear strips  all eight 0 px, except pos 13 left 15 px at
                       y3117-3122, which is inside the fused leading
                       dash band and is accounted for in [3]          OK
[3] dash accounting    pos 13 fused comp: 1,732 px inside the box,
                       247 px outside (dash tail); the other three
                       dash components 1,973 / 648 / 799 px, all
                       outside the box                                 OK
[4] ink identity       3,501 = 1,732 + 1,769 ; 5,067 = 3,292 + 1,775   OK
[5] one counter each   1,837 / 1,397 / 2,234 / 1,779 px                OK
[6] rule clearance     54.7 / 12.3 / 42.2 / 13.5 px                    OK
[7] 0 blue px in the party cell, both rows                            OK
[8] three printed letters per party cell, both rows                   OK

=== result ===
FAILS: none
```

C2 contract tests:

```
$ PYTHONPATH= /usr/bin/python3 -m unittest tests.test_c2_contract
Ran 10 tests in 0.033s
OK
```

QC overlay: `t722_qc_rows_13_14.jpg` (2x, crop x550-1400 y2990-3300; red = row
box, green = glyph, yellow = counter, blue = dash component, grey = rules).
A vision read of the overlay confirmed both rows' marks are closed ovals with
no crossing stroke, stem or top bar, and the words crops read Z-E-R-O; those
reads are cross-checks only, after the numbers.

## Comparison with the set manifest, after the write

`groundTruthVotes` was read only once the record above was on disk, and only to
report agreement. Positions 1-14:

```
pos  1 A     117 / 117   match      pos  8 APM    0 / 0    match
pos  2 AA      0 / 0     match      pos  9 APP    0 / 0    match
pos  3 AAC     0 / 0     match      pos 10 BP     0 / 0    match
pos  4 ADC     2 / 2     match      pos 11 NNPP   0 / 0    match
pos  5 ADP     1 / 1     match      pos 12 PRP    0 / 0    match
pos  6 APC    94 / 94    match      pos 13 SDP    0 / 0    match
pos  7 APGA    0 / 0     match      pos 14 YPP    0 / 0    match
mismatches: 0 of 14
manifest party not yet annotated: ZLP (manifest 1) - position 15, out of scope
```

Both new rows agree with the manifest. If they had not, the mismatch would be
recorded here and the record left as transcribed.

## Uncertainties

- The leading dash of row 13 is fused with the first figure: one component
  under both masks, 2,446 px (T637) / 1,979 px (record rule). The box's left
  edge x937 is read in the dash-free band y3079-3115; below y3116 the dash
  merges with the figure's lower-left wall. The box therefore starts 15 px
  inside the dash's own extent, and the strip check reports those 15 px rather
  than hiding them. Dash-only and figure ink cannot be attributed per pixel
  inside the merged wall, which is why the box carries the note's arithmetic
  (1,732 in, 247 out) instead of a claim about the wall itself.
- Row 14's two figures are one component under both masks, no all-paper
  column between them above y3238. The split at x1099/1100 is a saddle - the
  narrowest paper column between the facing walls, which touch over
  y3201-3209 - not a detected gap. It only affects the per-glyph ink, which
  sums exactly to the box; the box itself is the component's bounds.
- 14a's counter is closed on its right by its own right wall (x1075-1097 at
  50 percent). An earlier window that stopped at x1070 reported no counter and
  suggested an open mark; that was a clipped-window artefact, corrected here,
  and the closed-counter reading stands.
- 14b's lowest ink is y3239 under the record rule while the box bottom is
  y3240 (the T637 mask reaches it). The box is the T637 extent, so the base
  paint sits inside the box, not on its edge.
- IoU against the ten zero glyphs already on this sheet is 0.534 and 0.555
  (row 13), 0.473 and 0.604 (row 14), and the sheet's own 1 and 2 templates
  score inside the same band, so IoU is reported and not used to decide the
  digits. The counters and run profiles decide them.
- The party reading is a print reading, but the third letter of each group is
  the weakest of the six: both are P by the same test (bowl closed at 45
  percent, stem only below), so a D-versus-P confusion would have to affect the
  middle letter of row 13 and no other. The middle letter's counter spans 61
  percent of its height rather than the third letter's 25 percent, which is what
  separates them.
- Nothing here is a full-sheet reading. Position 15 (ZLP) and the four summary
  fields remain unread; the record stays `INCOMPLETE` and still carries no pass
  block.

## Files

```
evidence_t722/t722_band_probe.py|.txt      band probe
evidence_t722/t722_rules.py|t722_rules_refit.txt   seven-window rule fits
evidence_t722/t722_measure.py|.txt         verticals, first pass
evidence_t722/t722_slices.py|t722_slices_r13.txt|t722_slices_r14.txt
evidence_t722/t722_ascii.py|t722_ascii_coarse.py   ASCII maps
evidence_t722/t722_t637_boxes.py|t722_t637.txt     T637 component extents
evidence_t722/t722_measure_final.py|.txt   dual-mask components
evidence_t722/t722_boxes.py|.txt|.json     record-rule boxes and counters
evidence_t722/t722_numbers.py|.txt|.json   final numbers, ink identity, IoU, PIL re-measure
evidence_t722/t722_detail.py|.txt|.json    run profiles, words ink
evidence_t722/t722_words_blue.py|.txt|.json  words split on the blue mask
evidence_t722/t722_party2.py|.txt          party letters, counters, probe rows
evidence_t722/t722_verify.py|t722_verify_after.txt   8-condition gate
evidence_t722/build_record.py|keydiff.py|gt_compare.py   write and proofs
evidence_t722/SENT3-17.after_t722.json     the written record
evidence_t722/t722_qc_rows_13_14.jpg       QC overlay
docs/evidence/sentinel3/sent17_rows_13_14.md   this document (ec8abench copy)
```

Commit: record + this document, message
`Publish sheet_17 rows 13-14 annotation evidence (T722)`.