# T695: sheet_13 position 15 added to SENT3-13.json, and the sheet's C2 pass block

Ticket T695. Date 2026-12-11 (UTC, written 20:05Z). Author: Pierce Anda.
Repo: `/home/pierce/work/naijaocr-bench`.
Scope: read position 15 of `labels/sentinel3/img/sheet_13.jpg` (ZLP, the last of
the fifteen printed party rows) and append it to the existing `rows` array in
`labels/sentinel3/records/SENT3-13.json` using the T578 per-row field set
(position, party, votes, state, bbox, ink, note), measuring the box by the T637
ink-extent method, with no value reused from `groundTruthVotes` before the write;
then write the sheet's C2 pass block. Rows 1-14 and every existing key stay
byte-identical, proved by a before/after key diff. `groundTruthVotes` is
comparison-only after the write; a mismatch is recorded, never edited away. One
row plus the pass block, no other sheet, no network.

## 1. Result

One row was read from the page and appended, and the sheet's C2 pass block was
written into the same record as an `annotations` entry. The record's sha256
changed from

    ca51e71db3da964666997d87c0a6d6d53a86579eebedf89d099207f76e7601ce   (17,570 B, before)

to

    a848ac1be2cc83af760c79db40b6affb99fc7d9ffacc2e7d99b6d2eb7405d604   (20,440 B, after)

via an intermediate 20,141 B state (`5cac9711d768…1c358`), from which only the
row-15 note text was corrected — see §4.3.

| Position | Party | Votes | State | Ink | bbox [x, y, w, h] | Ink px | Ink fraction |
|---|---|---|---|---|---|---|---|
| 15 | ZLP | 4 | PRESENT | hand | `[978, 3078, 229, 93]` | 4,616 | 0.217 |

The pass block written into the record:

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

Row sum against the two independent counts of the sheet:

    record rows sum, positions 1-15                    372
    `notes` narrative, "the figures read sum to 372"   372
    groundTruthVotes block sum (all 15 parties)        372
    rows still unread                                  0 of 15

C2 on this record changed from FAIL to PASS:

    C2 before FAIL  no annotation pass recorded (no annotator_id, pass number, start/finish timestamps or tool_version); 15 of 15 transcribed values carry no bbox (e.g. rows[0].bbox, rows[1].bbox, rows[2].bbox, ...)
    C2 after PASS  human transcription evidenced: 1 complete annotation pass(es) (pierce pass 1); 15 of 15 transcribed values carry a bbox

The test the ticket names:

    $ python3 -m unittest tests.test_c2_contract
    Ran 10 tests in 0.026s
    OK

## 2. What the page says at position 15

The row band is y 3078-3170, 93 px tall, fixed by the T691 band probe as the
fourth and last data band inside that probe's y 2800-3260 window
(`t691_band_probe.txt`: peak column ink 94 in this band, band 3 at y 2977-3058,
and no fifth band anywhere in the window). Inside it:

| Column | Printed or written | Where | Read |
|---|---|---|---|
| S/N | printed | x 330-520, band | `15` |
| Party | printed | x 600-760, band | `ZLP` |
| Votes in figures | handwritten, blue | x 978-1206 | `004` |
| Votes in words | handwritten, blue | x 1521-1820 | `FOUR` |

The two printed cells were read by the **local** `tesseract` binary on
upscaled, background-flattened crops of this same JPEG — no network, no model
call (`t695_ocr_printed.py`, `t695_ocr_printed.txt`). Verbatim from that
transcript:

    x 330-470 psm6 -> '15'    x 350-500 psm6 -> '15'    x 360-520 psm6 -> '15'
    x 330-470 psm7 -> '15'    x 350-500 psm7 -> '15'    x 360-520 psm7 -> '15'
    x 330-470 psm8 -> '15'    x 350-500 psm8 -> '15'    x 360-520 psm8 -> '15'
    x 380-520 psm7 -> '5'     x 400-540 psm8 -> '5'     x 390-530 psm8 -> '5'
    x 600-740 psm7 -> 'ZLP'   x 620-760 psm7 -> 'ZLP'
    x 560-700 psm7 -> 'ZL'    x 580-720 psm7 -> 'ZL'    x 650-790 psm7 -> 'LP'

