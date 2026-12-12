# sheet_16: the C2 record fold (T733)

Ticket T733. Date 2026-12-12 (UTC, written 01:50Z / 02:50 WAT). Author: Pierce Anda.
Repo: `/home/pierce/work/naijaocr-bench` (source of truth), published copy in
`/home/pierce/work/ec8abench`.
Subject: `labels/sentinel3/records/SENT3-16.json` (SENT3-16, IFE SOUTH / AYESAN /
AYESAN COMPOUND, PU 29/16/01/001, Osun governorship 2026, EC8A form era
E1_2022_governorship). Image: `labels/sentinel3/img/sheet_16.jpg`, 3072 x 4096,
sha256 `9ed7fff7553eae2a2f988c1c48dd285e2617b887aa58a3ec65b81afe9ce56339`.
Scope: one sheet, one record. The fifteen row readings already existed in eight
files under `/home/liskov/work/ec8abench-contrib/` (tickets T675 to T727, closed by
`SENT3-16_C2_CLOSE.md`). This ticket folds them into the canonical record and adds
the annotation pass block. No row was re-read.

## 1. Result

The record now carries fifteen rows, each with party, votes, state, bbox, ink and
note, plus one annotation pass block. The shipped C2 checker passes on the record
and fails on the same record as it stood before the fold:

    C2 before FAIL  no annotation pass recorded (no annotator_id, pass number, start/finish timestamps or tool_version); 15 of 15 transcribed values carry no bbox (e.g. rows[0].bbox, rows[1].bbox, rows[2].bbox, ...)
    C2 after  PASS  human transcription evidenced: 1 complete annotation pass(es) (liskov pass 1); 15 of 15 transcribed values carry a bbox

    record before:  1,322 B  sha256 8152a04349cd5fdd20600949ffba315781448ce039eeafd4a3c01a491f0fa389  0 rows, 0 annotations
    record after:  34,504 B  sha256 f63469fa2031143bdf4bac7a23ae4bb3d6481386772f7b74e647319ad91abd87  15 rows, 1 annotation

Nothing in `naijaocr_bench/admissibility.py` was edited. The file is 30,403 B,
sha256 `8066c3eb396c9f1e5b82ce4fb72f89fd4c5ece514ae6eb0f5d09c9db846c2ff6`, mtime
2026-12-08T23:49:52Z, unchanged by this ticket. The FAIL was cleared by fixing the
record.

## 2. What was folded, and from where

Each row was copied verbatim from its source file. "Verbatim" is checked by
comparing `json.dumps(row, sort_keys=True)` between source and record, not by eye:
15 of 15 identical, and no source row outside positions 1 to 15 exists
(`t733_verify.txt`).

| pos | party | votes | state | bbox [x, y, w, h] | ink | source file | sha256 of source |
|---:|---|---:|---|---|---|---|---|
| 1 | A | 114 | PRESENT | [1106, 1430, 143, 67] | hand | SENT3-16_rows_1_2.json | `80a0081d9189f16f5f04a6ad152508a68258ff8be67fdf3ef3a0919c2dac059a` |
| 2 | AA | 0 | PRESENT | [1105, 1530, 73, 74] | hand | SENT3-16_rows_1_2.json | `80a0081d...c059a` |
| 3 | AAC | 0 | PRESENT | [1088, 1633, 68, 79] | hand | SENT3-16_rows_3_4.json | `84aa4100213713393d429d88315a2756a538fe7193ee0f607295e3160537c70a` |
| 4 | ADC | 2 | PRESENT | [1148, 1733, 78, 75] | hand | SENT3-16_rows_3_4.json | `84aa4100...7c70a` |
| 5 | ADP | 0 | PRESENT | [1125, 1846, 67, 77] | hand | SENT3-16_rows_5_6.json | `cedc15ac0de76e987759d8d5110505c251aff642fa79cae7305e62c169b3535f` |
| 6 | APC | 156 | PRESENT | [1098, 1952, 168, 74] | hand | SENT3-16_rows_5_6.json | `cedc15ac...535f` |
| 7 | APGA | 1 | PRESENT | [1152, 2065, 13, 69] | hand | SENT3-16_rows_7_8.json | `5eb31b3e59da2d2b08f94b4ea9200542e16bfeba19600e59631048b8ab638e36` |
| 8 | APM | 0 | PRESENT | [1152, 2169, 76, 75] | hand | SENT3-16_rows_7_8.json | `5eb31b3e...638e36` |
| 9 | APP | 0 | PRESENT | [1139, 2272, 85, 84] | hand | SENT3-16_rows_9_10.json | `fa74a12473be9cfed96d307816d76a82c2378ca45443b7116f73f42c117d1450` |
| 10 | BP | 0 | PRESENT | [1144, 2392, 74, 73] | hand | SENT3-16_rows_9_10.json | `fa74a124...d1450` |
| 11 | NNPP | 0 | PRESENT | [1154, 2501, 66, 75] | hand | SENT3-16_rows_11_12.json | `32a58b0bc3ffa4bb48eabdf58522b4c2dd3b1f7db1efea58ad7e74970fb7ce03` |
| 12 | PRP | 0 | PRESENT | [1126, 2611, 75, 70] | hand | SENT3-16_rows_11_12.json | `32a58b0b...ce03` |
| 13 | SDP | 0 | PRESENT | [1099, 2724, 80, 90] | hand | SENT3-16_rows_13_14.json | `50481fa140cc784862cee6f9e1a64a5847be64f8213f86f16d36f7ce233a7576` |
| 14 | YPP | 0 | PRESENT | [1122, 2843, 92, 85] | hand | SENT3-16_rows_13_14.json | `50481fa1...a7576` |
| 15 | ZLP | 0 | PRESENT | [1145, 2953, 70, 91] | hand | SENT3-16_rows_15.json | `23026b9e36cf228421de2ecd2b4a76a6e8e72ce72e1e495e533e9b59ab434404` |

