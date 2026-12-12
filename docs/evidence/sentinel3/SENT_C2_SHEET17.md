# sheet_17 position 15 and the C2 pass block (T728)

Ticket T728. Date 2026-12-12 (UTC, written 00:35Z / 01:35WAT). Author: Pierce Anda.
Repo: `/home/pierce/work/ec8abench`.
Subject: `docs/evidence/records/SENT3-17.json` (SENT3-17, ILA / EJIGBO I,
PU 29/17/01/001, Osun governorship 2026, EC8A form era E1_2022_governorship).
Image: `labels/sentinel3/img/sheet_17.jpg`, 3,972,053 B, 3072 x 4096,
sha256 `d7785f9f472a47486f55f1738ec21d18402c7d4e11db8e7bb2fb2a929765731e`.
Scope: the fifteenth and last printed party row, and the sheet-level C2 pass block
once that row was read. One row, one sheet. No other sheet was opened.

Provenance of the numbers: every figure, letter and pixel count below comes from a
script in `/home/pierce/work/evidence_t728` reading the JPEG directly. No OCR
package, no model call and no network was used by any measurement. The vision tool
was used only to look at a crop *after* the numbers existed, as a sanity check on
what the numbers said; no number in the record or in this document comes from it.
`groundTruthVotes` was read only after the record was written, and only to report
agreement.

## 1. Result

Position 15 is ZLP with **1** vote, box `[1046, 3299, 126, 77]`, state PRESENT.
With it written the record carries all fifteen printed party rows, each with a
transcription and a measured box, and the single annotation pass covers all of
them:

    C2 before  PASS  human transcription evidenced: 1 complete annotation pass(es) (pierce pass 1); 14 of 14 transcribed values carry a bbox
    C2 after   PASS  human transcription evidenced: 1 complete annotation pass(es) (pierce pass 1); 15 of 15 transcribed values carry a bbox

    C3 before  PASS  full label record: schema-valid against /home/pierce/work/ec8abench/schema/sheet_label.schema.json (0 errors)
    C3 after   PASS  full label record: schema-valid against /home/pierce/work/ec8abench/schema/sheet_label.schema.json (0 errors)

    $ python3 -m unittest tests.test_c2_contract
    Ran 10 tests in 0.032s
    OK

    record before: 52,345 B  sha256 894f8766b1882a54a2a960113a136e1b67304a9a550c0080d6db0cc5ab1ed211  14 rows
    record after:  58,475 B  sha256 d0c39f159b37bef3c142144a48d546772bba3fd67c9a1f27a8bd4ea98da798c0  15 rows

Row sum 215. The sheet's own summary block, printed below the party table, reads
`— 215 —` / "TWO HUNDRED AND FIFTEEN" in a separate block, and the manifest's
fifteen entries sum to 215. Mismatches left unedited: none, because there were
none (section 6).

C2 already passed on the fourteen-row record, so this ticket did not turn a FAIL
into a PASS the way T695 did on sheet_13. What it closes is coverage: the pass
block now covers the last row instead of the first fourteen, and the record
evidences 15 of 15 rather than 14 of 14. Saying it that way matters, because the
old line was true and the sheet was not finished.

## 2. The record's blocks, before and after

Per-key raw byte sizes, from the raw text of both files with no re-serialisation
(`t728_keybytes.txt`):

| Key | Raw bytes before | Raw bytes after | State |
|---|---|---|---|
| annotations | 206 | 206 | **changed** - two values moved, byte length unchanged |
| checks | 121 | 121 | identical |
| context | 220 | 220 | identical |
| created_at | 22 | 22 | identical |
| fields | 749 | 749 | identical |
| filename | 14 | 14 | identical |
| form_read | 124 | 124 | identical |
| image | 310 | 310 | identical |
| label_version | 7 | 7 | identical |
| notes | 8362 | 8362 | identical |
| quality | 22 | 22 | identical |
| rows | 41,961 | 48,091 | grew by one row |
| sheet_id | 10 | 10 | identical |
| status | 13 | 13 | identical |

Twelve of the fourteen keys are byte-identical. `rows` grew by exactly one
element and `annotations` moved two values; section 5 states that change rather
than hiding it, because the ticket asked for every existing key to stay
byte-identical and this one did not.

