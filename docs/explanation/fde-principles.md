# Principles of forward deployed engineering

These principles summarize the working habits this repository teaches. They are
a synthesis of the practices in the guides and the support desk lab, not an
official or industry-standard list. Each one links to a page where you can
practice it.

| # | Principle | In practice | Practice it |
| --- | --- | --- | --- |
| 1 | Start from the customer's problem | Write the problem, constraints and measurable outcome before choosing a tool. | [Run a discovery workshop](../how-to-guides/run-customer-discovery-workshop.md) |
| 2 | Be embedded, not adjacent | Work with the people who run the workflow and see real exceptions firsthand. | [Role overview](forward-deployed-engineer-role.md) |
| 3 | Prove it small, then widen | Test one hypothesis with synthetic data and a pass/fail threshold. | [Guided support pilot](../tutorials/guided-support-pilot.md) |
| 4 | Measure, do not assume | Separate observed figures from forecasts, and keep an evaluation set that can fail. | [Build an AI evaluation harness](../tutorials/build-ai-evaluation-harness.md) |
| 5 | Design for failure and reversal | Rehearse an outage, keep a manual fallback and record how to roll back. | [Release and roll back the lab](../how-to-guides/operate-the-lab.md) |
| 6 | Respect boundaries | Use least privilege, scoped data and customer approval for production access. | [Compliance and data privacy](compliance-and-data-privacy.md) |
| 7 | Keep a human in the loop for irreversible actions | Retrieve and draft; require review before anything that moves money or data. | [Manage a scope change](../how-to-guides/manage-scope-changes.md) |
| 8 | Be honest about limits | State what the system cannot do and repeat the main limitation back. | [Deliver an executive demo](../how-to-guides/deliver-an-executive-demo.md) |
| 9 | Make the customer able to own it | Leave a runbook, an owner and a backup, then review after 30 days. | [Enable customer teams](../how-to-guides/enable-customer-teams.md) |
| 10 | Feed learning back to the product | Turn repeated exceptions into actionable feedback and reusable assets. | [Submit product feedback](../how-to-guides/submit-product-feedback.md) |

## How the principles trade off

- **Speed versus safety (3, 5, 6).** A small pilot is fast because it avoids
  production access. Widen scope only as the evidence and approvals allow.
- **Custom versus reusable (1, 10).** Solve the customer's problem first. Extract
  a shared capability only after a second team reproduces the need.
- **Autonomy versus control (7).** More automation shortens queues and raises
  the cost of a wrong action. Tie the level of autonomy to reversibility.
- **Candor versus confidence (8).** Customers trust a stated limit more than an
  unqualified promise.

## Using the principles

Use them as review questions rather than rules. Before a demo, handoff or
release, ask which principle the work is weakest on, and record the evidence
that would raise it. The [competency matrix](../reference/fde-competency-matrix.md)
and [assessment rubric](../reference/fde-assessment-rubric.md) turn the same
ideas into levels you can score yourself against.
