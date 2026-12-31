# Forward Deployed Engineer

Skills, learning roadmaps, proof-of-concepts, and demos for the Forward Deployed Engineer role.

## Documentation

Run `make docs-serve` at <http://127.0.0.1:8001>. To change the port, use
`make docs-serve DOCS_PORT=9000`. Build it with
`uv run zensical build --clean`.

## Support desk lab

Follow the [capstone](docs/tutorials/end-to-end-customer-engagement.md) or run
`docker compose -f lab/compose.yaml up --build --wait` and open
<http://127.0.0.1:18080>. Stop with `docker compose -f lab/compose.yaml down`.
Use synthetic data only. Demo identities are public. Run `make test` for API and data checks.

## Repository layout

| Path | Contents |
| --- | --- |
| `docs/` | Documentation site (Diátaxis: tutorials, how-to guides, reference, explanation) |
| `lab/` | Synthetic support desk: FastAPI service, React UI, Docker Compose |
| `tests/` | `unit/`, `integration/` (API) and `e2e/` (live HTTP) tests |
| `examples/` | Small runnable samples: `rag/`, `enterprise-integration/`, `agent-evaluation/` |
| `evaluations/` | Labeled evaluation datasets |
| `infrastructure/` | CloudFormation for the optional evaluation job |
| `.agents/skills/` | Portable agent skills for discovery, roadmaps, PoCs, demos, and placement |

See [CONTRIBUTING.md](CONTRIBUTING.md) before making changes. This is personal
work; all rights are reserved (see [LICENSE](LICENSE)).

## Verify a change

Use Bash, GNU Make, uv and Python 3.11+. The Makefile uses npm from PATH
or downloads a pinned fallback. CI uses Node 24.

| Command | Scope |
| --- | --- |
| `make check` | Ruff, mypy, Biome, Python and UI coverage, docs and UI builds |
| `make ci` | All local checks plus CloudFormation lint, Docker, Chromium and outage recovery on port 18081 |
| `make evaluate` | Seven offline manufacturing retrieval cases |
| `make lab-serve` | Native support desk with a development server |
| `make test-e2e` | HTTP end-to-end tests against a running desk (`E2E_URL`) |
| `make lab-up` and `make lab-down` | Start and stop the Compose lab |

See the [configuration reference](docs/reference/configuration.md),
[troubleshooting guide](docs/how-to-guides/troubleshoot-development-environment.md) and
[evaluation harness tutorial](docs/tutorials/build-ai-evaluation-harness.md).

## Practice an FDE engagement

Start with the [customer simulation](docs/tutorials/customer-engagement-simulation.md)
and [assisted support pilot](docs/tutorials/guided-support-pilot.md).

- `make connector-demo` imports overlapping pages from a temporary HTTP service.
- `make vector-demo` runs five pgvector cases with synthetic concept vectors.
- With `make lab-up` running, use `make mcp-demo` to exercise the scoped lookup
  and `make pilot-demo` to record synthetic review outcomes. Stop with `make lab-down`.
- For an optional private cloud rehearsal see the
  [Fargate guide](docs/how-to-guides/deploy-private-desk.md).
