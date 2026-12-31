---
name: plan-production-rollout
description: Use when planning a staged release and rollback rehearsal.
---

# Plan production rollout

Name the pilot cohort, preflight checks and rollback owner. Sequence release stages around customer change windows. Separate deployment from approval to expand.

Consult the [repository guide](../../../docs/tutorials/deploy-production-agent.md). Label simulated evidence and leave unavailable observations unknown.

## Output

Version, cohort, gates, observation window, revert command and owner.

## Example

**Prompt** — Should we expand after a clean smoke test?

Hold until the reviewer checks reopen rates and rehearses recovery.

## Done when

- [ ] Every stage has a stop condition and a tested or explicitly untested recovery step.