Rows 1-14, compared element by element on raw text (`t728_rowhashes.txt`):

    pos  party    votes  bytes  sha12 before sha12 after  state
    1    A        117    854    191aa04377ac 191aa04377ac identical
    2    AA       0      802    8a7f13915219 8a7f13915219 identical
    3    AAC      0      1381   d7b7c513a188 d7b7c513a188 identical
    4    ADC      2      1193   c808f525e147 c808f525e147 identical
    5    ADP      1      2119   0e640c20d274 0e640c20d274 identical
    6    APC      94     2685   b8143d11df64 b8143d11df64 identical
    7    APGA     0      3479   bebe9f3db138 bebe9f3db138 identical
    8    APM      0      3541   2764cd23a830 2764cd23a830 identical
    9    APP      0      3365   4b97683768e9 4b97683768e9 identical
    10   BP       0      2958   9ed8424ac1c2 9ed8424ac1c2 identical
    11   NNPP     0      5013   548db6351827 548db6351827 identical
    12   PRP      0      4895   b7ee351aa91a b7ee351aa91a identical
    13   SDP      0      5226   a5ca6221a2a1 a5ca6221a2a1 identical
    14   YPP      0      4391   890ef7edce7f 890ef7edce7f identical
    15   ZLP      1      6126   —            66151a1be730 NEW

    rows 1-14 compared byte-for-byte; differing: 0

The row-15 element is 6,126 B. The whole file grew by 6,130 B: the element, the
`,` and the newline the array needed.

`keydiff.py` (the T722 copy, unchanged) reports one key differing and compares
only the first twelve rows:

    keys differing or missing: 1        # annotations
    rows 1-12 byte-identical: NO

That `NO` is the script's bookkeeping, not a row difference. It hard-codes a
twelve-row window and prints every row from the thirteenth on as NEW, so rows 13
and 14 come back `NEW 5226 B sha a5ca6221a2a1` and `NEW 4391 B sha 890ef7edce7f` -
exactly the hashes those rows carried before this ticket. And its final line tests
the shared `bad` counter, which the annotations difference has already incremented,
so a key difference flips a line that reads as a row verdict. Its twelve per-row
lines all say `identical` with matching sha12.

`t728_rowhashes.py` exists because of that: it compares the element spans of all
fifteen rows directly, hashes them, and finds rows 1-14 byte-identical and row 15
new. It is the authority for the table above; the keydiff is quoted because it is
the tool the ticket names, together with the reason its last line reads NO.

## 3. The fifteen positions and their verdicts

"Manifest" is the `groundTruthVotes` entry for the same party, read after the
write. "Box" is the record's own bbox, measured by the row's script.

| pos | party | votes | bbox | manifest | verdict |
|---|---|---|---|---|---|
| 1 | A | 117 | [985, 1645, 188, 89] | 117 | agree |
| 2 | AA | 0 | [982, 1779, 206, 56] | 0 | agree |
| 3 | AAC | 0 | [998, 1887, 199, 58] | 0 | agree |
| 4 | ADC | 2 | [1069, 2007, 167, 58] | 2 | agree |
| 5 | ADP | 1 | [1060, 2115, 114, 76] | 1 | agree |
| 6 | APC | 94 | [1050, 2220, 172, 107] | 94 | agree |
| 7 | APGA | 0 | [1075, 2348, 175, 62] | 0 | agree |
| 8 | APM | 0 | [1034, 2463, 171, 77] | 0 | agree |
| 9 | APP | 0 | [1020, 2584, 178, 69] | 0 | agree |
| 10 | BP | 0 | [1060, 2702, 177, 59] | 0 | agree |
| 11 | NNPP | 0 | [1041, 2816, 148, 65] | 0 | agree |
| 12 | PRP | 0 | [1030, 2939, 163, 66] | 0 | agree |
| 13 | SDP | 0 | [937, 3073, 194, 61] | 0 | agree |
| 14 | YPP | 0 | [992, 3181, 188, 73] | 0 | agree |
| 15 | ZLP | 1 | [1046, 3299, 126, 77] | 1 | agree |

Fifteen positions, fifteen parties, fifteen manifest keys, no key in the manifest
that the record lacks, sums 215 and 215.

## 4. How position 15 was read