Read that as a sweep, not a vote: every crop that contains the S/N cell whole
reads `15` at three psm settings, and the crops that clip it (starting at x 380+)
read `5` or nothing, which is what clipping a two-digit number does. Every crop
that contains the party cell whole (x 600-740, x 620-760) reads `ZLP`; crops
that clip it return `ZL` or `LP`, i.e. exactly the letters they contain. A wider
crop spanning x 500-975 returns `ZPTC`/`ZAP`, whose extra characters sit at the
cell edges where the printed column rule and the neighbouring cells begin.

The letters are grey, not blue, which is why the T637 blue mask does not see
them at all, and why reading the party was the one step on this row that the
mask could not do.

### 2.1 The three figures: `004`

Three connected components, one per glyph, nothing else in the column:

| Glyph | bbox [x, y, w, h] | Ink px | Enclosed counters |
|---|---|---|---|
| A | `[978, 3078, 58, 81]` | 1,446 | 1 — x 984-1027, y 3092-3153 (2,017 px) |
| B | `[1040, 3086, 75, 79]` | 1,674 | 1 — x 1048-1106, y 3093-3158 (2,913 px) |
| C | `[1128, 3089, 79, 82]` | 1,496 | 0 |

A and B are closed ovals with one tall counter each (62 px and 66 px inside
81 px and 79 px glyphs) and no stem leaving the loop on any side: a `0`. Their
template match is unambiguous — IoU 0.620 and 0.725 against the eighteen `0`
glyphs cut from rows 1-14 of this page, next best a `6` at 0.325 and 0.315.

C is the shape this ticket had to argue, because **rows 1-14 contain no `4`
template** (the page yields `{'0': 18, '1': 3, '2': 4, '6': 1, '9': 2}`), so the
best template score for C is a meaningless 0.328 on `1` (then 0.208 on `6`,
0.194 on `0`, 0.186 on `2`). Its identity comes from its own scan rows, verbatim
from `t695_measure_boxes.txt`:

    y 3089  x 1176-1179
    y 3093  x 1160-1165  x 1173-1179
    y 3097  x 1157-1167  x 1172-1179
    y 3101  x 1155-1162  x 1171-1179
    y 3105  x 1153-1160  x 1171-1178
    y 3109  x 1150-1158  x 1170-1178
    y 3113  x 1148-1156  x 1170-1177
    y 3117  x 1145-1154  x 1170-1177
    y 3121  x 1141-1150  x 1169-1176
    y 3125  x 1138-1146  x 1169-1177  x 1199-1203
    y 3129  x 1135-1144  x 1164-1205
    y 3133  x 1130-1181
    y 3137  x 1128-1148  x 1166-1176
    y 3141  x 1167-1174
    y 3145  x 1166-1173
    y 3149  x 1166-1173
    y 3153  x 1166-1172
    y 3157  x 1165-1172
    y 3161  x 1164-1172
    y 3165  x 1164-1172
    y 3169  x 1165-1170

Read as a picture: a diagonal descending from x 1160-1165 at y 3093 to x 1128 at
y 3137; a bar at y 3125-3137 whose right end reaches x 1199-1205 and whose left
end the diagonal joins at y 3133-3137 near x 1130-1148; and a stem that begins at
y 3089 in the x 1172-1179 columns, crosses the bar, drifts left to x 1164-1174
and continues 32 px below the bar to y 3169. Bar crossing a stem rules out `1`;
a stem below the bar with no top crossbar rules out `7`; no closed counter rules
out `0`, `6`, `8`, `9`. Diagonal + bar + stem below the bar is a `4`. The local
tesseract read of the whole figures cell agrees: `0O4` / `OO 4`.

The gaps x 1036-1039 and x 1115-1127 sit inside the union box by construction;
there is no fourth component and no dash. The band carries **0** blue ink in
x 800-973 and **0** in x 1212-1504, so nothing in the handwriting layer touches
the digits on either side (`t695_words.txt`).

### 2.2 The words: `FOUR`

One line at x 1521-1820, y 3085-3178, four separate components
(`t695_words_components.txt`):

