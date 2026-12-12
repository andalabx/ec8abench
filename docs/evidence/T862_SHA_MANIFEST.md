# T862 SHA Manifest, updated by T870

All 31 synced evidence files match their canonical sources byte for byte.
Ticket T870 updated the two SENT3-19 pins from the pre-T857 bytes to the
corrected bytes (`SENT3-19.json` f6f5f185384f0ba04172ee2af12938566ccc8a546c6834b9cd0202b8b1b7d3ff,
`SENT3-19.label.json` 21b494eb7ee2412ff81154a276402253049cae16929710eb353e48ad14604eec).
Every other pin is unchanged from T862. The files are published in
`docs/evidence/records/` and duplicated byte for byte in
`docs/evidence/records-full/`, which stays because the portable
`tools/check_c3.py` default reads records-full while records/ is the
long-published path; both trees are kept identical so either default
judges the same bytes.

Source: /home/pierce/work/naijaocr-bench/labels/sentinel3/records (not a git repository).
Method: sha256 of each published file in records/ was compared with the
same filename in records-full/ and with the source file at landing time.

## Manifest

| # | path | sha256 | size (bytes) | family |
|---|---|---|---:|---|
| 1 | docs/evidence/records/SENT3-01.json | c66d5e3b7b42dbe25442d813eeea436ec62642b167b28fbea7a32f85e44bf0de | 7814 | base |
| 2 | docs/evidence/records/SENT3-02.json | fe03b382113695614cce6bab13231fb091a21932fe8f7d2fa5bb24bcb6debc37 | 10525 | base |
| 3 | docs/evidence/records/SENT3-03.json | e57d444d8bbb5d1b85ba86e1455be489dd2d84d52067194503d56e2f9a213909 | 9079 | base |
| 4 | docs/evidence/records/SENT3-04.json | bd99b50f2e1a44ea0725c1af4e7907efce9b94ed4498fa0dec07dd73a03da5db | 7055 | base |
| 5 | docs/evidence/records/SENT3-05.json | 2743fb3f322964618c6d8f31169796b4b1be8cde3706e5c9ed30d64dd02d2988 | 23240 | base |
| 6 | docs/evidence/records/SENT3-05.label.json | ce51d20a84415bb160bfda5d1ce55753475a68e432a14b7423738b9b4ff05424 | 24753 | label |
| 7 | docs/evidence/records/SENT3-06.json | d292e71d3656f64a0cb893bac5a3a22830bb794703b1eba03344c9c5d20f0e0a | 7552 | base |
| 8 | docs/evidence/records/SENT3-07.json | 4ac3f62a8ad2be6bbf7de957e05a7a3b89a1c0249cabf2e196894cf57d43c840 | 11198 | base |
| 9 | docs/evidence/records/SENT3-07.label.json | 7196f6dca1a0973d74814cfddc4292bae1f64159bf0a9ebc300624150d664fff | 12938 | label |
| 10 | docs/evidence/records/SENT3-08.json | 74cab6d00af11f3d91e2070a0e081504de9cb218cd48982d7465e11e021b75e5 | 18484 | base |
| 11 | docs/evidence/records/SENT3-08.label.json | af39f2d5d38045c7d8fde61c18f319683fda91f8fa86577f4fee9aa53bd2da1d | 20223 | label |
| 12 | docs/evidence/records/SENT3-09.json | c788c6c92d666af102c4616ca8160037556d4b43436f1852d51eaf99092ed1c4 | 25272 | base |
| 13 | docs/evidence/records/SENT3-09.label.json | 3d53c3e5dd44f54231c40545ea8365ed5450f11704da7da03e661f18f2dd3885 | 27006 | label |
| 14 | docs/evidence/records/SENT3-10.json | 0e2dd05ae4b3f89d78c377d72c85a80282cc5d661809035a7e7fa19fedecd3f4 | 30979 | base |
| 15 | docs/evidence/records/SENT3-10.label.json | 8ea8c2cb5040e64a41b78f948d029f5324bf70cf26db5a1b14e7929ecfbbad48 | 32724 | label |
| 16 | docs/evidence/records/SENT3-11.json | cbafbd4e005a28b59776b3a1f09c5354a535d0e83d2880f032f001e18843b7f6 | 22061 | base |
| 17 | docs/evidence/records/SENT3-11.label.json | 9c3cfcdc2f4eaeeb40558ce07e5bafec9b92be0cdec8535ab6572548f86e5527 | 23801 | label |
| 18 | docs/evidence/records/SENT3-12.json | b2a10f098e0e911020f6af858704b765638dbd1ca7a363caf2d1ba50ff05b936 | 43957 | base |
| 19 | docs/evidence/records/SENT3-13.json | df7fd86b90d654b01fabf8b04c72fdecad049e9bed7cc42060c5fc5211a7dffe | 21854 | base |
| 20 | docs/evidence/records/SENT3-14.json | 7d457a96beb3328815f95cdbda7210fbcae8079fbf6ca72fa0b5d60b4e44c7a8 | 45774 | base |
| 21 | docs/evidence/records/SENT3-15.json | 337cbfa64b1daf264f912460ff73e694dcd0f52df8ad26001c498a26ade273b5 | 12064 | base |
| 22 | docs/evidence/records/SENT3-15.label.json | 6f8f13262f9dede17db79ef2d9abf33117ff74e1dc8639d0f96d1421ff76bac7 | 13143 | label |
| 23 | docs/evidence/records/SENT3-16.json | e279189c08f2c6c9f1b18e21b242574c6a0f1a2a2eefcb27bff7456c2061ed96 | 34296 | base |
| 24 | docs/evidence/records/SENT3-16.label.json | 387ce8b55a3afd100632f188f6f6cf258d9f71b00a0f0a6f9e52db7644560bbf | 36042 | label |
| 25 | docs/evidence/records/SENT3-17.json | 671c6493b322558e30ed9e9dda4b13389d3607642202a1a3133bc846a8dc5747 | 10832 | base |
| 26 | docs/evidence/records/SENT3-17.label.json | ae09e1eadae8f6f697dc2f79d7ccb070726780cda2f8157ef7dd5c2e671e662c | 12560 | label |
| 27 | docs/evidence/records/SENT3-18.json | f6bf83b6c036143ccf3fe19c125f361d2128168421b40ec01bfba984877927ca | 57204 | base |
| 28 | docs/evidence/records/SENT3-19.json | f6f5f185384f0ba04172ee2af12938566ccc8a546c6834b9cd0202b8b1b7d3ff | 13857 | base |
| 29 | docs/evidence/records/SENT3-19.label.json | 21b494eb7ee2412ff81154a276402253049cae16929710eb353e48ad14604eec | 14482 | label |
| 30 | docs/evidence/records/SENT3-20.json | df04e1024ad3ab550956567c50d824044305efc027ac4922a70bccb72e00a4ea | 29655 | base |
| 31 | docs/evidence/records/SENT3-20.label.json | 4bd6b5e3c562738925dcd7ea24aa8523f9b14174d347a68691493634d18b3455 | 30679 | label |

31 files: 20 base, 11 label. SENT3-19 base is f6f5f185384f and its label is 21b494eb7ee2.

Ticket T914 added rows 32 and 33 for the two red-control proofs committed
in `docs/evidence/T908_RED_CONTROLS.txt` and
`docs/evidence/T909_LABEL_KEY_SHAPES.md`.
They are evidence documents, not synced record files, so `make check-sync`
still checks the 31 records/*.json pins above.
| 32 | docs/evidence/T908_RED_CONTROLS.txt | 6bf72a52446e48846b9ff4ecff436727be3731673dae1568e123010d9a0c5595 | 2562 | evidence |
| 33 | docs/evidence/T909_LABEL_KEY_SHAPES.md | 74a736ef26df31985111663f17d37ee3054b6f91b0d87d84429c71393760f1d2 | 8620 | evidence |
