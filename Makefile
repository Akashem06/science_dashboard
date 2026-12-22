.PHONY: dev build clean install check test

# Point Quarto at the Python that has jupyter installed.
# Run `make check` to confirm, then adjust if your Python path differs.
QUARTO_PYTHON ?= python

# Start live-reload dev server at http://localhost:4567
dev:
	QUARTO_PYTHON=$(QUARTO_PYTHON) quarto preview

# Full render + generate projects.json
build:
	QUARTO_PYTHON=$(QUARTO_PYTHON) quarto render
	python scripts/gen_projects_json.py

# Remove build output
clean:
	rm -rf _site .quarto

# Run unit tests
test:
	python -m pytest -q tests

# Install Python dependencies
install:
	pip install -r requirements.txt

# Check Quarto and Python are present
check:
	@quarto --version
	@python --version
	@python -c "import yaml, numpy, pandas, matplotlib, scipy, jupyter; print('Python deps OK')"
