.PHONY: install run debug clean lint lint-strict test

PYTHON ?= python3
CONFIG ?= config.json
WHEEL ?= mazegenerator-2.1.0-py3-none-any.whl

install:
	$(PYTHON) -m pip install -r requirements.txt "$(WHEEL)"

run:
	$(PYTHON) pac-man.py "$(CONFIG)"

debug:
	$(PYTHON) -m pdb pac-man.py "$(CONFIG)"

clean:
	$(PYTHON) -c "from pathlib import Path; import shutil; [shutil.rmtree(p) for p in map(Path, ('__pycache__', 'src/__pycache__', 'tests/__pycache__', '.pytest_cache', '.mypy_cache')) if p.is_dir() and not p.is_symlink()]"

lint:
	$(PYTHON) -m flake8 .
	$(PYTHON) -m mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	$(PYTHON) -m flake8 .
	$(PYTHON) -m mypy . --strict

test:
	$(PYTHON) -m pytest tests -v
