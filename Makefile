install:
	pip install -e ".[dev]"

ingest:
	python -m settlement_ledger.ingest

dbt:
	cd dbt_project && dbt build --profiles-dir .

run:
	dagster dev -m settlement_ledger.dagster_defs.definitions

test:
	pytest

lint:
	ruff check src tests
