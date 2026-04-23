.PHONY: install-hooks test lint format check

install-hooks:
	git config core.hooksPath .githooks
	chmod +x .githooks/pre-commit
	@echo "Git hooks installed."

test:
	venv/bin/pytest

lint:
	venv/bin/ruff check .

format:
	venv/bin/ruff format .

check: lint test
