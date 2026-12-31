---
name: conduct-architecture-review
description: Use when challenging an existing architecture before technical sign-off.
---

# Conduct architecture review

Trace a normal request, a denial and an outage. Check bottlenecks and who can reverse each write. Ask what evidence would invalidate the preferred design.

Consult the [repository guide](../../../docs/reference/architecture-review-checklist.md). Label simulated evidence and leave unavailable observations unknown.

## Output

Assumption, failure mode, consequence, evidence, objection and action owner.

## Example

**Prompt** — Can we cache membership for a day?

Require a revocation objective and test stale permission handling first.

## Done when

- [ ] Each critical concern has a disposition and a verification step.
