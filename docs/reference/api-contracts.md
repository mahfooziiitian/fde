# API contracts

The support desk HTTP interface and its optional signed-identity mode.
Settings are in [Configuration](configuration.md); tables are in the
[data dictionary](data-dictionary.md).

## Endpoints

| Method and path | Auth | Result |
| --- | --- | --- |
| `GET /tickets/{ticket}` | Bearer token | Guidance for a ticket. `ticket` is a positive signed 64-bit integer. |
| `POST /tickets/{ticket}/assist` | Bearer token | JSON question of 1–500 characters. Returns route, citation, approved draft, elapsed_ms and review_required. |
| `PUT /tickets/{ticket}/outcome` | Bearer token | Replace this case’s synthetic status, seconds and cost_cents. A completed case requires a citation. |
| `GET /pilot` | Bearer token | Regional eligible cases, recorded decisions, mean seconds and total cost per assisted completion. |
| `GET /ready` | None | `{"ready": true}` when the UI bundle and knowledge source are available, otherwise 503. |
| `GET /metrics` | None | Per-process counts of ticket lookups keyed by HTTP status. Counters reset on restart. |
| `GET /` and `GET /app.js` | None | The browser form and its bundle. |
| `GET /openapi.json`, `GET /docs` | None | Generated OpenAPI schema and interactive documentation. |

Every response carries an `X-Request-ID` header. Ticket lookups write a JSON
log line with the same `request_id`, the status and `elapsed_ms`.

## Guidance response

`GET /tickets/{ticket}` returns 200 with:

| Field | Type | Meaning |
| --- | --- | --- |
| `topic` | string | Normalized ticket topic |
| `citation` | string or null | Approved article ID for the caller's region, null if none |
| `draft` | string | Approved wording, or `Manual review` when there is no article |
| `review_required` | boolean | Always true. The desk never sends replies. |

```bash
curl -H 'Authorization: Bearer north-demo' http://127.0.0.1:18080/tickets/101
# {"topic":"refund","citation":"N-7","draft":"Ask for the receipt before review.","review_required":true}
curl -H 'Authorization: Bearer north-demo' http://127.0.0.1:18080/tickets/102
# {"topic":"chargeback","citation":null,"draft":"Manual review","review_required":true}
```

## Status codes for `/tickets/{ticket}`

| Status | When |
| --- | --- |
| 200 | Accessible ticket. A missing article still returns 200 with a null citation and manual review. |
| 401 | Missing header (`Not authenticated`), unknown demo identity, or invalid signed token. |
| 403 | Signed mode only: the subject is not mapped to a region. |
| 404 | Ticket not found, in another region, or without CRM membership. The cases are indistinguishable. |
| 422 | `ticket` is not a positive integer within range. |
| 503 | Simulated knowledge outage (`LAB_OUTAGE=1`), or unavailable identity configuration in signed mode. |

## Identities

The public demo identities are `north-demo` and `south-demo`. They are fixtures,
not credentials, and they map to the `north` and `south` regions. Access is
always decided on the server from the token, never from a caller-supplied
region.

## Optional signed identity exercise

Set `LAB_IDENTITY_FILE` to a local JSON file outside the repository. Supply
issuer and audience strings, a public_key containing an RSA public key in
PEM format, and a readers object mapping subject IDs to north or south.
Use only a trusted test issuer and synthetic memberships. The API checks
RS256, issuer, audience, expiry and subject. Removing a subject takes effect
on the next lookup. The browser selector only supplies demo identities and
will receive 401 in signed mode. Use an API client for that exercise.
Run `make test PYTEST_ARGS="-k identity_lifecycle --no-cov"` to see the
fixture without setting up an identity provider.
