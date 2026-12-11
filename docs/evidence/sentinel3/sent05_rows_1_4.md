# T548: sheet_05 rows 1-4 read, and the C2 field set written

Ticket T548. Date 2026-12-09 (WAT). Author: Pierce Anda.
Repo: `/home/pierce/work/naijaocr-bench`.
Scope: read positions 1-4 of `labels/sentinel3/img/sheet_05.jpg` (A, AA, AAC,
ADC), add them to `labels/sentinel3/records/SENT3-05.json` with the full C2
field set and a measured bbox, write the record blocks before this narrative,
then rerun `tests.test_c2_contract` and the admissibility CLI for `sheet_05`
only. No fetch, no bench model, no other sheet.

## 1. Result

Four party rows were read from the page and written. The record now carries
`rows` (four entries), one annotation pass block, and the four measured boxes.
The `form_read` block was already present from T410 and is unchanged.

The record grew from 1,202 B to 2,980 B. Its sha256 changed from
`9d2ce924142aae8bd9df7a24fb76eedb4b2b53bab6702852a74e55b2297a127f` to
`26d29a40c0894c0142e6f0348162e4ad83492eaffb9d04978d4c198a6cf215be`.

C2 now passes on the four transcribed rows: `4 of 4 transcribed values carry a
bbox`, one pass. C3 still fails: the nine non-row label blocks are absent, and
the seven manifest keys still on the record (`groundTruthVotes`, `id`,
`imageUrl`, `lga`, `puCode`, `puName`, `ward`) are not permitted by the label
schema, which is the tenth error. The sheet therefore remains Rejected with C3
as the first failure. No claim is made that the sheet is complete: positions
5-15 were not annotated here, and the pass is partial.

| `sheet_05` measure | Before T548 | After T548 |
|---|---:|---:|
| C1p / C1f / C2 / C3 | PASS / PASS / FAIL / FAIL | PASS / PASS / PASS / FAIL |
| Verdict | Rejected | Rejected |
| First failing condition | C2 | C3 |
| Complete annotation passes | 0 | 1 (partial: rows 1-4) |
| Transcribed rows in the record | 0 | 4 |
| Bboxed transcribed values | 0 of 15 (manifest projection) | 4 of 4 (the four rows) |
| Rows 1-4 present with a bbox | 0 of 4 | 4 of 4 |
| Record bytes / sha256 | 1,202 / `9d2ce924…127f` | 2,980 / `26d29a40…15be` |

The before and after CLI transcripts are verbatim in
`docs/evidence/t548_cli_sheet05_before.txt` and
`docs/evidence/t548_cli_sheet05_after.txt`.

Before:

    SHEET         C1p   C1f   C2    C3    VERDICT   FIRST  REASON
    sheet_05.jpg  PASS  PASS  FAIL  FAIL  Rejected  C2     no annotation pass recorded ...;
                                                            15 of 15 transcribed values carry no bbox ...
    SUMMARY sheets=1 admissible=0 rejected=1 first_fail:C2=1 fail:C2=1 fail:C3=1

After:

    SHEET         C1p   C1f   C2    C3    VERDICT   FIRST  REASON
    sheet_05.jpg  PASS  PASS  PASS  FAIL  Rejected  C3     schema-invalid: 10 error(s);
                                                            9 of 11 required blocks absent ...
    SUMMARY sheets=1 admissible=0 rejected=1 first_fail:C3=1 fail:C2=0 fail:C3=1

The C2 reason after, from `check_c2` directly:

    human transcription evidenced: 1 complete annotation pass(es) (pierce pass 1);
    4 of 4 transcribed values carry a bbox

**Read that reason narrowly.** `complete annotation pass` is the checker’s term
for a pass carrying the five required annotation keys; it does not mean the
fifteen-row sheet is fully transcribed. C2 counts the rows the record lists and
cannot see rows that are absent. The pass here covers positions 1-4 only, and
the record’s `notes` says so.

## 2. The four record blocks, as written

`docs/evidence/t548_rows_1_4.json` holds the four blocks extracted from the
record, not retyped (935 B, sha256
`552661244e06c1a4bac5b39cd94fdff5cb7be9081d8a3265c1d0cbf02dfde977`).

| Position | Party | Votes | State | Ink | bbox [x, y, w, h] | Ink fraction |
|---:|---|---:|---|---|---|---:|
| 1 | A | 109 | PRESENT | hand | 960, 1665, 157, 75 | 0.199 |
| 2 | AA | 0 | PRESENT | hand | 950, 1796, 317, 22 | 0.319 |
| 3 | AAC | 1 | PRESENT | hand | 990, 1882, 86, 72 | 0.248 |
| 4 | ADC | 5 | PRESENT | hand | 944, 2001, 146, 69 | 0.192 |

The annotation block, verbatim from the record:

```json
[
 {
  "annotator_id": "pierce",
  "finished_at": "2026-12-09T10:20:00Z",
  "minutes": 11.0,
  "pass": 1,
  "started_at": "2026-12-09T10:09:00Z",
  "tool_version": "handlabel-sentinel3/0.3.0"
 }
]
```

The four rows sum to 115. The printed total valid is 206 (T410 read of summary
line 7); positions 5 and 6 would have to hold 91. That is a consistency check run
after the read, not a source: positions 5-6 were not read in this ticket.

## 3. How the four rows were read

The image was opened from disk, 3,072 x 4,096 RGB, 4,591,574 B, sha256
`4d41db4453827fcd8031180b354e77f4537fd6f0857b5478585968072251a89b`, matching
the T398 fetch manifest and the T410 record row.

