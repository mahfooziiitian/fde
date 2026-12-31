# Debug a Python service

Start with the [local desk](end-to-end-customer-engagement.md). A north agent reports that ticket 101 has no guidance. Reproduce a normalization regression and submit a reviewed fix.

1. Run `make test` and save the baseline. In a scratch branch change `lower(trim(:topic))` to `lower(:topic)` in the SQL in `lab/service.py`.
2. Run `uv run --group lab python -m pytest -k guidance -x --pdb`. Inspect `p result` at the failed assertion. Which field contains spaces? Quit with `q`.
3. Restore the original expression. Add a regression case for an uppercase topic with surrounding spaces. Run the suite again and inspect the diff with a peer.
4. Trace the call from authentication through the database join to the response. Explain why a synchronous route suits this small blocking SQLite example. For an async remote connector, set a timeout and bound concurrent requests before load testing.

A reviewer should see the failing observation, smallest corrective change, green test output and an explanation of why trimming at ingestion also fixes replay. Check the locked lab dependencies in `pyproject.toml` before adding a library.

## Background: habits for production Python

- **Reproduce before fixing:** write a failing test that captures the defect,
  then make the smallest change that passes it.
- **Pin and lock dependencies:** `uv.lock` makes installs repeatable; add
  libraries deliberately.
- **Type hints and validation:** validate input at boundaries and keep
  internal functions small and testable.
- **Errors and logging:** raise specific errors, return correct HTTP status
  codes, and log without personal data or secrets.
- **Timeouts, retries and concurrency:** bound outbound calls; use async for
  I/O-heavy remote calls and keep blocking work off the event loop.
- **Review and CI:** every change runs tests automatically and is read by a peer.

Common pitfalls: fixing symptoms in the data instead of the cause, tests that
share state, and swallowing exceptions.

Next, [reconcile the input](sql-and-data-engineering.md).
