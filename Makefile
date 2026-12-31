.DEFAULT_GOAL := help
SHELL := /bin/bash
.SHELLFLAGS := -eu -o pipefail -c
MAKEFLAGS += --no-print-directory

UV ?= uv
DOCS_PORT ?= 8001
LAB_PORT ?= 18080
LAB_URL = http://127.0.0.1:$(LAB_PORT)
NPM ?= $(if $(shell command -v npm),npm,$(UV) tool run --from nodejs-wheel==24.19.0 npm)
COMPOSE ?= docker compose -f lab/compose.yaml
export LAB_PORT LAB_URL
CI_PORT ?= 18081
LAB_RUN = $(UV) run --locked --group lab

.PHONY: help install hooks test test-e2e lint format check ci clean evaluate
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
	$(LAB_RUN) python -m pytest --cov --cov-fail-under=85 --cov-report=term-missing $(PYTEST_ARGS)

test-e2e: ## Run HTTP end-to-end tests against a running desk (uses LAB_PORT)
	E2E_URL=$(or $(E2E_URL),$(LAB_URL)) $(LAB_RUN) python -m pytest tests/e2e --no-cov $(PYTEST_ARGS)

lint: lab/node_modules/.fde-installed ## Lint and check formatting
	$(UV) run --locked ruff check .
	$(UV) run --locked ruff format --check .
	$(LAB_RUN) mypy --strict lab/*.py examples/*/*.py
	$(NPM) --prefix lab run lint

format: lab/node_modules/.fde-installed ## Apply Python and frontend formatting
	$(UV) run --locked ruff check --fix .
	$(UV) run --locked ruff format .
	$(NPM) --prefix lab run format

check: lint test lab-test docs-build lab-build ## Lint, test, and build the docs and UI

.NOTPARALLEL: ci check
ci: check connector-demo vector-demo ## Run checks plus isolated Docker, browser and recovery tests
	$(UV) tool run --from cfn-lint==1.64.0 cfn-lint infrastructure/*.yaml
	$(NPM) --prefix lab run chromium
	@export COMPOSE_PROJECT_NAME=fde-ci-$$$$ LAB_PORT=$(CI_PORT) LAB_OUTAGE=0; \
	trap '$(COMPOSE) down' EXIT; \
	$(MAKE) LAB_PORT=$(CI_PORT) E2E_URL=http://127.0.0.1:$(CI_PORT) lab-up lab-smoke test-e2e mcp-demo pilot-demo; \
	LAB_URL=http://127.0.0.1:$(CI_PORT) $(NPM) --prefix lab run browser; \
	$(MAKE) LAB_PORT=$(CI_PORT) lab-outage; \
	test "$$(curl -sS -o /dev/null -w '%{http_code}' -H 'Authorization: Bearer north-demo' http://127.0.0.1:$(CI_PORT)/tickets/101)" = 503; \
	$(MAKE) LAB_PORT=$(CI_PORT) E2E_URL=http://127.0.0.1:$(CI_PORT) lab-up lab-smoke test-e2e

clean: ## Remove build output and caches
	rm -rf site lab/dist .pytest_cache .ruff_cache .mypy_cache .coverage htmlcov lab/coverage lab/test-results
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
	@curl -fsS $(LAB_URL)/ready
	@curl -fsS -H 'Authorization: Bearer north-demo' $(LAB_URL)/tickets/101 | grep -F 'N-7'
	@curl -fsS -H 'Authorization: Bearer south-demo' $(LAB_URL)/tickets/101 | grep -F 'S-2'

lab-outage: ## Restart the desk with the knowledge outage drill enabled
	LAB_OUTAGE=1 $(COMPOSE) up --build -d --force-recreate
	@curl -fsS --retry-all-errors --retry 10 --retry-connrefused --retry-delay 1 $(LAB_URL)/ -o /dev/null

## Evaluation
evaluate: ## Run the offline manufacturing benchmark
	$(UV) run --locked python -m lab.evaluation

.PHONY: mcp-demo pilot-demo
mcp-demo: ## Verify the read-only MCP tool against a running desk
	$(LAB_RUN) python examples/mcp-server/client.py

pilot-demo: ## Record synthetic review outcomes on the running desk
	$(LAB_RUN) python examples/customer-analytics/pilot.py

.PHONY: vector-demo connector-demo
vector-demo: ## Test scoped vector retrieval in an isolated PostgreSQL container
	bash examples/semantic-retrieval/run.sh

connector-demo: ## Import overlapping synthetic helpdesk pages over loopback
	PYTHONPATH=. $(LAB_RUN) python examples/enterprise-integration/import_feed.py
