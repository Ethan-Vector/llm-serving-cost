PYTHON ?= python3
VENV ?= .venv
PIP := $(VENV)/bin/pip
PYTEST := $(VENV)/bin/pytest
RUFF := $(VENV)/bin/ruff
BLACK := $(VENV)/bin/black

install:
	$(PYTHON) -m venv $(VENV)
	$(PIP) install --upgrade pip
	$(PIP) install -e .[dev]

run:
	$(VENV)/bin/python -m llm_cost_guardrails.cli serve --host 127.0.0.1 --port 8080

test:
	$(PYTEST) -q

lint:
	$(RUFF) check src tests
	$(BLACK) --check src tests

format:
	$(RUFF) check --fix src tests
	$(BLACK) src tests

clean:
	rm -rf .pytest_cache .ruff_cache build dist *.egg-info

package:
	bash scripts/package.sh
