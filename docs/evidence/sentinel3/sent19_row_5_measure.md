# T787 — SENT3-19 position 5 (ADP): row 5 box re-measured tight, with the four-sides 0-ink proof

Ticket T787 [research], depth behind T784. Scope: position 5 only. Row 6 and every other
row are untouched; nothing in the contrib tree was written.

- sheet image `labels/sentinel3/img/sheet_19.jpg`, 3072 x 4096, 4 456 216 bytes,
  sha256 `026b8b29110cd50e3609f894512eb0b066ed48084051f73f399abf74f44cff50`
- method: T637 (`docs/evidence/t637_measure_boxes.py`), ink mask unchanged
  `(B-R)>12 and (B-G)>8 and lum<185`
- measured 2026-12-12, WAT
- row file (the deliverable): `docs/evidence/t787_row5_corrected.json`
- measurement run: `docs/evidence/t787_measure_row5.py` -> `t787_measure_log.txt`
- gate run: `docs/evidence/t787_validate_row5.py` -> `t787_validate_log.txt`

---

## 1. Before / after, position 5

| field | before (on disk) | after (T787) | why |
|---|---|---|---|
| `position` | 5 | 5 | unchanged |
| `party` | ADP | ADP | unchanged; S/N "5" prints next to ADP on the sheet |
| `votes` | `null` | `1` | the printed IN WORDS cell of this row reads ONE; the figures cell carries the writer's dashed `-001-` |
| `state` | `UNREAD` | `PRESENT` | a value is transcribed, and it is boxed |
| `ink` | `hand` | `hand` | already the canonical key (`ROW_KEYS`) |
| `bbox` | `[873, 2045, 2021, 25]` | `[896, 1888, 433, 77]` | measured extent of this cell's ink |
| box x | 873 – 2893 | 896 – 1328 | 2 021 px wide -> 433 px |
| box y | 2045 – 2069 | 1888 – 1964 | 25 px tall -> 77 px |
| page width covered | 66 % | 14 % | one cell, not one line of the form |
| y vs. position 5's cell (y 1850-1966) | 0 px of overlap | fully inside | the old strip sits in position 6's band y 1995-2079 |
| intersection with the cell | 478 x 0 px = **0 px²** | 433 x 77 px inside | the old box does not touch the cell it is meant to bound |
| ink inside the box | 12 315 px, fill 0.244 | 5 865 px, fill 0.176 | the old count equals the "Total ink 12 315 px" its own `.md` reports for the full-line crop |
| four-sides 0-ink proof | none | left 0, right 0, top 0, bottom 0 -> PASS | see section 2 |
| corroborating printed words cell | not read | ONE (ink x1477-1645 y1891-1957; tesseract `--psm 8` -> `ONE`) | independent of the figures cell |
| schema (`sheet_label.schema.json`) | VALID | VALID | the shape does not change |
| C2 (`admissibility.check_c2`) | PASS | PASS | **see section 4 — C2 could not have caught this** |

The row's own note before: *"Ink bands detected at y~2045–2070: 11 connected components
spanning x2150–x2893, including a 761-px marginal mark at x2150–x2196 ... no single-digit
glyph identifiable"*. That is 700 px below and 800 px right of the cell: y2045-2070 is
**position 6's** line, and x2150-2893 is the form's officials-and-agents name list at the
right edge, not a figures column. Both are visible in `t787_old_box_strip.jpg` and
`t787_right_region.jpg`.

---

## 2. The four-sides 0-ink proof (verbatim from `t787_measure_log.txt`, section 5)

```
5. FOUR-SIDES 0-INK PROOF
   the pixel line immediately outside each side of the box, inside the
   window, must carry zero ink; zero on all four sides is the proof that
   the box is tight and cut nothing off.
     left    x= 895        y 1888-1964      ink 0
     right   x=1329        y 1888-1964      ink 0
     top     y=1887        x  896-1328    ink 0
     bottom  y=1965        x  896-1328    ink 0
     -> PASS  0 ink on all four sides: the box is tight

   3-px ring outside each side:  L 0  R 0  T 0  B 0
```

Window (section 3 of the same log): x 878-1355, y 1850-1988 = 478 x 139 px, 5 865 ink px.
Tight box (section 4): `[896, 1888, 433, 77]`, 5 865 ink px, fill 0.176,
clearance L 18 px, R 27 px, T 38 px.

Position 6 is not touched and not entered: 0 blue ink in y 1965-1988 (section 6), and the
sixth ink band begins at y 1995.

---

## 3. How the cell was fixed from print, not from votes

Nothing in the window was taken from an answer key; the geometry comes from the sheet.

1. **Vertical rules** `x 871-877` and `x 1356-1362` bound the IN FIGURES column
   (measured on the row-5 band, coverage > 0.75).
