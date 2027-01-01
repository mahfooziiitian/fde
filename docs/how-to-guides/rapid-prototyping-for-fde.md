# Rapid prototyping for an FDE engagement

Use a small prototype to answer a decision-making question before committing
to a larger implementation. A prototype validates an assumption; it is not
automatically production-ready. For production hardening, see
[Move a prototype to production](move-a-prototype-to-production.md).

## 1. Start with the decision

Write down the decision the evidence will inform, who owns that decision, and
the user workflow affected. State the problem and current workaround before
choosing a technology. If the problem or outcome is still unclear, run a
[discovery workshop](run-customer-discovery-workshop.md) first.

## 2. Choose the riskiest assumption

List the assumptions that could invalidate the approach, such as:

- the required data is available, current, and authorized for this use;
- an integration exposes the needed operation and failure behavior;
- the user can complete the workflow with the proposed interaction;
- a model or retrieval step can meet the required quality, latency, and cost;
- operators can detect and recover from the expected failures.

Select one assumption whose answer could change the decision. Avoid building
the parts that do not help test it.

## 3. Define the experiment before coding

Write a short experiment brief:

| Field | What to record |
| --- | --- |
| Decision owner | Who will choose whether to stop, iterate, or widen the test |
| Hypothesis | A claim that can be supported or rejected with observed evidence |
| Baseline | How the workflow works today and what result it achieves |
| Test | The smallest representative workflow that can distinguish success from failure |
| Pass/fail criteria | Observable thresholds, including safety or access failures that block progress |
| Constraints | Timebox, systems, dependencies, permissions, and data allowed |

Agree on criteria before implementation. Prefer a workflow outcome over a
demo-only criterion. If the hypothesis is not measurable, narrow it or gather
more discovery evidence.

## 4. Build the minimum discriminating slice

Implement only what the experiment needs. Keep a working vertical slice when
integration or user experience is the assumption under test. A mock may stand
in for a peripheral dependency, but do not mock away the uncertain behavior
being evaluated.

Use synthetic or explicitly approved data and keep credentials outside source,
logs, and model input. Label simulated components and unsupported cases. Add
only the tests needed to check the stated pass/fail criteria.

## 5. Run, compare, and record evidence

Run the same representative cases against the baseline and prototype where
possible. Record actual results, failures, latency or cost when relevant, and
the test environment. For AI workflows, use labeled cases and compare against
a deterministic or existing baseline; inspect incorrect answers, missing
citations, and unsafe actions rather than relying only on an aggregate score.

Keep the evidence reproducible: inputs, expected result, observed result,
version or configuration, and the decision made. Do not describe a simulated
result as customer impact.

## 6. Make the next decision

- **Proceed to a wider pilot** only when the agreed criteria pass and remaining
  risks, owners, and safeguards are explicit.
- **Iterate** when the evidence is useful but inconclusive or identifies a
  fixable gap. Change one important assumption at a time.
- **Stop or reframe** when the hypothesis fails, the workflow has no measurable
  value, or a safety constraint is violated.

A prototype pass is not production approval. For a release, apply the separate
[production transition checklist](move-a-prototype-to-production.md).

## Example: region-scoped support lookup

Use the [support desk capstone](../tutorials/end-to-end-customer-engagement.md)
to test whether one ticket identifier can return region-specific approved
guidance without exposing another region's information.

- **Decision:** Is server-side identity-to-region lookup a viable design for
  the next pilot slice?
- **Hypothesis:** The same synthetic ticket number returns the correct
  region's citation, while inaccessible tickets remain indistinguishable.
- **Cases:** North ticket 101 should cite N-7; south ticket 101 should cite
  S-2; north ticket 102 should defer without a citation; inaccessible cases
  should not reveal ticket or article data.
- **Evidence:** Run `make lab-up`, verify the expected regional citations with
  `make lab-smoke`, and run `make test` for API and data checks. Stop the desk
  with `make lab-down`.
- **Boundary:** Passing these synthetic cases validates this slice only. It
  does not establish production authorization, customer impact, or rollout
  readiness.

For a reusable agent workflow that helps scope and run a proof of concept, see
[Agent skills](../reference/agent-skills.md).
