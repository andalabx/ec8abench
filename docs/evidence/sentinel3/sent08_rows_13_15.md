# T641 — SENT3-08: rows 13-15 and the C2 pass block

Result: positions 13, 14 and 15 (SDP 0, YPP 0, ZLP 0) are appended to
`labels/sentinel3/records/SENT3-08.json` with measured boxes. The record now
carries all fifteen party rows of the sheet, none UNREAD, and one complete C2
pass block. C2 passes: *1 complete annotation pass, 15 of 15 transcribed values
carry a bbox*. Record SHA-256 after the write:
`81465ad8c57096aba85821da52cc8f5224a7d994af167af368b7d386dd69a029`.

## Protocol

Scope: sheet_08 only, positions 13-15 only, no network, no other sheet, no other
record. The record was read before anything was written. It held twelve rows and
no `annotations` key, so the ticket's premise held and no stale-record close was
needed. The image is `labels/sentinel3/img/sheet_08.jpg`, 3072 x 4096,
3,718,473 bytes, SHA-256
`58e2d6d6da95c1015ea17b5291e5c264f6cabb95451e764f3d70dbf22f519da8`.

## Method

The T637 method, unchanged: the blue-minus-red mask `(B-R) > 12`, `(B-G) > 8`,
luminance `< 185`; a band probe to find the three row bands; per-slice column
runs to separate each loop from its pen dashes; an ASCII map at full pixel
resolution; a fixed window per row holding the loop only; the tight ink extent
inside that window as the bbox; a QC overlay; and an independent PIL pixel-loop
re-measure of every box with the same thresholds.

Scripts and outputs in `docs/evidence/`: `t641_band_probe.py/.txt`,
`t641_slices.py/.txt`, `t641_ascii.py/.txt`, `t641_measure_boxes.py/.txt`,
`t641_write_rows.py/.txt`, `t641_checks.py/.txt`,
`t641_qc_rows_13_15.jpg`, `t641_qc_rows_13_15_full.jpg`.

Bands measured: 3008-3093 (row 13 figure), 3122-3143 (a pen dash),
3146-3222 (row 14 figure), 3264-3336 and 3343-3351 (row 15 loop and its base arc, the second band
extended to 3351 by two 1 px specks).

## Evidence table

| pos | party | state | votes | bbox [x, y, w, h] | ink px | frac | window | dash merge |
|----|-------|-------|-------|-------------------|--------|------|--------|------------|
| 13 | SDP | PRESENT | 0 | [971, 3008, 69, 64] | 901 | 0.204 | x 971-1039, y 3004-3074 | leading dash crosses left edge; trailing dash crosses right edge |
| 14 | YPP | PRESENT | 0 | [976, 3122, 89, 92] | 1209 | 0.148 | x 976-1064, y 3118-3215 | leading dash crosses left; trailing dash crosses right |
| 15 | ZLP | PRESENT | 0 | [971, 3264, 93, 87] | 1018 | 0.126 | x 965-1063, y 3258-3350 | trailing dash crosses right; two 1 px specks below the base are outside the box |

Read basis, from the pixels rather than from any vote table:

- Row 13: one loop, x 971-1039, y 3008-3071. Top bar x 1004-1013 widening to
  x 986-1016; left arc down x 971-992; right side x 1025-1039, written light
  and out of the strict threshold for twelve rows y 3031-3042 (visible at
  `lum < 215`), re-entering solidly at y 3043; base arc x 987-1027. The words
  cell reads "ZERO" in block capitals.
- Row 14: one loop, x 976-1064, y 3122-3213, with a pen-start hook inside the
  upper left at x 997-1011, y 3128; left arc x 976-985; right side x 1054-1064;
  base arc x 993-1043. Words "ZERO".
- Row 15: one loop, x 971-1063, y 3264-3350; top bar x 1024-1036 widening to
  x 996-1043; left arc x 971-982; right side x 1054-1063; base arc x 992-1032 at y 3343-3350.
  Words "ZERO". Two 1 px specks at x 1013 and x 1015 on y 3351 are excluded from
  the box and named in the row note.
- Party cells: the printed column reads SDP, then YPP, then ZLP on the three
  rows. All three figure cells hold a written zero, so `state` is PRESENT with
  `votes` 0; an empty cell would have been UNREAD with no bbox.

## Rows 1-12 byte-equal after the write

The raw JSON text of each row object was brace-matched out of the file before
and after the write and compared without re-serialisation. All twelve are
identical:

