.DEFAULT_GOAL := help
SHELL := /bin/bash
.SHELLFLAGS := -eu -o pipefail -c
MAKEFLAGS += --no-print-directory

UV ?= uv
DOCS_PORT ?= 8001
LAB_PORT ?= 18080
LAB_URL = http://127.0.0.1:$(LAB_PORT)
NPM ?= $(if $(shell command -v npm),npm,$(UV) tool run --from nodejs-wheel npm)
COMPOSE ?= docker compose -f lab/compose.yaml
export LAB_PORT
LAB_RUN = $(UV) run --locked --group lab

.PHONY: help install hooks test lint format check ci clean
.PHONY: docs-serve docs-build
.PHONY: lab-install lab-build lab-test lab-serve lab-up lab-down lab-logs lab-ps lab-smoke lab-outage

help: ## List available commands
	@awk 'BEGIN { print "Usage: make <target>" } /^## / { print "\n" substr($$0, 4) } /^[a-zA-Z0-9_-]+:.*## / { split($$0, a, "## "); sub(/:.*/, "", $$0); printf "  %-16s %s\n", $$0, a[2] }' Makefile

## Development
install: ## Sync Python dependencies from uv.lock
	$(UV) sync --locked

hooks: install ## Install the pre-commit git hooks
	$(UV) run --locked pre-commit install

test: ## Run API and data tests (PYTEST_ARGS="-q" for quiet output)
	$(LAB_RUN) python -m pytest $(PYTEST_ARGS)

lint: ## Lint and check formatting
	$(UV) run --locked ruff check .
	$(UV) run --locked ruff format --check .

format: ## Apply ruff fixes and formatting
	$(UV) run --locked ruff check --fix .
	$(UV) run --locked ruff format .

check: lint test lab-test docs-build lab-build ## Lint, test, and build the docs and UI

ci: install check ## Run what CI runs: sync, then every check

clean: ## Remove build output and caches
	rm -rf site lab/dist .pytest_cache .ruff_cache .mypy_cache
	find . -name __pycache__ -type d -not -path './.venv/*' -not -path './lab/node_modules/*' -prune -exec rm -rf {} +

## Documentation
docs-serve: ## Preview the documentation with live reload
	$(UV) run --locked zensical serve --dev-addr 127.0.0.1:$(DOCS_PORT)

docs-build: ## Build the documentation from scratch
	$(UV) run --locked zensical build --clean

## Native support desk
lab-install: lab/node_modules/.fde-installed ## Install Python and JavaScript lab dependencies
	$(UV) sync --locked --group lab

lab-build: lab/node_modules/.fde-installed ## Type-check and bundle the React UI
	$(NPM) --prefix lab run build

lab/node_modules/.fde-installed: lab/package.json lab/package-lock.json
	$(NPM) --prefix lab ci
	@touch $@

lab-test: lab/node_modules/.fde-installed ## Run the React UI tests
	$(NPM) --prefix lab test

lab-serve: lab-build ## Run the local desk at http://127.0.0.1:18080 (LAB_PORT)
	$(LAB_RUN) uvicorn lab.service:app --reload --reload-dir lab --port $(LAB_PORT)

## Docker Compose
lab-up: ## Build and start the desk at http://127.0.0.1:18080
	$(COMPOSE) up --build --wait

lab-down: ## Stop and remove the desk containers
	$(COMPOSE) down

lab-logs: ## Follow desk logs
	$(COMPOSE) logs --follow desk

lab-ps: ## Show desk container status
	$(COMPOSE) ps

lab-smoke: ## Verify the running desk returns the expected citation
	@curl -fsS -H 'Authorization: Bearer north-demo' $(LAB_URL)/tickets/101 | grep -F 'N-7'

lab-outage: ## Restart the desk with the knowledge outage drill enabled
	LAB_OUTAGE=1 $(COMPOSE) up --build --wait --force-recreate
