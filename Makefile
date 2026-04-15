.PHONY: install install-dev run test lint format

install:
	pip install -r requirements.txt

install-dev:
	pip install -r requirements.txt -r requirements-dev.txt

run:
	python api.py

test:
	pytest

lint:
	ruff check .

format:
	black .