| row | party | bytes | sha256 (12) | status |
|-----|-------|-------|-------------|--------|
| 1 | A | 453 | 8fc2ed0d4831 | IDENTICAL |
| 2 | AA | 366 | 3404e2149864 | IDENTICAL |
| 3 | AAC | 573 | 5513ee29484c | IDENTICAL |
| 4 | ADC | 447 | 5b7e4024c308 | IDENTICAL |
| 5 | ADP | 484 | d71434e6e7aa | IDENTICAL |
| 6 | APC | 803 | d4dde49aed64 | IDENTICAL |
| 7 | APGA | 824 | a08d453f7689 | IDENTICAL |
| 8 | APM | 1233 | 30a5b067b66d | IDENTICAL |
| 9 | APP | 1043 | dfd3aca771fd | IDENTICAL |
| 10 | BP | 1000 | 28e1b9946536 | IDENTICAL |
| 11 | NNPP | 1156 | 00ea41620888 | IDENTICAL |
| 12 | PRP | 988 | 1be87c6abfb5 | IDENTICAL |

`BYTE_EQUAL_ROWS_1_12 True`. The independent re-measure returns every one of
the fifteen boxes EXACT (edge slack 0 px). Ring ink outside the three new boxes
is confined to the merges named in the notes: row 13 L 6 / R 7, row 14 L 8 /
R 8, row 15 R 3, with rows 13 and 14 clean above and below, and row 15's bottom
ring holding only the two specks at y 3351.

## Record

- before: 13,977 bytes, SHA-256
  `e5ecca46c3ca00e671370868d1136f16e37e0ab66bff410a687eb6c99e827eac`
- after: 18,691 bytes, SHA-256
  `81465ad8c57096aba85821da52cc8f5224a7d994af167af368b7d386dd69a029`
- rows: 15, positions 1-15, all PRESENT, all `ink: hand`, all boxed
- vote sum 480, equal to the printed total of 480 on the sheet; the manifest
  row was compared only after the write and all fifteen agree
- `groundTruthVotes` byte-equal to the before-copy

## C2 pass block

```json
{
 "annotator_id": "pierce",
 "finished_at": "2026-12-09T18:50:21Z",
 "minutes": 19.5,
 "pass": 1,
 "started_at": "2026-12-09T18:30:50Z",
 "tool_version": "handlabel-sentinel3/0.3.0"
}
```

Row count: fifteen rows, positions 1-15, stated in the record notes appended
with this pass. The annotations schema sets `additionalProperties: false`, so
the block itself carries only the six contract fields. UNREAD rows: none.

`check_c2` on the record as written:

```
after T641    rows in record 15   rows C2 judges 15   boxed 15 of 15
              C2 PASS  human transcription evidenced: 1 complete annotation
              pass(es) (pierce pass 1); 15 of 15 transcribed values carry a bbox
```

Gate control, in memory only: removing the ZLP bbox makes C2 FAIL with
`1 of 15 transcribed values carry no bbox (e.g. rows[14].bbox)`; removing the
pass block makes C2 FAIL with `no annotation pass recorded`. The written record
passes both.

## Contract test

```
python3 -m unittest tests.test_c2_contract
```

```
..........
----------------------------------------------------------------------
Ran 10 tests in 0.030s

OK
```

## Limitations and open questions

- The votes are 0 for all three rows and `groundTruthVotes` was present in the
  record file as the ticket required it to remain untouched, so its values were
  necessarily visible before the write. The transcription was taken from the
  ink: the ASCII maps, the slices, the 6x crops and the measured extents. The
  manifest comparison was run afterwards; the only soft spots left are row
  13's light right edge and the three dash-merged box edges.
- Row 13's right side is genuinely weak ink for twelve rows; at the strict
  threshold the loop closes only by the y 3043 re-entry, which is why the note
  states the looser-threshold evidence rather than claiming a clean oval.
- Each of the three boxes shares one edge with a pen dash where the dash crosses
  the loop. The dash cannot be cut without clipping the figure, so the edge is
  dash ink at those rows; this is named in each note and confirmed by the ring
  scan.
- C3 still fails on this record: 10 schema errors, 9 of 11 required blocks
  absent (`label_version`, `sheet_id`, `created_at`, `image`, `context`,
  `quality`, `fields`, `checks`, `status`). That is outside this ticket, which
  asked only for the C2 pass block; the record is now C2-complete and not yet a
  full label.

## Next

SENT3-08 needs its C3 blocks (`label_version`, `image` with the measured
SHA-256, `context`, `quality`, the four summary `fields`, `checks`, `status`)
before it can be read as a full label, and a second annotation pass if the
batch's two-pass rule applies. Neither is in this ticket's scope. The other
nineteen sheets are untouched.