Every row carries exactly the seven keys `bbox, ink, note, party, position,
state, votes`, which is exactly what the schema allows for a row
(`additionalProperties: false`). Each note quotes both cells of the row, the
window and mask used, and the rulings that decided the digits. The notes are long
(618 to 3,029 characters) and were not shortened in the fold.

## 3. The pass block

```json
"annotations": [
 {
  "annotator_id": "liskov",
  "pass": 1,
  "started_at": "2026-12-11T21:37:56Z",
  "finished_at": "2026-12-12T00:46:43Z",
  "minutes": 188.8,
  "tool_version": "t637-measure-boxes/blue-minus-red-ink-extent"
 }
]
```

What each field means, narrowly.

`annotator_id` is `liskov` because Liskov Anda read all fifteen rows. Naming
`pierce` here, as the other records in the set do, would be false: no row on
sheet_16 was read by Pierce, and this ticket only folded and checked them.

`started_at` is the mtime of the first row file written in the pass,
`SENT3-16_rows_1_2.json` at 2026-12-11T21:37:56Z. `finished_at` is the write of
this fold, 2026-12-12T00:46:43Z. The last row file, `SENT3-16_rows_15.json`, was
written at 2026-12-11T23:54:23Z. The interval between the first row write and the
last row write is 136.4 minutes of reading; the block's `minutes: 188.8` is the
elapsed wall clock from the first row write to the fold write, which includes the
gap before the fold. It is elapsed time, not effort, and it is one entry because
the schema allows one triple per pass and a second entry would read as a second
pass or a second annotator.

`tool_version` is descriptive, not a release string. The rows were measured with
the blue-minus-red ink-extent method fixed in
`docs/evidence/t637_measure_boxes.py`: `(B-R) > 12`, `(B-G) > 8`, luminance
`< 185`, 8-connected components of at least 25 px, box = ink extent inside a
per-row window. Each sheet_16 ticket carried its own copy of that script
(`t710_measure_boxes.py` and successors in the contrib directory). There is no
versioned label tool behind these readings, and the string says which method
produced them rather than claiming one.

## 4. groundTruthVotes is untouched, and the comparison after the write

`groundTruthVotes` serialises to 152 B, sha256
`535f4cf61f0602ff4019b6754fe9dad9ac9a0092c8b1e8c2b6c60d48756de88b`, identical
before and after the write, and the fold script asserts equality of the parsed
object before writing. No vote value in the record was adjusted to match it.

Comparison, run after the fold was written and hashed:

| pos | party | read | groundTruthVotes | verdict |
|---:|---|---:|---:|---|
| 1 | A | 114 | 114 | agree |
| 2 | AA | 0 | 0 | agree |
| 3 | AAC | 0 | 0 | agree |
| 4 | ADC | 2 | 2 | agree |
| 5 | ADP | 0 | 0 | agree |
| 6 | APC | 156 | 156 | agree |
| 7 | APGA | 1 | 1 | agree |
| 8 | APM | 0 | 0 | agree |
| 9 | APP | 0 | 0 | agree |
| 10 | BP | 0 | 0 | agree |
| 11 | NNPP | 0 | 0 | agree |
| 12 | PRP | 0 | 0 | agree |
| 13 | SDP | 0 | 0 | agree |
| 14 | YPP | 0 | 0 | agree |
| 15 | ZLP | 0 | 0 | agree |

    15 of 15 rows agree
    read sum 273, groundTruthVotes sum 273
    disagreements: 0 []