**Where the row is.** The band is bounded on both sides by a printed rule. The
14/15 rule was refitted here and came back as T722 left it: `y = -0.02551 x +
3291.76`, 7 of 7 windows accepted, max residual 4.24 px. The 15/16 rule -
`y = -0.02578 x + 3413.83`, 7 of 7 windows, max residual 2.69 px - was fitted for
the first time on this ticket, and it is the party table's bottom border. Below it
the sheet changes character: a printed "VALID VOTES" line with handwritten
`— 215 —` and "TWO HUNDRED AND FIFTEEN". That block is a summary, not a party row,
and it is not annotated here; it does serve as an independent check, because 215
is what the fifteen party rows sum to.

At the box's corners: crown y3299 sits 33.9 px (x1046) and 37.1 px (x1171) below
the 14/15 rule, and the foot y3375 is 11.9 px (x1046) and 8.6 px (x1171) above the
15/16 rule. Both sides clear on every corner.

**The figures.** Four components in the figures cell x892-1359 y3260-3395 under
the T637 mask `(B-R) > 12`, `(B-G) > 8`, luminance < 185, each >= 40 px:

| component | extent | size | ink px (T637) | ink px (record rule) |
|---|---|---|---|---|
| leading dash | x892-1010 y3324-3346 | 119 x 23 | 1,077 | 848 |
| first figure | x1046-1138 y3302-3362 | 93 x 61 | 2,977 | 2,496 |
| second figure | x1150-1171 y3299-3375 | 22 x 77 | 882 | 741 |
| trailing dash | x1206-1328 y3316-3349 | 123 x 34 | 1,450 | 1,237 |

The record rule is the one the earlier rows were checked against: `B - max(R,G) >
25` and `B > 50`. The box is the union of the two figures at their own ink extent,
`[1046, 3299, 126, 77]`, density 0.334 under the record rule (3,237 px) and 0.398
under T637 (3,859 px). Ink identity holds under both masks: 3,237 = 2,496 + 741
and 3,859 = 2,977 + 882, with the two figure boxes disjoint - unlike rows 13 and
14, the two figures never touch, so no saddle or split was needed.

Both dashes stand clear. The left gap x1011-1045 and the right gap x1172-1205 hold
0 blue pixels under either mask, and the 3-px strips outside all four box edges
hold 0 px under both (gate condition 2). A dash inside the box would have broken
ink identity; it does not.

**The two glyphs.** The first figure is one closed oval with a single counter
61 x 29 at [1063,3320] holding 1,241 px and nothing outside the loop: a 16-px run
at the crown (x1077-1092 on y3303), a 68-px run at 25 percent (x1055-1122 on
y3317), three runs at 50 percent (17 px x1047-1063, 6 px x1068-1073, 16 px
x1123-1138 on y3332), two at 75 percent (26 px x1047-1072, 31 px x1101-1131 on
y3347) and a 25-px run at the base (x1057-1081 on y3361). Closed at crown and base
around one counter: a **0**.

The second figure has no closed counter at all and exactly one run on every probe
row - 7 px at the crown (x1151-1157 on y3300), 13 px at 25 percent (x1152-1164),
13 px at 50 percent (x1154-1166), 12 px at 75 percent (x1158-1169), 7 px at the
base (x1164-1170 on y3374). One bare pen stroke drifting 19 px right as it
descends, no serif, no base bar, nothing enclosed: a **1**. Its 22 px width is the
pen's width - the zero's walls run 16-17 px - not a second stroke.

The slot is the printed two-digit field, so the entry is recorded as `01` rather
than having the zero padded away, and the value is 1.

The measure is not decisive on its own and is not used as if it were. IoU against
glyphs already committed on this sheet, bbox-normalised to 64 x 64: the 0 scores
0.578 / 0.730 / 0.606 / 0.614 (mean 0.632) against the four zeros of rows 13-14
and 0.523 / 0.544 / 0.418 / 0.607 (mean 0.523) against the four ones of rows 1 and
5; the 1 scores 0.178 / 0.264 / 0.203 / 0.211 against those zeros and 0.550 /
0.553 / 0.704 / 0.253 against those ones. The 1 separates cleanly, the 0 does not
(0.109 margin over the ones, the same weakness rows 13 and 14 showed). The reading
rests on the counters and run profiles; IoU is reported as comparison only.

**The words.** Window x1363-2100 y3262-3372, 11,440 blue px, three letter groups:

