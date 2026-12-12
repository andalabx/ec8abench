# Open PR reconciliation against main

Date: 2026-12-12. Scope: the three open pull requests on andalabx/ec8abench at the start of this ticket, compared file by file against main at 631df82. Main had advanced to ee3c87a by the time this document was pushed. The payload files named below are unchanged between 631df82 and ee3c87a, so the verdicts hold at both revisions. No pull request was merged. Each pull request was closed with a comment that states the landed commit and the proving file.

## Result

Each pull request purpose is already on main, so nothing needed to be rebased and landed. The large tree differences reported for the branches are base drift, not missing work. Each branch payload was compared against its merge base to isolate the real change, and each payload file was then compared against main at 631df82. The comparison shows that main carries the same work, in two cases in a later and stronger form.

## Evidence table

| PR | Head | Purpose | On main? | Proving file or test on main | Action taken |
|---|---|---|---|---|---|
| #1 | 34b3199 | Add tools/check_c4.py and make check-c4 over every base record and label sibling, failing on a repeated party code or position, with a red control (T871). | Yes. Commit 7593277 landed the check on main, and commit d06b29a later hardened tools/check_c4.py with symlink and bad-path guards. | tools/check_c4.py and tests/test_check_c4.py at 631df82. The test test_red_duplicate_party_names_positions_12_and_13_both_sdp proves the red control. | Closed with proof comment https://github.com/andalabx/ec8abench/pull/1#issuecomment-7654513931. Nothing rebased, because the main version is newer than the branch version. |
| #2 | c73627c | Add tools/check_labels_nokey.py and make check-labelkeys to prove published label siblings carry no answer key (T882). | Yes. Commit d0f0ced landed the check on main, and commit 631df82 later strengthened tools/check_labels_nokey.py to walk every path and refuse answer-shaped values. | tools/check_labels_nokey.py at 631df82, with the check-labelkeys target in the Makefile. | Closed with proof comment https://github.com/andalabx/ec8abench/pull/2#issuecomment-7654515820. Nothing rebased, because the main version is newer than the branch version. |
| #3 | 45e9986 | Refuse records directories that escape the tree in tools/check_trees.py, with exit 2 and one clean line (T895). | Yes. Commit b849f30 landed the guard on main. | tools/check_trees.py and tests/test_check_trees_escape.py at 631df82. All three payload files are byte-identical to head 45e9986 at 631df82. | Closed with proof comment https://github.com/andalabx/ec8abench/pull/3#issuecomment-7654517650. Nothing rebased, because there is no missing delta. |

## Findings

PR #1 payload is four files against merge base 1ad6057. At 631df82 the evidence file docs/evidence/T871_C4_CONTROLS.txt and the test file tests/test_check_c4.py are byte-identical to the branch head. The Makefile on main carries the check-c4 target in a later form, and tools/check_c4.py on main carries the T879 guards that the branch predates. Closing the pull request keeps that hardening in place.

PR #2 payload is three files against merge base d06b29a. At 631df82 the Makefile and docs/evidence/T882_CHECK_LABELS_NOKEY_CONTROLS.txt are byte-identical to the branch head. The tools/check_labels_nokey.py on main is longer because commit 631df82 strengthened it. Closing the pull request keeps that strengthening in place.

PR #3 payload is three files against merge base d95dde4. At 631df82 all three files, tools/check_trees.py, tests/test_check_trees_escape.py, and docs/evidence/T895_CHECK_TREES_ESCAPE.txt, are byte-identical to the branch head. The branch tree still differs from main at 631df82 in 13 files, and that difference is base drift from the older merge base, not a missing change.

## Verification

The commands below were run in a clone of andalabx/ec8abench on 2026-12-12. The tree difference counts against 631df82 are 89 files for PR #1, 16 files for PR #2, and 13 files for PR #3, which match the ticket text. The payload diffs against each merge base isolate the real change in each branch.

The tests tests.test_check_c4 and tests.test_check_trees_escape pass on current main with 11 tests run and no failures. The make targets check-c4, check-labelkeys, and check-trees each pass on current main. The check-c4 run reports SUMMARY files=31 sheets=20 failed=0. The check-labelkeys run reports SUMMARY files=11 hits=0. The check-trees run reports SUMMARY shared=31 differ=0.

After this document is pushed, the raw URL for docs/evidence/OPEN_PRS.md on main must return 200, and the three pull requests must read CLOSED. That post-push check is recorded in the ticket reply for T920.
