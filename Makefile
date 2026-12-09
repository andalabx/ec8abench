PYTHON ?= python3

.PHONY: test score verify wheel clean scores check-scores

test:
	$(PYTHON) -m unittest discover -s tests -v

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