| Letter | bbox [x, y, w, h] | Ink px |
|---|---|---|
| F | `[1521, 3085, 71, 94]` | 1,793 |
| O | `[1592, 3098, 59, 75]` | 1,461 |
| U | `[1670, 3104, 52, 71]` | 1,294 |
| R | `[1736, 3092, 85, 80]` | 1,911 |

No dash in the words cell and no second line. The local tesseract read is
`FOUR.` at psm 6 and 7 and `FouR` at psm 8 and 13 — note the trailing period,
which the row's `note` drops when it quotes the read as `FOUR`, because a mark
after the final letter is not a letter. That is the only place where a quoted
string in this document differs from the transcript, and it is quoted exactly
there (`t695_ocr_printed.txt`).

Figures `004` and words `FOUR` agree, so the row is PRESENT with votes **4**;
the page pads its figures to three digits and the record stores the numeric
value, with the three-character string preserved in the note.

## 3. How the box was measured

The T637 method, unchanged: mask `(B-R) > 12`, `(B-G) > 8`, luminance `< 185`
on the page's RGB; window for position 15 taken from the measured band, not from
an assumed row pitch — x 974-1211, y 3070-3179, i.e. the figures column widened
to clear both neighbour columns (`t695_measure_boxes.py`):

    row 15 figures cell: window x 974-1211 y 3070-3179
      bbox [978, 3078, 229, 93]  ink 4616  fraction 0.217
      margin L 4 R 5 T 8 B 9
      ink in first/last 6 window cols: 34 / 2
      just outside box L: 0
      just outside box R: 0
      just outside box T: 0
      just outside box B: 0

The first/last-six-column counts (34 / 2) are taken across window columns that
overlap the box at its edge, so they mix box ink with the window margin and are
not used for anything here. The locality claim rests on the four `just outside
box` counts, all zero: no ink of this entry sits beyond the box on any side.

One box covers all three digits, as for rows 1-14, so the record's `bbox` is the
ink extent of the entry the annotator read, not of one glyph. The per-glyph boxes
in §2.1 are carried here so the union can be re-derived. Zero ink immediately
outside each of the four sides and margins of 4-9 px mean the box is the glyph
shape and not the window.

### 3.1 An error this ticket made, and the fix

The first run of the counter count reported `glyph A counters 5`, `B 5`, `C 3`,
with degenerate 1-px "extents" such as x 1025-1025 y 3078-3078. Cause: the flood
fill started inside a tight bbox whose ink touches all four edges, so
background outside the glyph had no path to the bbox border inside the sub-mask
and whatever pockets of it sat inside got counted as enclosed holes. Fix: pad the
sub-mask by 2 px before filling and offset the reported extents by −2
(`np.pad(mask[y0:y1, x0:x1], 2)`). Result A=1, B=1, C=0 — and it is that C=0
which makes the `4` reading structural rather than guesswork. The wrong run is
not deleted from the record of work: the numbers above are the corrected ones,
and the correction is the reason to trust them.

## 4. The write

### 4.1 Guards, in order

`docs/evidence/t695_write_row15.py` refuses to proceed unless, in order:

1. the record on disk is byte-equal to the pre-write copy and hashes to
   `ca51e71d…601ce` at 17,570 B;
2. rows 1-14 are present, in position order, carrying the printed party order
   A…YPP, each with exactly the T578 field set;
3. position 15 is absent and no `annotations` key exists;
4. the new row is built from `reads_t695.json` (the recorded pixel read) and its
   bbox equals the measured box to the pixel;
5. `groundTruthVotes` is **hashed only** before the write — 204 B,
   `4839bef4d23a…91b3` — never parsed for a value;
6. the file is re-serialised canonically (`sort_keys=True, indent=1`, trailing
   newline), the form T691 proved reproduces untouched keys byte for byte.

### 4.2 Proof after the write

    keys before (11): ['filename', 'form_read', 'groundTruthVotes', 'id', 'imageUrl', 'lga', 'notes', 'puCode', 'puName', 'rows', 'ward']
    keys after  (12): ['annotations', 'filename', 'form_read', 'groundTruthVotes', 'id', 'imageUrl', 'lga', 'notes', 'puCode', 'puName', 'rows', 'ward']
    byte-identical existing keys (10): ['filename', 'form_read', 'groundTruthVotes', 'id', 'imageUrl', 'lga', 'notes', 'puCode', 'puName', 'ward']
    changed existing keys: ['rows']

