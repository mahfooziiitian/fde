# Copilot instructions

## Repository shape and architecture

- This repository combines Forward Deployed Engineer learning material, portable agent skills, runnable examples, and a synthetic support-desk lab.
- `docs/` is the Zensical site and follows Diataxis: tutorials, how-to guides, reference, and explanation. The navigation is maintained in `mkdocs.yml`; each section also has an index.
- `.agents/skills/<name>/SKILL.md` contains portable, product-neutral Agent Skills. Keep each skill's workflow reusable across supported agents; invoke one when its stated use fits the task.
- `lab/` is a FastAPI service and React UI used for hands-on exercises. `service.py` owns HTTP behavior, identity-to-region resolution, and the SQLite snapshot seeded from `events.csv`; `connector.py` imports paged feeds; `worker.py` delivers changes from the outbox to an idempotent inbox; `assistant.py` constrains optional local-model decisions to citing the supplied article or deferring. `evaluation.py` and `outcomes.py` support the separate offline benchmark and pilot metrics.
- The desk is a read-only training example: identity determines the region on the server, and ticket, CRM membership, and article access must remain region-scoped. It returns approved guidance for human review and never sends customer replies. Use synthetic or explicitly approved data only; never commit customer data or secrets.
- `examples/` contains runnable focused integrations and retrieval/evaluation samples; `evaluations/` holds their labeled cases. `infrastructure/` contains optional CloudFormation templates.

## FDE capability context

When working on FDE learning material or workflows, balance customer-facing skills—discovery, active listening, problem framing, scope and expectation setting, stakeholder management, adoption, and handoff—with technical skills—software engineering, data and integrations, system design, AI and evaluation when relevant, and cloud, security, and operations. Tie both sides to observable outcomes and artifacts; do not treat a list of tools as evidence of competency. Use [`fde-ai-architect-skills.md`](../docs/reference/fde-ai-architect-skills.md) for the competency map and [`fde-competency-matrix.md`](../docs/reference/fde-competency-matrix.md) for the practice sequence.

## Build, test, and lint

Use Bash, GNU Make, `uv`, and Python 3.11+. The Makefile uses npm from `PATH` or a pinned fallback.

| Command | Purpose |
| --- | --- |
| `make install` | Sync locked Python dependencies |
| `make check` | Run Ruff, mypy, Biome, Python/UI tests with coverage, and docs/UI builds |
| `make ci` | Run the full release gate, including CloudFormation lint, Docker/browser checks, and outage recovery; requires Docker |
| `make test` | Run Python API and data tests |
| `make lab-test` | Run the React/Vitest tests |
| `make lint` / `make format` | Check or apply Python and UI lint/formatting |
| `make docs-build` / `make lab-build` | Build the documentation site or type-check and bundle the UI |
| `make evaluate` | Run the offline retrieval benchmark |

Run one Python test with:

```bash
make test PYTEST_ARGS="tests/unit/test_connector.py::test_cursor_cycle --no-cov"
```

Run one UI test with:

```bash
npm --prefix lab test -- app.test.tsx -t "shows the server error detail"
```

For live HTTP end-to-end tests, start the desk with `make lab-up` first, then run `make test-e2e` (or set `E2E_URL` to the running desk URL).

## Repository-specific conventions

- For documentation changes, choose the Diataxis category by reader need, add the page to the relevant `mkdocs.yml` navigation and section index, and follow the existing page style. See `CONTRIBUTING.md`.
- Keep agent skills under `.agents/skills/<name>/SKILL.md`; preserve the portable skill format and avoid tying reusable workflow guidance to one agent product.
- Keep examples, fixtures, and evaluation data synthetic. Mark unverified claims, and do not invent certifications or resource links.
- API authorization must derive region from the caller's identity, never from a caller-supplied region. Preserve the indistinguishable denial of missing, cross-region, or non-member tickets.
- Maintain the desk's human-review boundary: missing or uncertain evidence must defer to manual review; no reply-sending behavior belongs in the training flow.
- Python checks use Ruff with a 100-character line length and strict mypy for `lab/*.py` and `examples/*/*.py`. UI checks use Biome and Vitest from `lab/`.
