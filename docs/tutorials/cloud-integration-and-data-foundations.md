# Cloud, integration, and data foundations

A practice path for the non-AI skills FDEs rely on. Choose one cloud and one
secondary language to go deep; the rest is orientation. Skill depth depends on
the target employer.

## 1. Data and SQL

- **Learn:** joins, CTEs, window functions, indexing, query plans, schema
  design in PostgreSQL or similar; ETL versus ELT.
- **Practice:** load a synthetic customer dataset, write queries that answer
  three business questions, and add an index justified by a query plan.
- **Evidence:** a repository with schema, queries, and a short explanation.

## 2. APIs and integration

- **Learn:** REST, pagination, rate limits, retries with backoff, idempotency,
  webhooks; GraphQL basics.
- **Practice:** build a connector between two sample systems with error
  handling and contract tests.
- **Evidence:** a tested connector and a note on failure modes.

## 3. Authentication and authorization

- **Learn:** OAuth 2.0 authorization code flow, JWT validation, API keys versus
  delegated access, role- and attribute-based access.
- **Practice:** protect your connector with token validation and per-tenant
  authorization checks.
- **Evidence:** tests showing one tenant cannot read another's data.

## 4. Cloud and containers

- **Learn:** compute, storage, networking, IAM on one cloud; Docker image
  practices; Kubernetes concepts at a high level.
- **Practice:** containerize the connector and deploy it with least-privilege
  credentials.
- **Evidence:** reproducible deployment instructions.

## 5. Infrastructure as code and operations

- **Learn:** Terraform or a cloud-native IaC tool; logs, metrics, alerts.
- **Practice:** define the deployment as code, add a dashboard and one alert.
- **Evidence:** a teardown-and-recreate run and a short runbook.

## Checkpoint

Combine the pieces into a small customer scenario and follow
[Move a prototype to production](../how-to-guides/move-a-prototype-to-production.md).