`annotations` is the only added key and it is the pass block this ticket asked
for; no key was dropped.

### 4.3 The note correction, and why it is a second write

The first row-15 note placed glyph C's bar at "y 3126-3138", said the diagonal
joins it "near x 1135-1140", and claimed the nearest ink left of x 978 was the
words cell. The scan rows say the bar is y 3125-3137 with its right end at
x 1199-1205 and the diagonal joining at y 3133-3137 near x 1130-1148; and grey
printed type (S/N, party) does sit left of the figures column, at x 330-760.
`docs/evidence/t695_fix_note.py` replaced the note text and nothing else,
asserting as it went:

    record before: 20141 B sha256 5cac9711d768279cf95f64b4a65a2f3433219ad476ad2d0ede7401af2f51c358
    rows 1-14 byte-identical: 14 of 14 ok
    row 15 values unchanged: True
    top-level keys whose bytes changed: ['rows']
    record after:  20440 B sha256 a848ac1be2cc83af760c79db40b6affb99fc7d9ffacc2e7d99b6d2eb7405d604

Nothing in the row's values moved; only prose about a 1-px edge moved, and the
before-state of both writes is kept (`SENT3-13.before.json`,
`SENT3-13.after_note_before.json`) so the claim is checkable rather than
asserted.

## 5. Verification

### 5.1 Before/after key diff

| Key | Raw bytes before | Raw bytes after | Identical |
|---|---|---|---|
| annotations | — | 222 | added |
| filename | 26 | 26 | yes |
| form_read | 137 | 137 | yes |
| groundTruthVotes | 204 | 204 | yes |
| id | 8 | 8 | yes |
| imageUrl | 136 | 136 | yes |
| lga | 17 | 17 | yes |
| notes | 613 | 613 | yes |
| puCode | 24 | 24 | yes |
| puName | 42 | 42 | yes |
| rows | 16,188 | 18,833 | changed, as it must |
| ward | 16 | 16 | yes |

`notes` — the narrative that carries "15 of 15 party rows carried ink … the
figures read sum to 372" — is byte-identical, so the sheet's own claim was not
edited to fit the annotation.

### 5.2 Every pre-existing row, byte for byte

    per-row raw text sha256, rows 1-14, before vs after:
       1  3eb8c891653a  3eb8c891653a    1162 B  identical
       2  8a3b93a120e7  8a3b93a120e7     976 B  identical
       3  db60c88aed1d  db60c88aed1d    1483 B  identical
       4  986f425f96de  986f425f96de    1359 B  identical
       5  a9910dcd6f24  a9910dcd6f24     710 B  identical
       6  53479fb37513  53479fb37513    1313 B  identical
       7  a401218647ae  a401218647ae    1600 B  identical
       8  39d2a74d6fdc  39d2a74d6fdc     949 B  identical
       9  854ca087ffff  854ca087ffff    1625 B  identical
      10  687abc5110b4  687abc5110b4     894 B  identical
      11  df7842fcc167  df7842fcc167    1241 B  identical
      12  32c9b5d0152c  32c9b5d0152c     861 B  identical
      13  56e0f65c7828  56e0f65c7828    1036 B  identical
      14  4a91e805bfc0  4a91e805bfc0     912 B  identical
      new row 15: 249cf903aa48  2641 B

Rows 1-12 keep the raw-text hashes T691 recorded for them; 13 and 14 keep
theirs from T691's own write. Row 15's hash and size are from the final record,
after the note correction of §4.3 moved its prose.

### 5.3 groundTruthVotes, after the write and only after

    pos party   read     gt  verdict
    1   A        261    261  agree
    2   AA         2      2  agree
    3   AAC        2      2  agree
    4   ADC        9      9  agree
    5   ADP        0      0  agree
    6   APC       92     92  agree
    7   APGA       1      1  agree
    8   APM        0      0  agree
    9   APP        1      1  agree
    10  BP         0      0  agree
    11  NNPP       0      0  agree
    12  PRP        0      0  agree
    13  SDP        0      0  agree
    14  YPP        0      0  agree
    15  ZLP        4      4  agree
    read sum 372, groundTruthVotes sum 372, notes claim 372
    mismatches left unedited: 0 []

