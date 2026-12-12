# C3-passing label siblings — sha256 manifest (T848)

Published copies of the eleven `.label.json` siblings that pass
`check_c3` for the sentinel3 sheets whose base records do not pass C3
on their own. Source bytes were the bench records directory outside
this repository. Full copies of the base records and label siblings
are published in `docs/evidence/records-full/` (T855). Each published
file is byte-identical to its source (verified before commit).

check_c3 verdicts measured 2026-12-12 with
`tools/check_c3.py` (ec8abench admissibility `check_c3` against
`schema/sheet_label.schema.json`) on the source directory:
`PASS 20/20 canonical artifacts pass C3`; each file below reported
`C3 PASS canonical full label record: schema-valid [...] (0 errors)`.
SENT3-19.label.json sha256 now begins `21b494eb` (corrected under T870;
the pre-T857 `38018f16` bytes carried duplicate party SDP and were replaced).

| path | sha256 | size (bytes) | check_c3 verdict |
|---|---|---:|---|
| `docs/evidence/records/SENT3-05.label.json` | `ce51d20a84415bb160bfda5d1ce55753475a68e432a14b7423738b9b4ff05424` | 24753 | PASS |
| `docs/evidence/records/SENT3-07.label.json` | `7196f6dca1a0973d74814cfddc4292bae1f64159bf0a9ebc300624150d664fff` | 12938 | PASS |
| `docs/evidence/records/SENT3-08.label.json` | `af39f2d5d38045c7d8fde61c18f319683fda91f8fa86577f4fee9aa53bd2da1d` | 20223 | PASS |
| `docs/evidence/records/SENT3-09.label.json` | `3d53c3e5dd44f54231c40545ea8365ed5450f11704da7da03e661f18f2dd3885` | 27006 | PASS |
| `docs/evidence/records/SENT3-10.label.json` | `8ea8c2cb5040e64a41b78f948d029f5324bf70cf26db5a1b14e7929ecfbbad48` | 32724 | PASS |
| `docs/evidence/records/SENT3-11.label.json` | `9c3cfcdc2f4eaeeb40558ce07e5bafec9b92be0cdec8535ab6572548f86e5527` | 23801 | PASS |
| `docs/evidence/records/SENT3-15.label.json` | `6f8f13262f9dede17db79ef2d9abf33117ff74e1dc8639d0f96d1421ff76bac7` | 13143 | PASS |
| `docs/evidence/records/SENT3-16.label.json` | `387ce8b55a3afd100632f188f6f6cf258d9f71b00a0f0a6f9e52db7644560bbf` | 36042 | PASS |
| `docs/evidence/records/SENT3-17.label.json` | `ae09e1eadae8f6f697dc2f79d7ccb070726780cda2f8157ef7dd5c2e671e662c` | 12560 | PASS |
| `docs/evidence/records/SENT3-19.label.json` | `21b494eb7ee2412ff81154a276402253049cae16929710eb353e48ad14604eec` | 14482 | PASS |
| `docs/evidence/records/SENT3-20.label.json` | `4bd6b5e3c562738925dcd7ea24aa8523f9b14174d347a68691493634d18b3455` | 30679 | PASS |

Base records are untouched by this change; only the eleven
label siblings above and this manifest are added. T870 note: the
SENT3-19 base and label files in both record trees were replaced
with the corrected bytes, and their pins here and in the gold
manifest were updated to match.
