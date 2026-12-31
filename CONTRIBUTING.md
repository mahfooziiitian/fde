# Contributing

- Install with `make install`; run `make check` before opening a pull request
  (tests, docs build, and UI build). `make help` lists all commands.
- Place documentation by reader need using the Diátaxis sections in `docs/`
  (`tutorials`, `how-to-guides`, `reference`, `explanation`), and add each page
  to `mkdocs.yml` and its section index.
- Use synthetic or approved data only. Do not commit secrets or customer data.
- Mark unverified claims, and do not invent certifications or resource links.
- Reusable agent workflows live in `.agents/skills/<name>/SKILL.md`.

Use `make format` before `make check`. Run `make ci` for the release checks.
The CI stack uses its own Compose project and CI_PORT (default 18081).
The docs workflow separately checks links. Python line coverage and React
line coverage each have an 85% minimum. For an intentionally narrow Python
debugging run, use `make test PYTEST_ARGS="-k guidance --no-cov"`.
Record user-visible changes in CHANGELOG.md and follow the
[release procedure](docs/how-to-guides/operate-the-lab.md).
