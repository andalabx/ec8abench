# T695: sheet_13 — the C2 pass block, and the fifteen positions it covers

Ticket T695. Date 2026-12-11 (UTC, written 20:05Z). Author: Pierce Anda.
Repo: `/home/pierce/work/naijaocr-bench`.
Subject: `labels/sentinel3/records/SENT3-13.json` (sheet_13, IFE EAST / MOORE /
IFE CITY COLLEGE I ILESHA ROAD, PU 29/13/01/001).
Scope: the sheet-level C2 pass block, written once position 15 had been read, with
all fifteen positions named, a per-row verdict recorded, and every
`groundTruthVotes` mismatch left unedited. The row-level evidence is
`docs/evidence/sent13_row_15.md`; this document is the sheet-level one.

## 1. Result

The last unread party row on sheet_13 was position 15 (ZLP). With it written, all
fifteen printed party rows carry a transcription and a measured box, and the
sheet's C2 pass block could be written without certifying a closure that does not
exist. It was written, and it certifies a closure that does exist:

    C2 before FAIL  no annotation pass recorded (no annotator_id, pass number, start/finish timestamps or tool_version); 15 of 15 transcribed values carry no bbox (e.g. rows[0].bbox, rows[1].bbox, rows[2].bbox, ...)
    C2 after PASS  human transcription evidenced: 1 complete annotation pass(es) (pierce pass 1); 15 of 15 transcribed values carry a bbox

    $ python3 -m unittest tests.test_c2_contract
    Ran 10 tests in 0.026s
    OK

    record after: 20,440 B  sha256 a848ac1be2cc83af760c79db40b6affb99fc7d9ffacc2e7d99b6d2eb7405d604

    record before: 17,570 B  sha256 ca51e71db3da964666997d87c0a6d6d53a86579eebedf89d099207f76e7601ce

Row sum 372, agreeing with the sheet's `notes` narrative ("the figures read sum
to 372") and with the `groundTruthVotes` block sum (372). Mismatches left
unedited: none, because there were none.

## 2. The record's blocks, before and after

| Key | Raw bytes before | Raw bytes after | State |
|---|---|---|---|
| annotations | — | 222 | **added** — the pass block |
| filename | 26 | 26 | identical |
| form_read | 137 | 137 | identical |
| groundTruthVotes | 204 | 204 | identical |
| id | 8 | 8 | identical |
| imageUrl | 136 | 136 | identical |
| lga | 17 | 17 | identical |
| notes | 613 | 613 | identical |
| puCode | 24 | 24 | identical |
| puName | 42 | 42 | identical |
| rows | 16,188 | 18,833 | grew by one row |
| ward | 16 | 16 | identical |

`annotations` is the only key added and `rows` the only key whose bytes changed.
The `notes` narrative is byte-identical: the sheet's own claim about 372 was not
edited to fit the annotation that now agrees with it.

## 3. The fifteen positions and their verdicts

Verdict compares the transcribed `votes` with the `groundTruthVotes` entry for the
same party, read **after** the write. "Box" says the row carries a bbox, which is
what `check_c2` counts.

| Pos | Party | Votes read | State | bbox [x, y, w, h] | Box | Read in | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | A | 261 | PRESENT | `[966, 1520, 214, 79]` | yes | T652 | agree |
| 2 | AA | 2 | PRESENT | `[971, 1630, 247, 84]` | yes | T652 | agree |
| 3 | AAC | 2 | PRESENT | `[976, 1743, 243, 79]` | yes | T655 | agree |
| 4 | ADC | 9 | PRESENT | `[988, 1847, 225, 85]` | yes | T655 | agree |
| 5 | ADP | 0 | PRESENT | `[1040, 1963, 74, 85]` | yes | T659 | agree |
| 6 | APC | 92 | PRESENT | `[992, 2056, 231, 103]` | yes | T659 | agree |
| 7 | APGA | 1 | PRESENT | `[1006, 2182, 180, 80]` | yes | T663 | agree |
| 8 | APM | 0 | PRESENT | `[1053, 2295, 77, 76]` | yes | T663 | agree |
| 9 | APP | 1 | PRESENT | `[1007, 2405, 195, 84]` | yes | T666 | agree |
| 10 | BP | 0 | PRESENT | `[1052, 2521, 77, 81]` | yes | T666 | agree |
| 11 | NNPP | 0 | PRESENT | `[1041, 2625, 80, 93]` | yes | T672 | agree |
| 12 | PRP | 0 | PRESENT | `[1046, 2748, 72, 80]` | yes | T672 | agree |
| 13 | SDP | 0 | PRESENT | `[1040, 2857, 76, 89]` | yes | T691 | agree |
| 14 | YPP | 0 | PRESENT | `[1040, 2977, 80, 82]` | yes | T691 | agree |
| 15 | ZLP | 4 | PRESENT | `[978, 3078, 229, 93]` | yes | T695 | agree |

    15 of 15 rows agree
    read sum 372, groundTruthVotes sum 372, notes claim 372
    mismatches left unedited: 0 []

No row on this sheet is `UNREAD`. That matters for the block: the rule that
withheld the pass block on sheet_07 (T593) — a sheet-level pass over a record with
unread party rows would certify a closure that does not exist — binds here too,
and here all fifteen rows are read, so the gate opens on the same reading of the
rule that closed it there.

## 4. How the rows were read, and why one pass is honest

Each row was read from the page rather than from the record, by the same mask
family the T637 method fixes: `(B-R) > 12`, `(B-G) > 8`, luminance `< 185`, a
window per row taken from that row's measured ink band, and box = ink extent.
The per-row procedures and their own evidence are in the pair documents
(`docs/evidence/sent13_rows_1_2.md` … `sent13_rows_13_14.md`, and §2 of
`sent13_row_15.md` for position 15, which records both the figures cell `004` and
the words cell `FOUR`). Rows were written in pairs over three sessions: T652-T672
on 2026-12-09 for positions 1-12, T691 on 2026-12-11 for 13-14, T695 on
2026-12-11 for 15. One annotator, one read per row, no second opinion.

