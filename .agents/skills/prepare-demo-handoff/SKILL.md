---
name: prepare-demo-handoff
description: Use when preparing a reproducible technical demonstration or handing a prototype or solution to another team or customer.
---

# Prepare a demo and handoff

Make the result understandable, reproducible, and honest about its limits. Fit
the narrative and level of detail to the audience.

## Workflow

1. Identify the audience, their goal, and the outcome the demo should make
   visible.
2. Confirm prerequisites, access, environment setup, and safe sample data.
3. Write a short narrative that connects the problem, the demonstrated
   workflow, and the observed result.
4. Order the steps so the demo can be followed and repeated. Include expected
   outputs and a recovery path for likely failures.
5. Document what is implemented, what is mocked or manual, and what remains
   unverified.
6. Provide handoff instructions for operating, testing, extending, and cleaning
   up the demo or prototype.

## Deliverable

Include only the sections that fit the task:

- Audience and demo objective
- Prerequisites and setup
- Step-by-step runbook with expected results
- Limitations, assumptions, and known failure modes
- Ownership, teardown, and next steps

Never claim a demo was executed or verified unless it was actually run.
Protect credentials and customer data; use approved sample data.

## Output for the [repository exercise](../../../docs/how-to-guides/enable-customer-teams.md)

Prerequisites, runbook, expected results, recovery and ownership.

## Example

**Prompt** — Can another engineer restore the desk?

Have a peer run the outage drill, recover the service and verify both citations.

## Done when

- [ ] A peer has rehearsed the runbook or rehearsal remains explicitly pending.
