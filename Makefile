.PHONY: help sync lint format typecheck test build docs docs-serve clean clean-build clean-pyc check
.DEFAULT_GOAL := help

UV ?= uv
UV_SYNC_FLAGS ?= --locked
UV_SYNC_GROUPS ?= --group dev --group docs
UV_RUN_FLAGS ?= --locked
UV_RUN_DEV := $(UV) run $(UV_RUN_FLAGS) --group dev
UV_RUN_DOCS := $(UV) run $(UV_RUN_FLAGS) --group docs

help: ## Show available targets.
	@grep -E '^[a-zA-Z_-]+:.*?##' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "%-18s %s\n", $$1, $$2}'

sync: ## Install project + development dependencies using uv.
	$(UV) sync $(UV_SYNC_FLAGS) $(UV_SYNC_GROUPS)

lint: ## Run static analysis checks.
	$(UV_RUN_DEV) ruff check . --fix

format: ## Format source files in-place.
	$(UV_RUN_DEV) ruff format .

typecheck: ## Run static type checking with mypy.
	$(UV_RUN_DEV) mypy face_recognition

test: ## Run the test suite.
	$(UV_RUN_DEV) pytest

check: lint typecheck test ## Run the full quality gate.

build: ## Build source and wheel distributions.
	$(UV) build

docs: ## Build the MkDocs documentation site.
	$(UV_RUN_DOCS) mkdocs build

docs-serve: ## Serve documentation with live reload.
	$(UV_RUN_DOCS) mkdocs serve -a 127.0.0.1:8000

clean: clean-build clean-pyc ## Remove build and Python artifacts.

clean-build: ## Remove build artifacts.
	rm -rf build dist .eggs *.egg-info

clean-pyc: ## Remove Python compiled files.
	find . -name '__pycache__' -prune -exec rm -rf {} + -o -name '*.py[co]' -delete
