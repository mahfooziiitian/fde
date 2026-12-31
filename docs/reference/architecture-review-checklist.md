# Architecture review checklist

| Review question | Minimum evidence |
| --- | --- |
| Why build? | Compare an existing search tool, a purchased connector and a custom workflow against the same pilot target. |
| What can cross a boundary? | Trace an allowed and denied request, including data passed to the model. |
| What fails first? | Identify queue depth, upstream quota and client deadline. Rehearse one dependency failure. |
| What does scale cost? | Estimate peak throughput and concurrent work. Include idle resources and reviewer time. |
| How do we reverse a change? | Record image digest, compatible schema and restoration owner. |
| What requires approval? | Name the operator, permitted actions and evidence retained after review. |

Example capacity check: at 20 requests per second and 0.5 seconds of average
service time, expect about 10 in flight on average. Measure burst latency and
queueing before choosing capacity. A 4-second model timeout can multiply
concurrency during degradation. Decide when to fall back to the desk rules.