| letter | extent | size | ink px | counters |
|---|---|---|---|---|
| O | x1446-1547 y3280-3356 | 102 x 77 | 3,497 | one, 54 x 50 at [1464,3296] = 2,068 px, plus a 10 x 28 sliver (178 px) where the closing stroke doubles back |
| N | x1564-1661 y3282-3366 | 98 x 85 | 3,415 | none - two stems with a diagonal, three runs at 50 percent |
| E | x1663-1768 y3271-3356 | 106 x 86 | 4,329 | none - left stem with three bars, a 90-px base bar at 85 percent |

Gaps 16 px and 0 px. O, N, E: one word, three letters, one counter among them.
Figures and words agree: PRESENT, 1.

The N's lower limit is y3366 for a reason worth stating: from y3370 the summary
block's first tall strokes climb above the 15/16 rule at x1565-1590 and join the
letter's right stem. The window stops where the two are still separate, and the
ink trailing to y3380 under that letter is reported as pen tail, not as a fourth
glyph and not as table intrusion.

**The party.** Printed cell x560-800 y3292-3392, grey < 150, components >= 100 px,
**0 blue pixels** in the cell - nothing handwritten here, so the party is read from
print alone:

| letter | extent | ink px | structure |
|---|---|---|---|
| Z | x586-623 y3304-3363 | 1,259 | no counter; top bar broken into fragments, single 12-px run on the diagonal at 45 percent, full-width 38-px bar at 88 percent |
| L | x629-661 y3304-3363 | 797 | no counter; an 8-9 px stem at every probe row, then a 31-px bar at 88 percent |
| P | x667-701 y3304-3362 | 1,129 | one counter 15 x 15 at [676,3315], confined to the upper half, closed by a 34-px run at 45 percent; only the 8-10 px left stem below |

Z, L, P: three letters, one counter. The manifest's order for position 15 agrees,
and that was checked after the cell was transcribed, not before.

## 5. The pass block as written, and the two values it moved

The annotation entry after the write:

    {"annotator_id": "pierce", "finished_at": "2026-12-12T00:31:13Z", "minutes": 210.5,
     "pass": 1, "started_at": "2026-12-11T21:00:42Z", "tool_version": "handlabel-sentinel3/0.7.0"}

`annotator_id`, `pass`, `started_at` and `tool_version` are untouched. Two values
moved, and they had to:

- `finished_at` 2026-12-11T23:16:15Z -> 2026-12-12T00:31:13Z
- `minutes` 135.6 -> 210.5

The reason is that the old finish predates this row. Position 15 was measured and
written in the minutes before 00:31:13Z; a pass block that stops at 23:16:15Z
would certify a complete pass over a sheet whose last row had not been transcribed
yet. That is the one thing a C2 block exists to prevent, so the finish had to
advance with the work. `minutes` is elapsed wall clock on this sheet
(21:00:42Z -> 00:31:13Z = 210.5 min), the same quantity T695 documented for
sheet_13's 2908.3 - it is not a claim of 210 minutes of continuous work, and no
timer was running.

This is the deviation from the ticket's "every existing key byte-identical", stated
plainly: twelve of fourteen keys and all of rows 1-14 are byte-identical, `rows`
grew by one element, and `annotations` moved two values for the reason above. The
alternative - leaving 23:16:15Z - would have satisfied the key diff and made the
record lie.

`checks` stays all `null` and `status` stays `INCOMPLETE`: the four summary fields
(`accredited_voters`, `rejected`, `total_cast`, `total_valid`) are still UNREAD,
because this ticket read party rows, and the summary block below the table was used
as a check on the row sum, not transcribed into the record. A sheet whose summary
fields are unread is not complete, whatever its C2 verdict says.

## 6. Verification

`t728_gate.py` - eight conditions on the committed record and the image:

    [1] bbox parity      record [1046, 3299, 126, 77] == measured [1046, 3299, 126, 77]  OK
    [2] strip            top/bottom/left/right 3-px strips: 0 blue637 px, 0 blue px each  OK
    [3] dash split       dash x892-1010 (848 px) and x1206-1328 (1,237 px), 0 px inside the box  OK
    [4] ink identity     3,237 = 2,496 + 741; T637 3,859 = 2,977 + 882; boxes disjoint  OK
    [5] counters         zero: one counter (1063,3320,61,29,1241); one: none  OK
    [6] rule clearance   crown 33.9/37.1 px below 14/15, foot 11.9/8.6 px above 15/16  OK
    [7] party cell blue  0 px in x560-800 y3292-3392  OK
    [8] party print      3 letters, 1 counter  OK

    FAILS: none

