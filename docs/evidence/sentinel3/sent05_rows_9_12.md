# T564: sheet_05 rows 9 to 12 annotated to the C2 field set

Ticket T564. Date 2026-12-09 (WAT). Author: Pierce Anda.
Repo: `/home/pierce/work/naijaocr-bench`.

Scope: read rows 9 to 12 of `sheet_05.jpg` (APP, BP, NNPP, PRP) and write the
four record blocks into `labels/sentinel3/records/SENT3-05.json` before any
narrative. No pass block, no fetch, no model call, no other rows.

## 1. Result

Four rows were read from `labels/sentinel3/img/sheet_05.jpg` and appended at
positions 9 to 12. None of the four carries a figure or a word. Each figures
cell is blank and each words cell holds only the diagonal cancellation stroke
that runs across the unused rows, so all four are recorded `UNREAD` with
`votes: null`, no `bbox`, and a note that states what was measured.

The record now holds 12 rows, up from 8, and grew from 5,094 B to 7,889 B. Its
sha256 changed from
`ae62b63847656c13fc3408754d3ddbe1b637c0e9dce247aad5f9c8f13d8b1153` to
`725d21d97a2f1cdea50365f08c92fcf857a7803cc02c1c62773ba4676679c6e6`.

Rows 1 to 8 are byte-identical to the pre-ticket state, `groundTruthVotes`,
`form_read`, `annotations` and every manifest key are unchanged, and there is
still exactly one annotation pass.

C2 read PASS before and after. It still reports `6 of 6 transcribed values carry
a bbox`, because an `UNREAD` row is not a transcribed value. C3 and
`validate_label` return the same counts as before, and the admissibility verdict
line is identical. The four rows therefore add coverage without changing any
verdict. That is the honest outcome for blank cells, and it is also why C2 does
not move: C2 counts the values that exist, not the rows the form prints.

## 2. The four rows, as written

Image: 3,072 x 4,096, 4,591,574 B, sha256
`4d41db4453827fcd8031180b354e77f4537fd6f0857b5478585968072251a89b`.

| Position | Party | Row band (y) | IN FIGURES | IN WORDS | Votes | State | bbox |
|---:|---|---|---|---|---:|---|---|
| 9 | APP | 2553-2665 | blank | stroke only | null | UNREAD | none |
| 10 | BP | 2665-2778 | blank | stroke only | null | UNREAD | none |
| 11 | NNPP | 2778-2892 | blank | stroke only | null | UNREAD | none |
| 12 | PRP | 2892-3005 | blank | stroke only | null | UNREAD | none |

Measured ink, from `docs/evidence/t564_measure.txt`:

| Position | Blue-mask pixels, figures cell x930-1225 | Glyph components in x985-1205 | Stroke extent in words cell `[x,y,w,h]` |
|---:|---:|---|---|
| 9 | 0 | none | 1548, 2553, 120, 112 |
| 10 | 0 | none | 1445, 2665, 165, 113 |
| 11 | 0 | none | 1344, 2778, 198, 114 |
| 12 | 0 | none | 1234, 2892, 238, 113 |

The four blocks are also on their own at `docs/evidence/t564_rows_9_12.json`,
extracted from the written record rather than retyped.

The annotation block was not touched and no second pass was added:

```json
[
 {
  "annotator_id": "pierce",
  "finished_at": "2026-12-09T11:09:23Z",
  "minutes": 60.4,
  "pass": 1,
  "started_at": "2026-12-09T10:09:00Z",
  "tool_version": "handlabel-sentinel3/0.3.0"
 }
]
```

## 3. How the rows were bound to parties

The row geometry was fixed from the page, not from an assumed row pitch and not
from the manifest. Printed row numbers in column x300-420 form bands at
2470-2521, 2584-2634, 2696-2747, 2809-2862, 2923-2976 and 3038-3091. Printed
acronyms in x700-1000 form bands at 2450-2504, 2564-2617, 2677-2731, 2789-2844,
2903-2958 and 3015-3073, one per row number.

The acronym column was then read on crops and the binding checked on an overlay
with the four candidate bands drawn: each band contained exactly one printed row
number and one printed acronym, and no printed row text was cut. The bands read
8 APM, 9 APP, 10 BP, 11 NNPP, 12 PRP.

One observation that belongs to rows outside this ticket. The printed row-number
bands on the page are row 7 at y2359-2408 and row 8 at y2470-2521, so the row 7
cell is about 2327-2439 and the row 8 cell about 2439-2551. T563 measured
positions 7 and 8 in bands 2295-2390 and 2390-2490, which sit about half a row
high: its band 7 straddles the row 6/7 boundary and its band 8 straddles the row
7/8 boundary. Both bands did contain blank cell and cancellation stroke, so its
conclusion is likely still right, but the bands are not the cells it names.
Rows 7 and 8 were not re-read or edited by this ticket; they should be re-checked
before sheet_05 is closed.

## 4. How the cells were read

Every row was cropped as a single strip at 1.6x to 2.2x, figures cell and words
cell visible together, and read on the local JPEG. The determinism is bounded:
the read is a human judgement assisted by the host vision tool, and no OCR
package, bench model or network request was used. The same method was disclosed
for rows 9 to 12 of `sheet_04.jpg` under T520, and the same judgement about
"no model call" applies.

