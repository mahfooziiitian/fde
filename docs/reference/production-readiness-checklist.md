# Production readiness checklist

Use Pass, Fail or Unknown for each gate. Attach the environment, version, evidence, reviewer and review date. An unknown critical control keeps the release on hold.

| Gate | Owner | Evidence for release | Local lab |
| --- | --- | --- | --- |
| Identity | Identity team | Federated sign-in, revocation, tenant isolation | Demo identities or signed tokens with a local reader map |
| Data | Data owner | Provenance, retention, reconciliation, restore rehearsal | Synthetic snapshot and SQLite replay |
| Workflow | Support lead | Approved citations, abstention and operator acceptance | Five example cases |
| Operations | Service owner | Workflow probe, alert delivery, on-call escalation | CI outage drill and local counters |
| Release | Platform team | Reproducible build, staged rollout and timed rollback | Local container |
| Governance | Designated reviewer | Approved use, data handling and exception record | No customer approval |
| Economics | Sponsor | Budget, measured benefit and stop threshold | Illustrative figures |

The checklist is the lookup form of the
[production guide](../how-to-guides/move-a-prototype-to-production.md): use the
guide for the sequence of work and this page to record gate status. AI-specific
controls are in [Responsible agent engineering](../how-to-guides/responsible-agent-engineering.md).

**Lab disposition** — suitable for local practice with synthetic data. Production release remains blocked. For a real rollout, use the [production guide](../how-to-guides/move-a-prototype-to-production.md) and repeat the review when data sources, permissions or operating scope change.