2. **Horizontal rules** in that column, neutral-dark at > 60 % coverage, come in centres
   1505.5, 1618.0, 1731.5, **1845.5**, **1962.0**, 2078.5, 2198.0, 2321.0, 2442.5
   (row pitch ~113-120 px). Position 5's cell is opened by the rule at y 1842-1849 and
   closed by the baseline at y 1958-1966.
3. **Handwritten bands** in the same column: 1404-1509, 1540-1628, 1653-1734, 1755-1837,
   **1889-1964**, 1995-2079, 2120-2192, 2267-2286, 2395-2410. The fifth band is the entry.
4. **Row identity by print**: the S/N column prints 5 across y ~1897 and the party column
   prints ADP there, with ADC above and APC below (read on `left_A_1330_1800.jpg` and
   `left_B_1790_2260.jpg` in the scratch dir; not shipped). So band five is position 5.
5. **Components** in the cell (4-connected, >= 8 px): 451 px x896-958 (left dash),
   4 674 px x988-1135 (two loops "00"), 126 px x1181-1187 y1888-1924 (vertical stroke, no
   flag or serif — a "1" stroke), 51 px x1187-1192, 560 px x1252-1328 (right dash). The
   outermost two marks are the dashes this writer puts either side of every figure on the
   sheet (the same convention appears on positions 3 and 4), and they set the box width.
6. **Value**: the IN WORDS cell reads ONE (two components, ink x1477-1645 y1891-1957,
   tesseract `--psm 8` -> `ONE`), agreeing with the stroke in the figures cell. Hence
   `votes: 1`, `state: PRESENT`.
7. **One documented merge**: the two zero loops are inked *across* the printed baseline, so
   rows y 1958-1964 of the box overlap the rule band. The rule is neutral print
   (`|B-R|<16`) and the ink mask drops it; the pixel line under the box, y 1965-1966, is
   that rule, not pen (section 6 of the log prints the per-row blue count, neutral count
   and median colour). This is why the bottom proof line is at y 1965 and not at the rule.

---

## 4. What the contract gates could not see (mutation controls)

`t787_validate_log.txt`, one row at a time, scaffold `docs/examples/example_label.json` with
its rows replaced by the row under test and the record's own annotation pass:

| control | schema | C2 |
|---|---|---|
| BEFORE row as on disk (`votes: null`, box `[873,2045,2021,25]`) | VALID | **PASS** |
| AFTER row (`votes: 1`, box `[896,1888,433,77]`) | VALID | PASS |
| M1 PRESENT row with the bbox deleted | ERROR | FAIL — `position 5: missing bbox` |
| M2 `votes: null`, `state: UNREAD`, bbox kept | VALID | **PASS** |
| M3 box moved back to the on-disk strip `[873,2045,2021,25]` | VALID | **PASS** |
| M4 correct-size box shifted +40 px in x and y | VALID | **PASS** |
| M5 degenerate 1x1 box at the page origin | VALID | **PASS** |

Two findings, both against the ticket's premise:

1. The ticket says *"votes null with a bbox present, which the C2 shape rule forbids"*.
   Measured: **C2 does not forbid it.** `_unboxed_values` skips any row whose `votes` is
   `None` before counting (`naijaocr_bench/admissibility.py:294-330`), so the on-disk shape
   is simply not counted, and C2 passes with "4 of 4 transcribed values carry a bbox". The
   schema's `allOf` conditional only *requires* `votes` + `bbox` when `state == PRESENT`; it
   never forbids a box on an unread row.
2. No gate reads *where* the box is — only that a box exists with `w > 0, h > 0`. M3, M4 and
   M5 all pass, including a 2 021-px full-line union that misses the cell entirely and a
   1-px box at the origin. The four-sides ink proof is therefore the only evidence in this
   repository that separates a real cell from a plausible one. That is the depth T787 adds
   behind T784: T784's verdict cannot rest on a green C2.

The parent manifest `labels/sentinel3/records/SENT3-19.json`, judged as a whole, fails both
gates for reasons unrelated to position 5 (flat shape, `groundTruthVotes` present,
`ink_hand` on positions 1-4 and 13-15; 17 schema errors, 9 of 11 required blocks absent).
That is out of T787's scope and untouched — recorded here so no one reads the row-level PASS
as a record-level PASS.

---

## 5. Evidence table