There is no disagreement to record. Had one appeared, the row would still carry
the read value and the disagreement would be listed here; no row was edited, and
the script that writes the record refuses to write if any pre-existing key
changed.

## 5. How the checker was run

Two entry points, both shipped code in this repo, both read-only against the
record:

1. `naijaocr_bench.admissibility.check_c2` called directly on the record file and
   on a byte copy of the pre-fold record. Verdicts and reasons in
   `t733_checks.txt`.
2. `python3 -m naijaocr_bench.admissibility` over a one-record manifest, which
   runs C1p, C1f, C2 and C3 through the same table the set uses:

```
SHEET         C1p   C1f   C2    C3    VERDICT   FIRST  REASON
sheet_16.jpg  PASS  PASS  PASS  FAIL  Rejected  C3     schema-invalid: 10 error(s); 9 of 11 required blocks absent (label_version, sheet_id, created_at, image, context, quality, fields, checks, status)
SUMMARY sheets=1 admissible=0 rejected=1 first_fail:C1p=0 first_fail:C1f=0 first_fail:C2=0 first_fail:C3=1 fail:C1p=0 fail:C1f=0 fail:C2=0 fail:C3=1
```

C2 is what this ticket clears. C3 still fails: the record is not a full label and
lacks nine of the eleven blocks the schema requires (`label_version`, `sheet_id`,
`created_at`, `image`, `context`, `quality`, `fields`, `checks`, `status`). The
error count fell from 43 to 10 because the record now resolves as itself rather
than as the synthesis `label_view` builds from `groundTruthVotes`, and the count
of absent blocks rose from 8 to 9 for the same reason: the synthesised view
invented `sheet_id` and `context`, and the real record does not have them. A
passing C2 does not make this sheet admissible. It makes its fifteen readings
evidenced and located.

## 6. Limitations

1. One annotator, one pass, no second read. C2 asks that a pass be recorded; it
   does not ask that it be replicated. The fifteen votes are single blind
   transcriptions from pixels, and the agreement with `groundTruthVotes` is
   therefore not an independence measure.
2. The boxes are colour-mask ink extents with an expected error near 10 px, and
   two boxes are narrow: position 7 is 13 px wide, one bare vertical stroke, and
   position 1 is 143 px wide because three glyphs share one cell. Both are the
   ink extent, not a redrawn rectangle.
3. The C2 contract itself records the limit that applies here: it checks the
   shape of a human claim, not its truth. A non-empty `annotator_id` with
   plausible timestamps satisfies it. What this record adds is that the fifteen
   rows, their boxes and their notes exist and were compared to the ground truth
   without being edited.
4. Row identity for positions 13 to 15 was partly known before those rows were
   read: the T725 note named positions 13 SDP, 14 YPP and 15 ZLP as party names
   only. The row files disclose this. No vote value was opened before its row was
   written.
5. The fold is a copy. It does not re-verify that the pixels still support each
   reading, and the ticket forbade a re-read. The per-row notes are the evidence
   for the readings; this document is the evidence for the fold.

## 7. Files

| File | Contents |
|---|---|
| `labels/sentinel3/records/SENT3-16.json` | the canonical record, 15 rows and one pass block |
| `docs/evidence/records/SENT3-16.json` | published copy, byte-identical to the canonical record |
| `docs/evidence/sentinel3/SENT_C2_SHEET16.md` | this document |
| `/home/pierce/work/evidence_t733/t733_fold.py` / `.txt` | the fold, with source hashes, structural checks, key diff, ground-truth comparison |
| `/home/pierce/work/evidence_t733/t733_checks.py` / `.txt` | C2 before and after, both entry points |
| `/home/pierce/work/evidence_t733/t733_verify.py` / `.txt` | verbatim-row check, checker hash and mtime, C3 status, CLI run |
| `/home/pierce/work/evidence_t733/SENT3-16.before.json` | the pre-fold record, 1,322 B |
| `/home/liskov/work/ec8abench-contrib/SENT3-16_C2_CLOSE.md` | the row-level close for positions 1 to 15 |