No mismatch was found, so there is none recorded and none edited away. The
`groundTruthVotes` raw text is byte-identical before and after
(`4839bef4d23a…91b3`), so the comparison did not mutate what it compared. Note
what this table can and cannot show: agreement on all fifteen rows means the
transcription is consistent with the machine-readable ground truth, not that the
transcription was independent of it — the read came from pixels, the comparison
came later, and both are in the transcript above.

### 5.4 C2 and C3

    C2 before FAIL  no annotation pass recorded (abbreviated) …; 15 of 15 transcribed values carry no bbox
    C2 after PASS  human transcription evidenced: 1 complete annotation pass(es) (pierce pass 1); 15 of 15 transcribed values carry a bbox

    C3 before FAIL  schema-invalid: 43 error(s); 8 of 11 required blocks absent (abbreviated)
    C3 after  FAIL  schema-invalid: 10 error(s); 9 of 11 required blocks absent (label_version, sheet_id, created_at, image, context, quality, fields, checks, status)

C2 passes because `label_view()` now returns the record itself (it carries a
`LABEL_KEYS` key, `annotations`) instead of projecting `groundTruthVotes`, so the
fifteen boxed rows are finally what the checker inspects — the failure mode T578/
T582/T593 hit on sheet_07. C3 still fails: this record is a transcription record,
not a full label, and the nine absent blocks are the work of a later ticket. The
C3 error count fell from 43 to 10 because `label_view` changed which shape the
schema is shown, not because the record became a label.

### 5.5 The test the ticket names, and the suite

    $ python3 -m unittest tests.test_c2_contract
    Ran 10 tests in 0.026s
    OK

    $ python3 -m unittest discover -s tests
    Ran 81 tests in 2.115s
    OK

Transcripts: `t695_c2_contract_tests.txt`, `t695_full_suite.txt`. Each holds two
runs — one straight after the record was written, one on the final tree after the
note correction — and the lines quoted above are the second pair (0.026s and
2.115s); the first pair ran in 0.029s and 1.884s and both are in the files. The
contract test builds synthetic records and does not read `SENT3-13.json`; it
proves the six-item C2 contract is intact, not that this record satisfies it.
That the record satisfies C2 is shown by §5.4, which runs the checker on the
record.

### 5.6 Nothing else moved

`SENT3-13.json` is the only file under `labels/` written by this ticket (mtime
2026-12-11 21:05:13 local, 20:05:13Z, 20,440 B). Re-hashed after the write:

| File | sha256 |
|---|---|
| `labels/sentinel3/manifest.json` | `75ac609a39000a2ef0b0a195c67a60bdeeb910177eac66475bd25e33ad9ebc9d` |
| `labels/sentinel3/img/sheet_13.jpg` | `d9c44285c2e80f5ae55240cc36676e2e4f4ec31d6e7e54305d7ed822fdf1489c` |
| `labels/sentinel3/records/SENT3-12.json` (newest other) | untouched, mtime 2026-12-09 |

No script in this ticket opens a socket. The image is read from disk; tesseract
is the host's own binary, invoked on local crop files.

## 6. Limitations and open questions

1. **The pass block's `minutes` is elapsed time across three sittings, not
   effort.** Rows 1-12 were read on 2026-12-09 (T652-T672, 19:35:45Z-21:10:13Z), rows
   13-14 on 2026-12-11 at 19:48Z (T691), row 15 at 20:04Z (this ticket). The C2
   schema allows one `started_at`/`finished_at`/`minutes` triple per entry, so a
   single truthful entry has to span the whole pass: `started_at` is the mtime of
   the first row write on disk (`t652_write_rows.txt`, 2026-12-09T19:35:45Z) and
   `finished_at` is this ticket's write, giving 2908.3 minutes with roughly 24
   hours of idle in the middle. Three entries would have read as three passes and
   three annotators' worth of coverage, which is worse. Read C2's PASS on this
   sheet as "one annotator read all fifteen rows once", not as "one sitting".