`t728_record_check.py` - read-only, on the committed record:

    rows: 15, positions [1..15]; row sum: 215 (117 + 2 + 1 + 94 + 1)
    states: ['PRESENT']; every row boxed: True
    validate_label(strict=False): 0 error(s)
    published schema: 0 error(s)
    check_c2: True, ... 15 of 15 transcribed values carry a bbox
    check_c3: True, ... schema-valid ... (0 errors)
    record sha256 after: d0c39f...98c0 (unchanged: True)   # the checker does not write

Contract tests, run in the repo: `Ran 10 tests in 0.032s / OK`.

Manifest comparison (`t728_gt_compare.py`, run after the write): 15 of 15 agree,
0 mismatches, record sum 215, manifest sum 215, manifest parties the record lacks:
none. Nothing was adjusted to reach that.

## 7. Limitations

- **The pass block's own honesty.** One pass, one annotator, no second reader. The
  boxes and readings are reproducible from the scripts, but "two independent
  transcribers" is not what this record can claim.
- **No network was used to read anything.** The sheet was measured from the local
  JPEG, and `groundTruthVotes` from the local manifest. The only network traffic in
  this ticket is the `git push` the ticket asks for.
- **`annotations` moved.** Disclosed in section 5; a reviewer who wants literal
  byte-identity on every pre-existing key will find this record falls short of the
  ticket's wording in exactly that key, by design.
- **The 0 is the weak glyph.** IoU margin 0.109 over the committed ones. The
  counters and run profiles carry the reading; the overlap does not.
- **The N's lower boundary is a judgement.** Ink from the summary block joins the
  letter's stem below y3366, so the letter's extent stops at y3366. A different
  cut would change the letter's pixel count, not the word read.
- **IoU is comparison only.** It is reported for continuity with rows 13-14, not
  as evidence.
- **The summary block is not annotated.** It agrees with the row sum (215), which
  is a check, not a transcription. The four summary fields remain UNREAD and
  `status` remains `INCOMPLETE` for that reason.
- **Vision was not used to produce any number.** It read crops after the fact and
  disagreed with the overlay once (claiming the red box excluded the second
  figure, an artefact of a 3-px line drawn over the figure's own edge column);
  the pixel counts show the box is the union of the two figures' extents.

## 8. Evidence

All scripts and outputs live in `/home/pierce/work/evidence_t728`, outside the
repo, and each is re-runnable against the image and the committed record.

| File | What it holds |
|---|---|
| `t728_band_probe.py` / `.txt` | luminance, ink and blue profile across the row-15 band |
| `t728_measure.py` / `.txt` | component inventory in the figures cell under both masks |
| `t728_rules.py` / `.txt` | refit of 14/15, first fit of 15/16, 7 windows each |
| `t728_detail.py` / `.txt` | counters, run profiles, dash gaps, strips, ink identity, clearance, words, party |
| `t728_words.py` / `.txt` | letter counters and run profiles for O, N, E |
| `t728_iou.py` / `.txt` | IoU against the committed zeros and ones (comparison only) |
| `build_record.py` / `build_record.txt` | writes the row-15 element and advances the pass block |
| `t728_keybytes.py` / `.txt` | the per-key byte table in section 2 |
| `t728_rowhashes.py` / `.txt` | per-row sha12 for rows 1-15, before vs after |
| `keydiff.py` / `t728_keydiff.txt` | the T722 key diff, unchanged |
| `t728_record_check.py` / `.txt` | the record checker output quoted in section 6 |
| `t728_gate.py` / `.txt` | the eight-condition gate and the QC overlay |
| `t728_gt_compare.py` / `.txt` | manifest comparison, run after the write |
| `t728_qc_row_15.jpg`, `_zoom.jpg`, `_zoom4x.png` | QC overlays: box red, figures green, dashes blue, rules orange |

Record: `docs/evidence/records/SENT3-17.json`, 58,475 B,
sha256 `d0c39f159b37bef3c142144a48d546772bba3fd67c9a1f27a8bd4ea98da798c0`.