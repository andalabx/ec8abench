# EC8ABench C2/C3 status: all 20 SENT3 records, live sweep

Regenerated from machine output only by `tools/gen_c2_status.py` (T892, republication of the T887 live sweep with repo-relative paths; no verdict changed). No verdict is typed by hand and no record or label was edited: each file was opened read-only, hashed, and judged by `ec8abench.admissibility.check_c2` and `check_c3`.

## Method

```
python3 tools/gen_c2_status.py --write
```

Records directory: `docs/evidence/records-full`. Checker: `ec8abench/admissibility.py` sha256 `3bba29d31bf8e0eedbfd69904b9fd4746113ffd5e454ef1d51178dd9a2d1a936`. Schema: `schema/sheet_label.schema.json`. The regeneration is deterministic: it embeds no sweep time, interpreter version, or machine-local path, so `python3 tools/gen_c2_status.py --check` reproduces this file byte-for-byte from a fresh clone.

Each sheet line: sheet, byte size and sha256 (computed over the record JSON bytes), then `check_c2` and `check_c3` verdicts with the checkers' own reason strings. For each failing base record, the label sibling path and its `check_c3` verdict are shown.

## Per-sheet verdicts

| sheet | C2 | C3 | bytes | sha256 | C2 reason | C3 reason | label sibling (failing base records) | sibling C3 | sibling C3 reason |
|-------|----|----|-------|--------|-----------|-----------|----------------------------------------|------------|-------------------|
| SENT3-01 | PASS | PASS | 7814 | c66d5e3b7b42dbe25442d813eeea436ec62642b167b28fbea7a32f85e44bf0de | human transcription evidenced: 1 complete annotation pass(es) (pierce pass 1); 19 of 19 transcribed values carry a bbox | full label record: schema-valid against schema/sheet_label.schema.json (0 errors) | - | - | - |
| SENT3-02 | PASS | PASS | 10525 | fe03b382113695614cce6bab13231fb091a21932fe8f7d2fa5bb24bcb6debc37 | human transcription evidenced: 2 complete annotation pass(es) (pierce pass 1, pierce pass 2); 19 of 19 transcribed values carry a bbox | full label record: schema-valid against schema/sheet_label.schema.json (0 errors) | - | - | - |
| SENT3-03 | PASS | PASS | 9079 | e57d444d8bbb5d1b85ba86e1455be489dd2d84d52067194503d56e2f9a213909 | human transcription evidenced: 1 complete annotation pass(es) (pierce pass 1); 19 of 19 transcribed values carry a bbox | full label record: schema-valid against schema/sheet_label.schema.json (0 errors) | - | - | - |
| SENT3-04 | PASS | PASS | 7055 | bd99b50f2e1a44ea0725c1af4e7907efce9b94ed4498fa0dec07dd73a03da5db | human transcription evidenced: 1 complete annotation pass(es) (pierce pass 1); 19 of 19 transcribed values carry a bbox | full label record: schema-valid against schema/sheet_label.schema.json (0 errors) | - | - | - |
| SENT3-05 | PASS | FAIL | 23240 | 2743fb3f322964618c6d8f31169796b4b1be8cde3706e5c9ed30d64dd02d2988 | human transcription evidenced: 1 complete annotation pass(es) (pierce pass 1); 6 of 6 transcribed values carry a bbox | schema-invalid: 10 error(s); 9 of 11 required blocks absent (label_version, sheet_id, created_at, image, context, quality, fields, checks, status) | docs/evidence/records-full/SENT3-05.label.json | PASS | full label record: schema-valid against schema/sheet_label.schema.json (0 errors) |
| SENT3-06 | PASS | PASS | 7552 | d292e71d3656f64a0cb893bac5a3a22830bb794703b1eba03344c9c5d20f0e0a | human transcription evidenced: 2 complete annotation pass(es) (pierce pass 1, pierce pass 2); 10 of 10 transcribed values carry a bbox | full label record: schema-valid against schema/sheet_label.schema.json (0 errors) | - | - | - |
| SENT3-07 | PASS | FAIL | 11198 | 4ac3f62a8ad2be6bbf7de957e05a7a3b89a1c0249cabf2e196894cf57d43c840 | human transcription evidenced: 1 complete annotation pass(es) (pierce pass 1); 15 of 15 transcribed values carry a bbox | schema-invalid: 10 error(s); 9 of 11 required blocks absent (label_version, sheet_id, created_at, image, context, quality, fields, checks, status) | docs/evidence/records-full/SENT3-07.label.json | PASS | full label record: schema-valid against schema/sheet_label.schema.json (0 errors) |
| SENT3-08 | PASS | FAIL | 18484 | 74cab6d00af11f3d91e2070a0e081504de9cb218cd48982d7465e11e021b75e5 | human transcription evidenced: 1 complete annotation pass(es) (pierce pass 1); 15 of 15 transcribed values carry a bbox | schema-invalid: 10 error(s); 9 of 11 required blocks absent (label_version, sheet_id, created_at, image, context, quality, fields, checks, status) | docs/evidence/records-full/SENT3-08.label.json | PASS | full label record: schema-valid against schema/sheet_label.schema.json (0 errors) |
| SENT3-09 | PASS | FAIL | 25272 | c788c6c92d666af102c4616ca8160037556d4b43436f1852d51eaf99092ed1c4 | human transcription evidenced: 1 complete annotation pass(es) (hopkins pass 1); 15 of 15 transcribed values carry a bbox | schema-invalid: 10 error(s); 9 of 11 required blocks absent (label_version, sheet_id, created_at, image, context, quality, fields, checks, status) | docs/evidence/records-full/SENT3-09.label.json | PASS | full label record: schema-valid against schema/sheet_label.schema.json (0 errors) |
| SENT3-10 | PASS | FAIL | 30979 | 0e2dd05ae4b3f89d78c377d72c85a80282cc5d661809035a7e7fa19fedecd3f4 | human transcription evidenced: 1 complete annotation pass(es) (rivest pass 1); 15 of 15 transcribed values carry a bbox | schema-invalid: 10 error(s); 9 of 11 required blocks absent (label_version, sheet_id, created_at, image, context, quality, fields, checks, status) | docs/evidence/records-full/SENT3-10.label.json | PASS | full label record: schema-valid against schema/sheet_label.schema.json (0 errors) |
| SENT3-11 | PASS | FAIL | 22061 | cbafbd4e005a28b59776b3a1f09c5354a535d0e83d2880f032f001e18843b7f6 | human transcription evidenced: 1 complete annotation pass(es) (liskov pass 1); 15 of 15 transcribed values carry a bbox | schema-invalid: 10 error(s); 9 of 11 required blocks absent (label_version, sheet_id, created_at, image, context, quality, fields, checks, status) | docs/evidence/records-full/SENT3-11.label.json | PASS | full label record: schema-valid against schema/sheet_label.schema.json (0 errors) |
| SENT3-12 | PASS | PASS | 43957 | b2a10f098e0e911020f6af858704b765638dbd1ca7a363caf2d1ba50ff05b936 | human transcription evidenced: 2 complete annotation pass(es) (pierce pass 1, pierce pass 2); 18 of 18 transcribed values carry a bbox | full label record: schema-valid against schema/sheet_label.schema.json (0 errors) | - | - | - |
| SENT3-13 | PASS | PASS | 21854 | df7fd86b90d654b01fabf8b04c72fdecad049e9bed7cc42060c5fc5211a7dffe | human transcription evidenced: 1 complete annotation pass(es) (pierce pass 1); 19 of 19 transcribed values carry a bbox | full label record: schema-valid against schema/sheet_label.schema.json (0 errors) | - | - | - |
| SENT3-14 | PASS | PASS | 45774 | 7d457a96beb3328815f95cdbda7210fbcae8079fbf6ca72fa0b5d60b4e44c7a8 | human transcription evidenced: 2 complete annotation pass(es) (rivest pass 1, rivest pass 1); 16 of 16 transcribed values carry a bbox | full label record: schema-valid against schema/sheet_label.schema.json (0 errors) | - | - | - |
| SENT3-15 | PASS | FAIL | 12064 | 337cbfa64b1daf264f912460ff73e694dcd0f52df8ad26001c498a26ade273b5 | human transcription evidenced: 1 complete annotation pass(es) (hopkins pass 1); 15 of 15 transcribed values carry a bbox | schema-invalid: 10 error(s); 9 of 11 required blocks absent (label_version, sheet_id, created_at, image, context, quality, fields, checks, status) | docs/evidence/records-full/SENT3-15.label.json | PASS | full label record: schema-valid against schema/sheet_label.schema.json (0 errors) |
| SENT3-16 | PASS | FAIL | 34296 | e279189c08f2c6c9f1b18e21b242574c6a0f1a2a2eefcb27bff7456c2061ed96 | human transcription evidenced: 1 complete annotation pass(es) (liskov pass 1); 15 of 15 transcribed values carry a bbox | schema-invalid: 10 error(s); 9 of 11 required blocks absent (label_version, sheet_id, created_at, image, context, quality, fields, checks, status) | docs/evidence/records-full/SENT3-16.label.json | PASS | full label record: schema-valid against schema/sheet_label.schema.json (0 errors) |
| SENT3-17 | PASS | FAIL | 10832 | 671c6493b322558e30ed9e9dda4b13389d3607642202a1a3133bc846a8dc5747 | human transcription evidenced: 1 complete annotation pass(es) (pierce pass 1); 15 of 15 transcribed values carry a bbox | schema-invalid: 10 error(s); 9 of 11 required blocks absent (label_version, sheet_id, created_at, image, context, quality, fields, checks, status) | docs/evidence/records-full/SENT3-17.label.json | PASS | full label record: schema-valid against schema/sheet_label.schema.json (0 errors) |
| SENT3-18 | PASS | PASS | 57204 | f6bf83b6c036143ccf3fe19c125f361d2128168421b40ec01bfba984877927ca | human transcription evidenced: 2 complete annotation pass(es) (pierce pass 1, pierce pass 2); 19 of 19 transcribed values carry a bbox | full label record: schema-valid against schema/sheet_label.schema.json (0 errors) | - | - | - |
| SENT3-19 | PASS | FAIL | 13857 | f6f5f185384f0ba04172ee2af12938566ccc8a546c6834b9cd0202b8b1b7d3ff | human transcription evidenced: 1 complete annotation pass(es) (hopkins pass 1); 8 of 8 transcribed values carry a bbox | schema-invalid: 10 error(s); 9 of 11 required blocks absent (label_version, sheet_id, created_at, image, context, quality, fields, checks, status) | docs/evidence/records-full/SENT3-19.label.json | PASS | full label record: schema-valid against schema/sheet_label.schema.json (0 errors) |
| SENT3-20 | PASS | FAIL | 29655 | df04e1024ad3ab550956567c50d824044305efc027ac4922a70bccb72e00a4ea | human transcription evidenced: 1 complete annotation pass(es) (liskov pass 1); 3 of 3 transcribed values carry a bbox | schema-invalid: 34 error(s); 9 of 11 required blocks absent (label_version, sheet_id, created_at, image, context, quality, fields, checks, status) | docs/evidence/records-full/SENT3-20.label.json | PASS | full label record: schema-valid against schema/sheet_label.schema.json (0 errors) |

## Pass counts

| check | pass count | out of |
|-------|------------|--------|
| C2 | 20 | 20 |
| C3 | 9 | 20 |

Label siblings of failing base records passing C3: 11 of 11 present.

## Open C2 failures

None. Measured result: 0 open C2 failures.

## Raw output

See the T887 transcript (`T887_transcript.txt`) for the sweep SUMMARY lines and make test exit; the table above is the sweep stdout verbatim.

## History

T887 live sweep 2026-12-12T13:49:56Z: regenerated against checker `ec8abench/admissibility.py` sha256 `3bba29d31bf8e0eedbfd69904b9fd4746113ffd5e454ef1d51178dd9a2d1a936` on a fresh clone of main b641fbed681a372f1467b090eb39f2f0dfcda94a; rebases the T849 file sha256 5c39a40c4010963b08c6e340eb3d9076d7ae62806841346b258dd8a69bca72be. If any number differs from the T849 file, this fresh sweep wins. T892 republishes the same sweep through `tools/gen_c2_status.py` with repo-relative paths only; the C2 20/20 and C3 9/20 counts are unchanged.
