---
name: design-evaluation-harness
description: Use when designing labeled evaluation cases and release gates.
---

# Design evaluation harness

Freeze a baseline and split tuning cases from held-out cases. Include denied access, unsupported questions and model outages. Score text, citation and deferral separately.

Consult the [repository guide](../../../docs/tutorials/build-ai-evaluation-harness.md). Label simulated evidence and leave unavailable observations unknown.

## Output

Fixture version, expected outputs, error slices, release threshold and observed failures.

## Example

**Prompt** — Can a better citation score hide a regression?

Reject a correct ID paired with incorrect wording and add a regression fixture.

## Done when

- [ ] A reviewer can rerun the cases and explain every failed gate.
