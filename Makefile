PYTHON ?= python3

.PHONY: test score verify wheel clean

test:
	$(PYTHON) -m unittest discover -s tests -v

score:
	$(PYTHON) -m ec8abench.cli score

verify:
	$(PYTHON) -m ec8abench.cli verify

wheel:
	$(PYTHON) -m build --wheel --sdist

clean:
	rm -rf build dist *.egg-info report.json
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
