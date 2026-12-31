---
name: assess-customer-environment
description: Use when assessing a customer environment before a pilot.
---

# Assess customer environment

Trace one request from operator to data owner. Record network, identity, residency and change-window constraints. Identify an approved fallback for each blocked dependency.

Consult the [repository guide](../../../docs/reference/customer-readiness-checklist.md). Label simulated evidence and leave unavailable observations unknown.

## Output

Dependency, owner, observed constraint, test, fallback and decision date.

## Example

**Prompt** — The CRM export is delayed. What can we pilot?

Use a synthetic export until the data owner verifies freshness.

## Done when

- [ ] Each unknown has a test and an owner.
