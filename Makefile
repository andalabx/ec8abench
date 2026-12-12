PYTHON ?= python3

.PHONY: test score verify wheel clean scores check-scores check-c3 check-c3-full check-c4 check-trees check-sync

test:
	$(PYTHON) -m unittest discover -s tests -v
	$(MAKE) check-c3
	$(MAKE) check-c3-full
	$(MAKE) check-c4
	$(MAKE) check-trees
	$(MAKE) check-scores
	$(MAKE) check-sync

# T844: one C3 verdict per sentinel3 file. Iterates the 20 base records
# and every .label.json sibling, prints one line per file, and exits
# non-zero when a canonical artifact (a label sibling, or a base record
# that passes C3 itself) fails C3 or is stale against its base record.
# RECORDS_DIR overrides the default in-repo records directory
# (docs/evidence/records-full); EC8ABENCH_RECORDS_DIR also overrides it.
RECORDS_DIR ?=
check-c3:
	$(PYTHON) tools/check_c3.py $(if $(RECORDS_DIR),--records-dir $(RECORDS_DIR))

# T877: prove C3 over the second record tree on its own. check-c3 defaults
# to docs/evidence/records-full, so that target alone cannot show both
# trees pass independently. check-c3-full names the records-full tree
# explicitly (its own RECORDS_FULL_DIR override defaults to that tree).
# It is wired into `make test` beside check-c3. The red control in
# docs/evidence/T877_CHECK_C3_FULL_CONTROLS.txt points this target at a
# temp copy with one broken label and shows the non-zero exit naming it.
RECORDS_FULL_DIR ?= docs/evidence/records-full
check-c3-full:
	$(PYTHON) tools/check_c3.py --records-dir $(RECORDS_FULL_DIR)

# T871: one C4 verdict line per sheet over every base record and every
# .label.json sibling. Exits non-zero when a sheet repeats a party code
# or a position. The default directory is the committed records tree
# (docs/evidence/records), not a machine-local bench path. The committed
# SENT3-19 label was corrected, so make check-c4 is green on the
# committed tree and is wired into make test beside check-c3.
check-c4:
	$(PYTHON) tools/check_c4.py $(if $(RECORDS_DIR),--records-dir $(RECORDS_DIR))

# T874: byte-for-byte guard on the two record trees. Compares every
# shared filename in docs/evidence/records and docs/evidence/records-full,
# prints one line per file plus a SUMMARY line, treats LABELS.md as the
# single named records-only file, and exits non-zero when a shared file
# differs or a file appears in only one tree without being whitelisted.
# RECORDS_DIR and RECORDS_FULL_DIR override the defaults.
RECORDS_FULL_DIR ?=
check-trees:
	$(PYTHON) tools/check_trees.py $(if $(RECORDS_DIR),--records-dir $(RECORDS_DIR)) $(if $(RECORDS_FULL_DIR),--records-full-dir $(RECORDS_FULL_DIR))

# T878: the T862 pin check. Hashes the 31 synced evidence files pinned in
# docs/evidence/T862_SHA_MANIFEST.md in both records trees and exits
# non-zero on any stale pin. Runs from the repo root, so a stale pin
# fails make test instead of shipping silently.
check-sync:
	tools/check_sync_hashes.sh

score:
	$(PYTHON) -m ec8abench.cli score

verify:
	$(PYTHON) -m ec8abench.cli verify

# docs/SCORES.md is generated: `make scores` rewrites it, `make check-scores`
# proves the committed table still matches the fixtures and the published hash.
# T875: check-scores is wired into `make test` (last, after check-trees) so a
# stale table fails the suite. The two controls are distinct assertions in
# tools/gen_scores.py --check: (a) a hand edit to one per-sheet number in
# docs/SCORES.md is caught by the byte-identical regenerated-document
# assertion (FAIL "docs/SCORES.md does not match the generator", with a diff
# naming the sheet row, exit 1); (b) a change to the published gold bytes
# without the table moving is caught by the published-constant hash
# assertions (FAIL "sentinel3 gold sha256 ... != published ...", and for the
# synthetic fixtures "aggregate sha256 ... != published ...", exit 1) even
# though the regenerated table text may be unchanged.
scores:
	$(PYTHON) tools/gen_scores.py --write

check-scores:
	$(PYTHON) tools/gen_scores.py --check

wheel:
	$(PYTHON) -m build --wheel --sdist

clean:
	rm -rf build dist *.egg-info report.json
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
