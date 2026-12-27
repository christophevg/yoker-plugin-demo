.DEFAULT_GOAL := help

# Standalone fallback: only when the shared utility include below is absent
# (its sectioned help owns the `help` target then).
ifeq ($(wildcard $(HOME)/.yoker/Makefile),)
help: ## Show available targets
	@awk 'BEGIN {FS = ":.*?## "} /^[a-zA-Z_-]+:.*?## / {printf "  %-18s %s\n", $$1, $$2}' $(firstword $(MAKEFILE_LIST))
endif

-include ~/.yoker/Makefile

.PHONY: env-dev env-run test format lint typecheck check build pre-publish publish clean help

## Environment

env-dev: ## Install all dependencies (dev group incl. local yoker-core link)
	uv sync --all-extras --group dev

env-run: ## Install runtime dependencies only
	uv sync --no-dev --no-group dev

## Testing

test: ## Run tests
	uv run pytest tests

test-cov: ## Run tests with coverage
	uv run pytest tests --cov=yoker_plugin_demo --cov-report=term-missing

## Code quality

format: ## Format code and fix linting issues
	uv run ruff format yoker_plugin_demo tests
	uv run ruff check --fix yoker_plugin_demo tests

lint: ## Check code for linting issues
	uv run ruff check yoker_plugin_demo tests

typecheck: ## Run type checking
	uv run mypy yoker_plugin_demo tests

check: lint typecheck test ## Run all quality checks

## Build & publish

build: ## Build distribution packages
	uv build

pre-publish: ## Pre-publication checks
	uv run twine check dist/*

publish: build pre-publish ## Publish to PyPI (owner-gated)
	uv publish

clean: ## Remove build artifacts
	rm -rf dist/ build/ *.egg-info .pytest_cache .coverage .mypy_cache .ruff_cache
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
