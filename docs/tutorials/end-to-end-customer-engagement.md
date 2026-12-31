# Support desk capstone

A support lead wants faster refund handling. A reviewer worries about giving the wrong regional advice. Can a read-only assistant find the right article and defer uncertain cases? Use synthetic records throughout. This standalone lab complements the Claude roadmap and runs without a model or cloud account.

## Agree on a pilot

Pair up as lead and engineer. Ask the lead to walk through the last disputed refund. Record the current steps, exceptions and baseline in the [engagement brief](../reference/customer-engagement-templates.md). Agree to stop on any cross-region disclosure or automatic action. Require all cases below to pass before a simulated pilot.

## Start the desk

From the repository root use Python 3.11+, uv, Make and Node 22 with npm. Run the commands in order.

```bash
make test
npm --prefix lab ci
npm --prefix lab run build
uv run --group lab uvicorn lab.service:app --port 18080
```

Open [the local desk](http://127.0.0.1:18080). Select an identity, enter the ticket number and choose **Look up guidance**. The public demo tokens simulate two users. Anyone can switch identities. Keep the service on loopback and never load customer records.

| Identity | Ticket | Expected result |
| --- | --- | --- |
| north-demo | 101 | N-7, request a receipt |
| south-demo | 101 | S-2, regional desk |
| north-demo | 102 | Manual review without a citation |
| north-demo | 103 | No accessible ticket because the CRM account is missing |
| south-demo | 102 | No accessible ticket |

Record actual results before editing the fixtures. Stop the server with Ctrl+C.

## Deliver a change

1. Follow the [engineering sequence](../reference/fde-competency-matrix.md) through the recovery drill. Submit the code diff and a failed test that prompted a change.
2. Use the [agent tutorial](claude-agent-sdk-and-deep-agents.md) for an optional comparison. Allow one read-only lookup under the signed-in identity. Keep credentials outside model input. Compare citation accuracy, deferrals, latency and cost against the same five cases. Reject any fabricated citation or extra action.
3. Present the [executive demo](../how-to-guides/deliver-an-executive-demo.md). Have a peer run the desk and recover it without coaching.
4. Submit a pilot decision with [adoption evidence](../how-to-guides/measure-customer-adoption.md), a [field report](../how-to-guides/submit-product-feedback.md) and the [scored handoff](../reference/fde-assessment-rubric.md). Label simulated results. Passing fixtures alone cannot establish business impact.