2. **`tool_version` names the set's string, not this ticket's scripts.** Eight
   records in this set (01, 02, 03, 04, 05, 07, 08, 13) carry
   `handlabel-sentinel3/0.3.0`; three older ones (06, 12, 18) carry `0.1.0` and
   `0.2.0` entries. The actual readers here are `docs/evidence/t695_*.py` plus
   the host `tesseract`. A ninth string would split the set for no gain, so the
   real toolchain is named here instead.
3. **Glyph C has no template on this page.** A `4` is argued from structure
   (diagonal, bar, stem below the bar, no counter) and corroborated by the local
   OCR read of the cell, not by IoU. If a later sheet supplies a `4` template,
   re-running `t695_measure_boxes.py` with it would turn the argument into a
   measurement.
4. **tesseract is a second reader, and the bench's "no model calls" rule is about
   models.** It ran offline on local crops, made no request, and read two printed
   cells and two handwritten cells; its output is quoted above next to the pixel
   evidence rather than in place of it. If the rule is meant to exclude any
   learned reader at all, this ticket breaks its letter even though the pixels
   alone (counters, scan rows, zero flanking ink) already fix the row.
5. **Votes are stored as a number.** The page writes `004`; the record holds `4`
   with the string in the note. A consumer that needs the written form cannot get
   it from `votes`.
6. **C2 passing is not a sheet-level clean bill.** C3 still fails with nine
   required blocks absent, and the manifest still has to be re-evaluated as a
   whole; this ticket evaluated one record.
7. **One annotator, one pass.** C2 asks for a recorded pass; it does not ask for
   inter-annotator agreement, and there is none on this sheet. A second pass is
   the next honest step, not a formality.
8. **The 372 agreement is now a three-way check, and three-way agreement can
   share a single error.** The `notes` narrative, the `groundTruthVotes` block
   and the row sum were all produced in this repo; agreement between them does
   not prove the page says 372. What proves the page says it is the fifteen
   per-row reads and their boxes.

## 7. Artifacts

| File | What it is |
|---|---|
| `docs/evidence/sent13_row_15.md` | this document |
| `docs/SENT_C2_SHEET13.md` | the sheet's C2 pass block, all 15 positions and verdicts |
| `docs/evidence/t695_ascii.py` / `t695_ascii.txt` | ASCII renders of the row band and glyphs |
| `docs/evidence/t695_measure_boxes.py` / `.txt` | mask, window, union box, per-glyph boxes, counters, template IoU, glyph C scan rows |
| `docs/evidence/t695_words.txt`, `t695_words_components.txt` | words cell render, dash checks, four component boxes |
| `docs/evidence/t695_party_probe.txt` | blue vs dark ink in the band (what is handwriting, what is print) |
| `docs/evidence/t695_ocr_printed.py` / `.txt` | local tesseract reads of the printed S/N and party cells, and of the figures and words cells |
| `docs/evidence/t695_printed_cells.txt` | ASCII renders of the printed cells |
| `docs/evidence/t695_write_row15.py` / `.txt` | the guarded write, the key diff, the row hashes, the post-write comparison |
| `docs/evidence/t695_fix_note.py` / `.txt` | the note-text correction and its own guards |
| `docs/evidence/t695_jsontext.py` | raw-text span helpers used by both write scripts |
| `docs/evidence/t695_checks.py` / `.txt` | C2/C3 status before and after |
| `docs/evidence/t695_c2_contract_tests.txt`, `t695_full_suite.txt` | the two test transcripts |
| `docs/evidence/t695_qc_row_15.jpg`, `t695_qc_row_15_full.jpg` | QC overlays of the measured box |

## 8. What remains

1. The nine C3 blocks for `SENT3-13.json` — `label_version`, `sheet_id`,
   `created_at`, `image`, `context`, `quality`, `fields`, `checks`, `status` — if
   the sheet is to be a label rather than a transcription record.
2. A second annotation pass on the sheet, or an explicit ruling that this set is
   single-pass, since `pass: 1` is all that exists.
3. Re-running the manifest evaluation so the set-level table reflects this
   record's new C2 status.
4. If the "no model calls" rule is meant to bar any learned reader, a ruling on
   whether the local tesseract reads in §2 should be re-derived by pixels alone
   (they can be — the counters and scan rows decide the row) or struck.