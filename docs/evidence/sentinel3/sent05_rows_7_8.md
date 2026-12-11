# T563: sheet_05 rows 7-8, verified and closed with no record change

Ticket T563. 2026-12-09 (UTC). Author: Pierce Anda.
Repo: `/home/pierce/work/naijaocr-bench`.
Scope: rows 7-8 of `labels/sentinel3/img/sheet_05.jpg` (APGA, APM), the two
record blocks, and `docs/evidence/sent05_rows_7_8.md`. No test rerun, no
admissibility CLI, no pass block, no fetch, no model call, no other rows.

## 1. Result

Rows 7 and 8 already exist in `labels/sentinel3/records/SENT3-05.json`. T553
wrote both blocks at 10:54Z, and T556 updated the shared note at 11:09:23Z,
before this ticket was dispatched. The ticket premise that only rows 1-6 are on
disk is stale: positions 1-8 are all present.

I read the record first, then checked the two cells against the page with the
same deterministic blue-ink mask used for the measured bboxes on rows 1-6. Both
cells hold no figure and no word. The only ink in them is the diagonal
cancellation stroke that crosses the unused rows. The blocks on disk already
record `state: UNREAD`, `votes: null` and no bbox, so they match the page. I did
not rewrite the record. A rewrite would have changed the bytes without changing
a fact.

Record before and after this ticket: 5,094 B, sha256
`ae62b63847656c13fc3408754d3ddbe1b637c0e9dce247aad5f9c8f13d8b1153`, 8 rows.

## 2. Evidence from the page

Image: `labels/sentinel3/img/sheet_05.jpg`, 3,072 x 4,096 RGB, 4,591,574 B,
sha256 `4d41db4453827fcd8031180b354e77f4537fd6f0857b5478585968072251a89b`.
This is the hash recorded by T398 and T410, so the pixels checked here are the
ones the earlier tickets read.

The test is structural. A digit or a word is a compact ink component: height
22-90 px, width/height below 3.5, at least 60 px of ink, and ink filling at
least 15 percent of its box. A cancellation stroke is flat or diagonal: it
fails the aspect test, or its fill is far below 15 percent. Rows 5 and 6 are
the controls; they hold values, so the test must find glyphs there.

| Position | Party | Figure-cell ink | Word-cell ink | Compact glyphs | Finding |
|---:|---|---:|---:|---:|---|
| 5 | ADP | 1,418 px | 2,695 px | 8 | `01` / ONE, control |
| 6 | APC | 2,890 px | 5,298 px | 9 | `90` / NINETY, control |
| 7 | APGA | 907 px | 1,479 px | 0 | cancellation strokes only |
| 8 | APM | 0 px | 2,169 px | 0 | cancellation strokes only |

Position 7 components: 222 x 16, 148 x 32, 97 x 24 and 50 x 7 px. All are flat
(width/height at or above 3.5) and none is a glyph. A 100 x 22 character map of
the figure cell shows two crossing diagonals and a horizontal stroke, the shape
of a cancellation mark, not a numeral.

Position 8 components: the figure cell has zero blue ink. The word cell holds
two diagonal strokes, 256 x 92 px at 6.4 percent fill and 74 x 86 px at 9.4
percent fill. Both are below the 15 percent glyph threshold.

The stroke is one long mark across the blank rows. Its extent at 20 px steps:

| y | x range | ink px |
|---:|---|---:|
| 2380 | 1233-1786 | 21 |
| 2420 | 1376-1737 | 26 |
| 2460 | 1491-1709 | 23 |
| 2500 | 1574-1674 | 17 |
| 2540 | 1636-1674 | 19 |
| 2560 | 1622-1662 | 16 |
| 2600 | 1592-1642 | 17 |
| 2640 | 1563-1623 | 15 |

The x range narrows to 1636-1674 at y 2540 and then widens to the left below
that point. That is two crossing strokes, not text. The measured pixel counts
and the full component list are in `docs/evidence/t563_measure.txt`.

