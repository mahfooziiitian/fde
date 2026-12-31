# Submit actionable product feedback

Use a field report when repeated exceptions suggest a product change. Keep it in the approved workspace and remove customer identifiers.

1. State the user task, frequency, severity and workaround. Distinguish observed counts from estimates.
2. Reproduce with synthetic data. Capture the version, inputs, expected result and actual result.
3. Compare a local configuration fix with a shared capability. Ask a second team to reproduce before claiming broad demand.
4. Propose a regression check and assign an owner. Route urgent access failures through incident response immediately.
5. Send the approved summary to the product owner, track the decision and tell the requesting team what changed.

## Example field report

In the [lab](../tutorials/end-to-end-customer-engagement.md), north 103 lacks a CRM match. The agent correctly sees no accessible ticket, but the operator cannot distinguish a feed issue from normal exclusions. Propose an aggregate unmatched-record counter visible only to authorized operators. Acceptance requires one unmatched record after replay and unchanged agent responses. Confirm demand elsewhere before prioritizing a shared dashboard.

## Done when

- The report states frequency, severity and workaround, separating observed counts from estimates.
- A second team reproduced it, or the report says it did not.
- A regression check and an owner are named, and the product owner's decision is tracked.
