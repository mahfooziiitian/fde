# API contracts

The support desk HTTP interface and its optional signed-identity mode.
Settings are in [Configuration](configuration.md); tables are in the
[data dictionary](data-dictionary.md).

## HTTP contract

| --- | --- |
| /tickets/{ticket} | Positive signed 64-bit ID. Send a bearer token. Returns topic, optional citation, draft and review_required. |
| /ready | 200 when the UI bundle and knowledge source are available. Simulated outages return 503. |
| /metrics | Per-process lookup counts keyed by HTTP status. Counters reset on restart. |
| /openapi.json | Generated OpenAPI schema |
| /docs | Interactive FastAPI documentation |

The public demo identities are north-demo and south-demo. A missing or
invalid identity returns 401. Unassigned signed users receive 403.
Inaccessible tickets and missing CRM membership both return 404. Invalid
IDs return 422. An accessible ticket during a simulated outage returns 503.
A missing article returns 200 with a null citation and manual review.
Match the X-Request-ID header to the lookup log for elapsed milliseconds.

## Optional signed identity exercise

issuer and audience strings, a public_key containing an RSA public key in
PEM format, and a readers object mapping subject IDs to north or south.
Use only a trusted test issuer and synthetic memberships. The API checks
RS256, issuer, audience, expiry and subject. Removing a subject takes effect
on the next lookup. The browser selector only supplies demo identities and
will receive 401 in signed mode. Use an API client for that exercise.
Run `make test PYTEST_ARGS="-k identity_lifecycle --no-cov"` to see the
fixture without setting up an identity provider.