A second pass at luminance below 110, which catches black print as well as blue
ink, found only the same blue cancellation strokes and thin neutral-grey
printed rules in both figure cells. It found no compact dark glyph. This rules
out a value written in black pen that the blue mask would miss.

## 3. The two record blocks, as they stand

Extracted from the record, not retyped:
`docs/evidence/t563_rows_7_8.json`.

```json
[
 {
  "note": "cell holds no figure and no word; only the diagonal cancellation stroke crosses it. Blank, not zero (rule 3.1)",
  "party": "APGA",
  "position": 7,
  "state": "UNREAD",
  "votes": null
 },
 {
  "note": "cell holds no figure and no word; only the diagonal cancellation stroke crosses it. Blank, not zero (rule 3.1)",
  "party": "APM",
  "position": 8,
  "state": "UNREAD",
  "votes": null
 }
]
```

There is no bbox on either block because there is no transcribed value to
locate. `schema/sheet_label.schema.json` requires `votes` and `bbox` only when
`state` is `PRESENT` (the `allOf` conditional on `rows.items`), and
`tests/test_c2_contract.py` states the same rule: a bbox is required on every
transcribed row. A box drawn around a cancellation stroke would claim a value
the page does not show. A blank is not a zero.

## 4. What this ticket did not do

I did not write to the record, add a bbox, add a pass block, rerun
`tests.test_c2_contract`, run the admissibility CLI, fetch anything, call a
model, or touch any other row or sheet. The reading was numpy and PIL only, so
the no-model-call condition holds.

The `form_read` block is unchanged from T410: `form_code` `EC8A`,
`header_identified` true, `rows_filled_observed` true, `read_at`
`2026-12-08T22:21:40Z`.

## 5. Verification

- Record parses as JSON, holds 8 rows at positions 1-8, each party once.
- Positions 7 and 8 are `UNREAD` with `votes: null` and no `bbox`.
- One annotation pass (`pierce`, pass 1), started 10:09:00Z, finished
  11:09:23Z, `tool_version` `handlabel-sentinel3/0.3.0`.
- Record bytes and sha256 before and after are identical; no write was made.
- Image sha256 matches the T398 fetch manifest and the T410 record row.

The last recorded C2 state for this sheet is from T553's after-run
(`docs/evidence/t553_cli_sheet05_after.txt`): C1p PASS, C1f PASS, C2 PASS, C3
FAIL, verdict Rejected, first failure C3, with the contract reason
`6 of 6 transcribed values carry a bbox`. The C2 contract test last passed 10
tests at that point (`docs/evidence/t553_c2_contract_tests.txt`). Those are
earlier transcripts, not a fresh run. T563 forbade a rerun, so the checker was
not executed here.

## 6. Limitations

1. One reader, one pass. No second person has read these rows.
2. The two rows are blank, not zero. Their `votes` stay `null`.
3. The ticket's premise was stale. Positions 1-8 were on disk when T563
   started, not 1-6.
4. The mask is tuned for the blue pen used on this form. The dark-pixel pass
   above is a cross-check, not an independent transcription.
5. No pass block was written because the ticket said none. The sheet still
   lacks positions 9-15 and is not a complete label.

## 7. Reproduction

    cd /home/pierce/work/naijaocr-bench
    .venv-bakeoff/bin/python docs/evidence/t563_measure_boxes.py

Output is `docs/evidence/t563_measure.txt`; the parsed component table is
`/home/pierce/.hermes/cache/scratch/t563/empty_cells.json`.

## 8. Artifacts

| Item | Path or hash |
|---|---|
| Record, unchanged | `labels/sentinel3/records/SENT3-05.json`, 5,094 B, `ae62b638…1153` |
| Rows 7-8 block extract | `docs/evidence/t563_rows_7_8.json` |
| Measurement script | `docs/evidence/t563_measure_boxes.py` |
| Measurement output | `docs/evidence/t563_measure.txt` |
| Image read | `labels/sentinel3/img/sheet_05.jpg`, `4d41db44…a89b` |
| Prior CLI transcript, C2 PASS | `docs/evidence/t553_cli_sheet05_after.txt` |