`groundTruthVotes` was not a source for the reads: each pair document records
the pixel read before any comparison, and for row 15 the pre-write transcript
hashes the `groundTruthVotes` span without parsing it (`4839bef4d23a…`), then
compares afterwards (`t695_write_row15.txt`). The sum 372 is therefore a result,
not a restatement — fifteen reads were added first, and the total was compared
with the two other places 372 appears only after that.

## 5. The pass block as written

```json
"annotations": [
 {
  "annotator_id": "pierce",
  "pass": 1,
  "started_at": "2026-12-09T19:35:45Z",
  "finished_at": "2026-12-11T20:04:02Z",
  "minutes": 2908.3,
  "tool_version": "handlabel-sentinel3/0.3.0"
 }
]
```

Six fields, exactly the six the schema requires and the six `check_c2` reads:
`annotator_id` non-empty, `pass` in {1,2}, both timestamps, `minutes` (schema-only,
not one of the six the checker inspects but required by the schema), and
`tool_version`.

**What the timestamps mean.** Read them narrowly or the block lies. `started_at`
is 2026-12-09T19:35:45Z, the mtime of the first row write on disk
(`docs/evidence/t652_write_rows.txt`, position 1); `finished_at` is this ticket's
write. Between them sit three sittings and roughly 24 hours of idle, so
`minutes: 2908.3` is **elapsed wall-clock across the pass, not effort and not a
sitting**. The C2 schema permits one triple per entry, and three entries would be
read as three passes by three annotators — a worse falsehood than one true entry
with an honest note. The honest reading is: one annotator, one pass, fifteen rows,
read over two days.

## 6. Verification

| Claim | Evidence |
|---|---|
| rows 1-14 byte-identical | 14 of 14 raw row-text sha256 unchanged, `t695_write_row15.txt` §"per-row raw text sha256" |
| every existing key byte-identical | 10 of 10 unchanged; only `rows` differs (`t695_write_row15.txt`) |
| `groundTruthVotes` untouched | 204 B, sha256 `4839bef4d23a99a49be94da511015685e9582bde5ecaa57e25222b31955791b3`, before and after |
| the only added key is the pass block | key lists before (11) and after (12), `['annotations'] + before` |
| C2 passes on the record | `check_c2` on the file, `t695_checks.txt` |
| contract intact | `python3 -m unittest tests.test_c2_contract` → Ran 10 tests, OK |
| remainder of the suite | `python3 -m unittest discover -s tests` → Ran 81 tests, OK |
| nothing else in `labels/` moved | `manifest.json` `75ac609a…ebc9d`, `sheet_13.jpg` `d9c44285…489c`, both unchanged |

C3 still fails on this record — `schema-invalid: 10 error(s); 9 of 11 required
blocks absent (label_version, sheet_id, created_at, image, context, quality,
fields, checks, status)`. C2 passing does not make the sheet a label; it makes the
sheet's fifteen readings evidenced and boxed, which is all C2 asserts.

## 7. Limitations

1. **`minutes` is elapsed, not effort** (§5). 2908.3 minutes reads absurdly for one
   sitting; it is the only truthful value the block's shape allows.
2. **`tool_version` is the set's string, not this ticket's scripts.** Eight
   records in the set (01, 02, 03, 04, 05, 07, 08, 13) carry
   `handlabel-sentinel3/0.3.0`; three older ones (06, 12, 18) carry `0.1.0` and
   `0.2.0` entries. The actual readers on row 15 are `docs/evidence/t695_*.py`
   plus the host `tesseract` binary run offline on local crops.
3. **One pass, one annotator, no agreement measure.** C2 asks that a pass be
   recorded; it does not ask that the pass be replicated.
4. **Agreement with `groundTruthVotes` on 15 of 15 rows is not independence.** The
   reads came from pixels and the comparison came after, but both live in this
   repo, and a systematic misread shared by the ground truth would not show up
   here. What would show up is a per-row box that does not match the ink.
5. **Row 15's glyph C is a structural `4`.** Rows 1-14 contain no `4` template on
   this page, so that digit is argued from scan rows (diagonal, bar, stem below the
   bar, zero counters) and corroborated by a local OCR read, not confirmed by IoU.
6. **The sheet is one of the set.** Nothing here says the rest of `sentinel3` is
   read to the same standard; the manifest has to be re-evaluated for that.

## 8. Evidence

| File | Contents |
|---|---|
| `docs/evidence/sent13_row_15.md` | the row-level record for position 15 |
| `docs/evidence/t695_write_row15.py` / `.txt` | guarded write, key diff, row hashes, post-write comparison |
| `docs/evidence/t695_fix_note.py` / `.txt` | the note-text correction and its guards |
| `docs/evidence/t695_checks.py` / `.txt` | C2 and C3 status before and after |
| `docs/evidence/t695_measure_boxes.py` / `.txt` | mask, window, boxes, counters, template IoU, glyph C scan rows |
| `docs/evidence/t695_ocr_printed.py` / `.txt` | local tesseract reads of the printed and written cells |
| `docs/evidence/t695_ascii.txt`, `t695_words.txt`, `t695_words_components.txt` | ASCII renders and component boxes |
| `docs/evidence/t695_c2_contract_tests.txt`, `t695_full_suite.txt` | the two test transcripts |
| `docs/evidence/sent13_rows_1_2.md` … `sent13_rows_13_14.md` | the per-pair notes for rows 1-14 |