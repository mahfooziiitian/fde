# Enterprise integration example

The runnable integration is the support desk in [`lab/`](../../lab/):

- `lab/connector.py` imports a paginated feed with overlap, retries and a resume cursor.
- `lab/worker.py` delivers accepted changes idempotently to a separate store.
- `lab/service.py` enforces tenant membership on every lookup.

Tests are in [`tests/unit/test_connector.py`](../../tests/unit/test_connector.py).
Follow the [enterprise integration tutorial](../../docs/tutorials/enterprise-system-integration.md)
and the [API contracts](../../docs/reference/api-contracts.md).

Run `make connector-demo` for a loopback HTTP rehearsal. Expect two pages,
four current tickets and five accepted changes. The completed cursor skips a second run.
