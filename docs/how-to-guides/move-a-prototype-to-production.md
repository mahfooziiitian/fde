# Move a prototype to production

Use this checklist when a proof of concept has customer interest and must
become a supported system. Adapt it to the customer's environment and policies.

## 1. Confirm readiness

- The success metric and baseline are agreed and measurable.
- A named customer owner accepts the result.
- Data access, retention, and privacy requirements are approved in writing.

## 2. Harden the solution

- Replace hard-coded secrets and credentials with the customer's secret store.
- Enforce authentication and authorization on the server side; apply least
  privilege to every service identity.
- Add input validation, timeouts, retries with limits, and idempotent writes.
- Add tests: unit, integration against realistic fixtures, and (for AI
  features) an evaluation set with regression thresholds.

## 3. Prepare the environment

- Define infrastructure as code so environments are reproducible.
- Plan data migration with a rehearsal, validation counts, and a rollback.
- Add logging, metrics, tracing, and alerts using sanitized telemetry.
- Set cost and rate limits, especially for model calls.

## 4. Release safely

- Use staged rollout (pilot group, then wider) with a feature flag or
  equivalent switch.
- Define go/no-go criteria and a tested rollback procedure.
- Require human approval for consequential automated actions.

## 5. Hand off

- Provide a runbook, architecture diagram, and known limitations.
- Train operators and users; record what they could do unaided.
- Agree on ownership for support, upgrades, and incident response.

See [Responsible agent engineering](responsible-agent-engineering.md) for
AI-specific controls.
