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
| `tests/` | API and data tests for the lab |
| `.agents/skills/` | Portable agent skills for discovery, roadmaps, PoCs, demos, and placement |

See [CONTRIBUTING.md](CONTRIBUTING.md) before making changes. No license has
been chosen yet; add a `LICENSE` file before accepting outside contributions.
