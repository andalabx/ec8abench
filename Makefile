PYTHON ?= python3

.PHONY: test score verify wheel clean scores check-scores check-c3 check-c4

test:
	$(PYTHON) -m unittest discover -s tests -v
	$(MAKE) check-c3
	$(MAKE) check-c4

# T844: one C3 verdict per sentinel3 file. Iterates the 20 base records
# and every .label.json sibling, prints one line per file, and exits
# non-zero when a canonical artifact (a label sibling, or a base record
# that passes C3 itself) fails C3 or is stale against its base record.
# RECORDS_DIR overrides the default in-repo records directory
# (docs/evidence/records-full); EC8ABENCH_RECORDS_DIR also overrides it.
RECORDS_DIR ?=
check-c3:
	$(PYTHON) tools/check_c3.py $(if $(RECORDS_DIR),--records-dir $(RECORDS_DIR))

# T871: one C4 verdict line per sheet over every base record and every
# .label.json sibling. Exits non-zero when a sheet repeats a party code
# or a position. The default directory is the committed records tree
# (docs/evidence/records), not a machine-local bench path. The committed
# SENT3-19 label was corrected, so make check-c4 is green on the
# committed tree and is wired into make test beside check-c3.
check-c4:
	$(PYTHON) tools/check_c4.py $(if $(RECORDS_DIR),--records-dir $(RECORDS_DIR))

score:
	$(PYTHON) -m ec8abench.cli score

verify:
	$(PYTHON) -m ec8abench.cli verify

# docs/SCORES.md is generated: `make scores` rewrites it, `make check-scores`
# proves the committed table still matches the fixtures and the published hash.
scores:
	$(PYTHON) tools/gen_scores.py --write

check-scores:
	$(PYTHON) tools/gen_scores.py --check

wheel:
	$(PYTHON) -m build --wheel --sdist

clean:
	rm -rf build dist *.egg-info report.json
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