The pixel measurement is separate from the read and is fully reproducible:

1. The blue mask is the T508/T520/T524/T548/T556 parameter set,
   `(B-R) > 12`, `(B-G) > 8`, luminance < 185.
2. The figures cell x930-1225 contains 0 mask pixels in all four bands.
3. A component census in the cell interior x985-1205, clear of the printed
   rules, returns no component at all at 40 px minimum area, under both the
   standard mask and a looser blue mask that reaches pale ink.
4. The only ink in each row is in the words cell, and its extent moves left as
   the band moves down (x1548, 1445, 1344, 1234). A word would not do that. It
   is the diagonal stroke crossing the rows, seen again on each strip.

Conclusion, stated narrowly: on this JPEG there is no digit in the figures cell
and no word in the words cell for rows 9 to 12. What is there is a cancellation
stroke. That is reported as `UNREAD`, not as 0, because rule 3.1 makes a blank
cell UNREAD and a written zero or a single dash PRESENT. A diagonal strike is
neither.

The rule choice is the same one T553 applied to positions 7 and 8 in this file,
so the four new blocks are consistent with the two blocks above them.

## 5. Verification, with the numbers that came back

`docs/evidence/t564_checks.txt`, 15 of 15 pass: twelve rows, positions 1 to 12
in order, the first twelve contract parties in order, rows 1 to 8 byte-identical
to the pre-ticket record, rows 9 to 12 the parties and state above, votes null,
no bbox on any UNREAD row, a bbox on every PRESENT row, four rows added, one
unchanged pass block, `groundTruthVotes` byte-equal, `notes` preserved as a
prefix with one sentence appended, every other original key byte-equal, and
every existing box inside 3,072 x 4,096.

| Check | Before | After | Evidence |
|---|---|---|---|
| `check_c2(record)` | PASS, 6 of 6 | PASS, 6 of 6 | `t564_checks.txt` |
| `check_c3(record)` | FAIL, 10 schema errors, 9 of 11 blocks absent | identical | `t564_checks.txt` |
| `schema.validate_label(record)` | 16 errors | 16 errors, same lines | `t564_checks.txt` |
| Admissibility CLI | `PASS PASS PASS FAIL Rejected C3` | identical | `t564_cli_before.txt`, `t564_cli_after.txt` |
| Full suite, Python 3.12 | - | 81 tests OK | `t564_unittest.txt` |

## 6. What changed

- `labels/sentinel3/records/SENT3-05.json`: four rows appended at positions 9 to
  12, and one sentence appended to `notes`. No other key was rewritten or
  reordered.
- `docs/evidence/sent05_rows_9_12.md`: this note.
- `docs/evidence/t564_rows_9_12.json`, `t564_measure_boxes.py`,
  `t564_measure.txt`, `t564_qc_rows_9_12.jpg`, `t564_checks.py`,
  `t564_checks.txt`, `t564_cli_before.txt`, `t564_cli_after.txt`,
  `t564_unittest.txt`: supporting evidence.

No image, schema, fixture, manifest or other record was edited. No network
request was made. The repository has no git work tree here, so nothing was
committed.

## 7. Limits and uncertainty

- Four `UNREAD` rows are a finding about legibility, not a reading. If a later
  reviewer decides a cancellation stroke means zero on this form, the blocks
  would need changing in a versioned correction, not in place.
- The ticket asked for a measured bbox on each row. There is nothing to box: the
  value does not exist, and C2 item 6 requires a box only on a `PRESENT` row.
  The measured extent of the only ink, the stroke, is recorded in each row note
  and in `t564_measure.txt`, so the measurement is not lost.
- One pass, one reader. There is no second opinion on these four rows and no
  inter-annotator agreement.
- The annotation block still covers rows 1 to 8 only, and its `finished_at` of
  11:09:23Z predates this read. Nothing in the record timestamps T564 except the
  `notes` sentence. C2 does not check timestamps against row content, so it
  passes anyway.
- The blue mask is tuned to the ballpoint on this sheet. A pencil entry would be
  invisible to it, which is why the read was also done on plain crops and why
  the component census was repeated with a looser mask. Neither found ink.

## 8. What is left

1. Rows 13 to 15 of `sheet_05.jpg` (SDP, YPP, ZLP) still need the same read.
2. Rows 7 and 8 should be re-measured on the cells their printed row numbers
   name, because the T563 bands straddle two rows (section 3). This ticket did
   not touch them.
3. The closing pass block for `sheet_05` is still owed and is the fix for the
   timestamp gap in section 7.
4. C3's nine missing blocks (`fields`, `context`, `image`, `quality`, `checks`,
   `status`, `sheet_id`, `label_version`, `created_at`) are untouched. The sheet
   cannot become admissible without them.
5. A C2 rule that counts the contract's fifteen parties and fails when a row is
   missing would make a 12 of 15 record visible as incomplete. It belongs in its
   own ticket.

## 9. Blockers

None for this ticket.
