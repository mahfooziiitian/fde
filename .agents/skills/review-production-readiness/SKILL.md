---
name: review-production-readiness
description: Use when reviewing release evidence for a go or hold decision.
---

# Review production readiness

Classify each gate as pass, fail or unknown. Check tenant separation, operator fallback and restore evidence in the target environment.

Consult the [repository guide](../../../docs/reference/production-readiness-checklist.md). Label simulated evidence and leave unavailable observations unknown.

## Output

Version, environment, gate, evidence, owner, decision and review date.

## Example

**Prompt** — Can a passing local demo be released?

Hold a customer rollout until identity and operational approvals are evidenced.

## Done when

- [ ] Unknown critical gates block release.