| claim | evidence |
|---|---|
| image identity and size | `t787_measure_log.txt` header; sha256 re-hashed in `t787_row5_corrected.json` |
| IN FIGURES column bounds x 871-877 / x 1356-1362 | `t787_measure_log.txt` docstring geometry + vertical-rule scan (coverage > 0.75 over y 1860-1955) |
| cell rules y 1842-1849 and y 1958-1966 | `t787_measure_log.txt` section 1 (rule centres) |
| fifth band y 1889-1964 is position 5 | section 2 bands + S/N and party reads; record note for positions 3/4 uses the same dashed-figure convention |
| tight box `[896,1888,433,77]` | section 4 of the log; `t787_measured_row5.json`; asserted equal to the row file in `t787_validate_row5.py` |
| 0 ink on all four sides | section 5 of the log |
| ink under the box is the printed rule, not pen | section 6 of the log (per-row blue / neutral / median rgb) |
| nothing reaches position 6 | section 6 (0 blue ink in y 1965-1988) + band six at y 1995 |
| value 1 | IN WORDS cell, section 10 of the log (`ONE`, ink x1477-1645 y1891-1957); figures-cell components in section 7 |
| old box has 0 px² of the cell | `t787_validate_log.txt`, "why the before box cannot be position 5" |
| old box is one line of the form | 12 364 ink px in y 2045-2070 across 25 components from x873 to x2893; `t787_old_box_strip.jpg`; names column `t787_right_region.jpg` |
| C2 and schema both pass the defective row | `t787_validate_log.txt` BEFORE row + controls M2/M3 |

---

## 6. Limitations and uncertainty

- **One genuine reading ambiguity.** The two loops in the figures cell have a horizontal
  stroke running through both, which can be read either as this writer's dash-and-figure
  habit or as a cancellation. Two independent signals say `1`: the isolated vertical stroke
  at x1181-1192 y1888-1924 (no flag, no serif — not a "1" with a head, but not a dash
  either) and the *printed* IN WORDS cell of the same row, which reads `ONE` with no
  ambiguity. If an adjudicator reads the loops as a struck-out `00`, the value would be `0`,
  not `1`. The box does not change either way: `[896,1888,433,77]` bounds the whole entry
  including both dashes. Recommend a second pass before this value is published.
- Single annotation pass (`hopkins` pass 1, 37.0 min). No second annotator, no adjudication
  record — C2 counts one complete pass, which is the minimum it accepts.
- The box bottom overlaps the printed baseline for 7 rows. Unavoidable: the writer's zeros
  cross the rule. Documented in the note and in section 3, item 7, rather than hidden by
  trimming the box to y 1957 (which would cut the entry).
- `_bbox` in admissibility requires `w > 0, h > 0`; the corrected box satisfies both. The
  box is axis-aligned: the measured rule slope is <= 0.0024 px/px, so a rotated box would be
  false precision.
- **Flagged, not fixed (out of scope):** positions 1 and 2 carry boxes at x 2091-2350 and
  x 2069-2350 (`SENT3-19_rows_1_2.json`), i.e. to the right of the IN WORDS column, inside the
  block of the form that carries the officials' and agents' names (`t787_right_region.jpg`);
  their ink fill is 0.385 and 0.337, far denser than a figure cell (position 5: 0.176). Their
  y values, 1763-1836 and 1995-2080, match the measured handwritten bands 4 and 6 rather than
  1 and 2. Both the column and the row look wrong, and I have not established the cause. Not
  T787's rows; untouched; worth its own ticket.
- The scratch crops used for the S/N, party and words reads live in
  `/home/pierce/.hermes/cache/scratch/t787/` and are pruned after 24 h idle. The reads they
  support are reproducible from the shipped scripts; the crops themselves are not shipped.

---

## 7. Reproduce

```
cd /home/pierce/work/naijaocr-bench
python3.12 docs/evidence/t787_measure_row5.py    # window, box, four-sides proof, components
python3.12 docs/evidence/t787_validate_row5.py   # schema, C2, mutation controls
```

## 8. Files

| file | bytes | sha256 (first 16) |
|---|---|---|
| `docs/evidence/t787_row5_corrected.json` | 3 669 | `c305bb77f5583b06` |
| `docs/evidence/t787_measure_row5.py` | — | — |
| `docs/evidence/t787_measure_log.txt` | 27 811 | `08a113b799ca49f6` |
| `docs/evidence/t787_measured_row5.json` | 1 352 | `3d4aca853d97355e` |
| `docs/evidence/t787_validate_row5.py` | — | — |
| `docs/evidence/t787_validate_log.txt` | 4 232 | `3c0a22712198002c` |
| `docs/evidence/t787_row5_qc.jpg` | 290 571 | `3cba56c33f9d8f5a` |
| `docs/evidence/t787_old_box_strip.jpg` | 40 396 | `bdebf36fe44e3e00` |
| `docs/evidence/t787_right_region.jpg` | 101 732 | `3b6dff02f1de2324` |

Fold hint (for T784): replace `rows[4]` of `labels/sentinel3/records/SENT3-19.json` with the
object under `row_5` in `t787_row5_corrected.json`. Nothing else in that record changes.