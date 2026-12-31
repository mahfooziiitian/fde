# Handle technical objections

Ask the decision maker to name the failure they fear, the affected workflow
and the evidence they would accept. Reproduce it with synthetic data.

| Objection | Demonstration | Decision |
| --- | --- | --- |
| A model might invent an answer | Return an unexpected ID in the model test | Defer and require review |
| An integration might lose changes | Interrupt the worker after delivery | Require equal totals after replay |
| A bad update might block support | Run the outage drill | Keep manual handling available |

Send the reviewer a short record of the observed result, remaining risk,
responsible owner and next decision date. If the concern is procurement
or a release window, involve the responsible owner before changing scope.
