# Enterprise integration: connecting to customer systems

Use this guide when an FDE engagement needs to connect a prototype or pilot to
systems controlled by a customer. Start with the customer's approval and
operating constraints; do not treat a successful synthetic integration as
authorization to connect to a real environment.

The [enterprise integration tutorial](../tutorials/enterprise-system-integration.md)
rehearses the same concepts with synthetic systems. Use the
[customer environment checklist](../reference/customer-readiness-checklist.md)
to record owners, evidence, status, and fallbacks.

## 1. Confirm the workflow and authorization

Before requesting credentials or building a connector, identify:

- the user workflow and the decision the integration should support;
- the customer sponsor, operator, data owner, identity owner, and approver;
- which system owns each required field and who can authorize its use;
- whether the goal needs read access, write access, or both;
- the approved environment, network path, data classification, residency,
  retention, and change window.

Use the minimum permission and data scope needed for the agreed workflow.
Prefer a customer-approved non-production environment and read-only access
first. Do not bypass identity, network, procurement, or change controls to
keep a prototype moving.

## 2. Record dependencies and fallbacks

Create one row for every external dependency. Keep unknowns explicit; an
assumption is not customer approval.

| Dependency | Owner | Observed constraint and evidence date | Test | Approved fallback | Decision date |
| --- | --- | --- | --- | --- | --- |
| Source system and data |  |  |  | Synthetic fixture or manual review |  |
| Identity and authorization |  |  |  | Local fixtures only |  |
| Network route and quotas |  |  |  | Offline replay |  |
| Operations and recovery |  |  |  | Manual handling |  |

A critical unknown blocks the stage that depends on it. Assign an owner and a
test to each unknown; do not silently substitute guessed settings or data.

## 3. Agree on the integration contract

Review the contract with the system owner before connecting:

- source of truth for each field, schema, stable identifiers, versioning, and
  freshness expectations;
- supported authentication and the identity-to-permission mapping;
- pagination, ordering, duplicate delivery, and deletion behavior;
- request limits, timeouts, bounded retries, and which errors are retryable;
- validation, rejected-record handling, replay, and reconciliation;
- logging fields, retention, redaction, and incident ownership;
- any write or external side effect, its approval boundary, idempotency key,
  and rollback.

Keep the human user's authorization separate from the connector's service
identity. Enforce access at the server or integration boundary, not from a
tenant, region, or account value supplied by an untrusted caller.

## 4. Validate in stages

1. **Contract test with synthetic fixtures.** Confirm mappings, validation,
   duplicates, cursor behavior, and error handling without customer records.
2. **Customer-approved sandbox.** Verify the real interface and permissions
   using synthetic or explicitly approved test data. Exercise denial,
   expiration or revocation, throttling, timeout, and schema-change behavior.
3. **Bounded pilot.** Proceed only after named owners approve the route, scope,
   data use, monitoring, recovery, and change window. Start with the smallest
   read-only slice that answers the agreed question.
4. **Writes, if required.** Treat writes as a separate authorization and
   readiness decision. Require an owner, limited scope, duplicate protection,
   auditability, and a rehearsed rollback before enabling them.

Do not promote a mock or fixture result as evidence that the customer
integration works. Label which environment and data produced every result.

## 5. Verify behavior and operation

For each approved test, record expected and observed behavior. At minimum,
verify:

- authorized users can access only their permitted records;
- denied or revoked users cannot read or change data;
- repeated delivery does not create duplicate effects;
- expired credentials, rate limits, timeouts, and upstream errors fail
  explicitly and within bounded time;
- partial pages, invalid records, and changed schemas are visible and
  recoverable;
- operators can correlate a request, identify the owner, and use the approved
  fallback without exposing sensitive data in logs.

Reconcile source and destination counts or versions for the pilot slice.
Define who monitors failures, who can stop the integration, and who owns
replay, repair, and incident communication.

## 6. Make and record the decision

Proceed to the next stage only when required approvals are recorded, critical
unknowns are resolved, the acceptance criteria pass, and an operational owner
accepts the fallback and recovery process. Otherwise, keep the prototype on
synthetic data, narrow the scope, or stop.

The handoff should include the data-flow diagram, integration contract,
permission matrix, test evidence, unresolved risks, fallback, runbook, and
teardown or rollback instructions. For production release criteria, continue
with [Move a prototype to production](move-a-prototype-to-production.md).

## Example: importing a customer ticket feed

Before connecting a helpdesk feed, confirm who owns ticket and account fields,
which records may be used, how service identity is approved, and whether a
customer sandbox exists. Rehearse paging, overlap, retries, and replay with
synthetic records first. In the approved sandbox, validate the agreed schema
and access behavior, then reconcile imported records with the source owner.
If freshness, permissions, or the network route is unresolved, use a
synthetic export or offline replay; do not broaden access to work around the
blocker.