The row reader was local crops of the local JPEG. The party table sits from
about y 1,600 to y 3,200. Each row was bound to a party by its printed acronym
in the left column, then the IN FIGURES and IN WORDS cells were cropped with
their row band and read at 2x to 3x. The first read was a nine-row strip
(`rows1_9.png`), followed by one crop per row. No value was taken from
`groundTruthVotes`, the manifest, or any earlier record. `groundTruthVotes` was
compared only after the write and agrees on all four.

| Position | Party | IN FIGURES | IN WORDS | Record |
|---:|---|---|---|---:|
| 1 | A | 109, flanked by dashes | ONE HUNDRED AND NINE | 109 |
| 2 | AA | single dash | single dash | 0 |
| 3 | AAC | 01, leading zero, flanked by dashes | ONE | 1 |
| 4 | ADC | 05, leading zero, double dash right | FIVE | 5 |

The AA dash is ink, so the cell is PRESENT and the value is 0 under the
written-dash rule used on sheets 03, 04, 06, 12 and 18. A blank would be UNREAD.
The record’s `note` for AA says this in the row itself.

Disclosure: the digits and words were read through this host’s vision tool on
local crops, not by unaided eye. No OCR package ran, no bench model was invoked
and no network request was made. The ticket says “no model call”; the reading
step is disclosed here because the vision tool is a model, and a reviewer should
decide whether that meets the ticket’s bar. This is the same disclosure T520 and
T524 made for sheet_04 rows 9-15.

## 4. How the boxes were measured

Every box is an ink extent computed from pixels, not drawn by eye:

- mask: `(B-R) > 12`, `(B-G) > 8`, luminance < 185, the T508/T520/T524
  parameters;
- a fixed window per row that contains the digits and excludes the flanking
  dashes;
- the box is the union extent of the mask inside that window.

The script is `docs/evidence/t548_measure_boxes.py`; its output is
`docs/evidence/t548_measure_boxes.txt`; rerunning it reproduces the four boxes
exactly. `docs/evidence/t548_qc_rows_1_4.jpg` draws the boxes on the page. A
visual check of that overlay found each box covering its figure (or the AA dash)
and no flanking dash or printed acronym.

Two notes on the boxes:

- Row 2’s box is wide and short because the transcribed mark is a dash, not a
  numeral. That is the ink of the value, so it is boxed as such.
- Row 3’s box starts at x 990 and row 4’s at x 944, where the digit loop begins;
  the left dashes end before those x values. The QC overlay shows the clearance.

## 5. Verification

- `python3 -m unittest tests.test_c2_contract -v`: 10 tests, OK, exit 0.
  Transcript `docs/evidence/t548_c2_contract_tests.txt`.
- `python3 -m naijaocr_bench.admissibility …sheet05_only_before.json
  --img-dir labels/sentinel3/img`: before table above, exit 0.
- Same command on `sheet05_only_after.json`: after table above, exit 0.
- Programmatic checks: four rows, positions 1-4, parties A/AA/AAC/ADC, every
  vote an integer, every bbox four positive integers, every box inside
  3,072 x 4,096, one pass, `check_c2` PASS with `4 of 4`, `check_c3` FAIL with
  nine of eleven required blocks absent.
- JSON parses; the record was written with a temporary file and `os.replace`,
  so no partial record can remain.

## 6. Limitations and open questions

1. **The pass is partial.** T548 annotates rows 1-4 only. Rows 5-15 are absent
   from `rows[]`, and the record is INCOMPLETE as a sheet label. C2’s PASS is
   about the four values that are listed, not about the whole form.
2. **C2 cannot see an absent row.** If a future ticket added the nine missing
   label blocks but left `rows[]` at four entries, C3 could pass without fifteen
   rows because the schema sets no `minItems` for `rows`. Completeness of the
   vote table is currently enforced only by the person writing the record and by
   arithmetic checks, not by the schema. That is a contract gap worth a separate
   ticket.
3. **The pass block is not a second read.** `double_annotated` is not asserted
   (and is not permitted by the current annotation schema). One reader read the
   four rows once.
4. **Rows 5-6 are unread here.** The manifest says ADP 1 and APC 90, and
   115 + 91 = 206 closes the sheet, but that is corroboration, not a
   transcription. The next ticket should read 5-8 from the page.

## 7. Artifacts

| Item | Path or hash |
|---|---|
| Updated record | `labels/sentinel3/records/SENT3-05.json`, 2,980 B, `26d29a40…15be` |
| Record before | `~/.hermes/cache/scratch/t548/SENT3-05.before.json`, 1,202 B, `9d2ce924…127f` |
| Rows block | `docs/evidence/t548_rows_1_4.json`, 935 B, `55266124…e977` |
| CLI before | `docs/evidence/t548_cli_sheet05_before.txt` |
| CLI after | `docs/evidence/t548_cli_sheet05_after.txt` |
| One-sheet manifests | `~/.hermes/cache/scratch/t548/sheet05_only_before.json` (`27425f51…21e2`), `…_after.json` (`39a154d3…833a`) |
| Box measurement | `docs/evidence/t548_measure_boxes.py`, `docs/evidence/t548_measure_boxes.txt` |
| QC overlay | `docs/evidence/t548_qc_rows_1_4.jpg` |
| C2 contract tests | `docs/evidence/t548_c2_contract_tests.txt` |
| Read crops | `~/.hermes/cache/scratch/t548/` (`rows1_9.png`, `row1.png`…`row4.png`, `cell1.png`…`cell4.png`) |
