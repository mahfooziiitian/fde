---
name: build-proof-of-concept
description: Use when exploring a technical hypothesis with a small, testable proof-of-concept before committing to a production solution.
---

# Build a proof-of-concept

Use the smallest safe experiment that can answer the decision-making question.
A proof-of-concept (POC) validates an assumption; it is not automatically
production-ready software.

## Workflow

1. State the hypothesis and the decision the experiment should inform.
2. Define success and failure criteria before implementation.
3. Identify the minimum scope, dependencies, environment, and representative
   test data needed to evaluate the hypothesis.
4. Inspect the existing project and follow its conventions. Prefer a focused
   change over introducing new frameworks or infrastructure.
5. Implement the experiment with clear setup and execution steps. Mark mocks,
   shortcuts, and unsupported cases explicitly.
6. Run the relevant checks and report observed results against the criteria.
7. Summarize limitations, risks, and the next step: discard, iterate, or plan a
   production implementation.

## Guardrails

- Keep credentials and secrets out of source, logs, and examples.
- Use synthetic or approved test data; do not copy sensitive customer data into
  a POC.
- Do not claim production readiness, scalability, or security without evidence.
- Do not broaden the experiment into a production rewrite unless requested.

## Output for the [repository exercise](../../../docs/tutorials/end-to-end-customer-engagement.md)

Hypothesis, fixtures, test, results, limitations and disposition.

## Example

**Prompt** — Can one lookup serve two regions?

Replay ticket 101 for both regions. Require N-7 and S-2 respectively.

## Done when

- [ ] The evidence supports an explicit next decision.
