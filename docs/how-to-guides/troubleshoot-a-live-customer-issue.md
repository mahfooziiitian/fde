# Troubleshoot a live customer issue

Use this approach when a deployed integration or AI workflow misbehaves in a
customer environment where access and visibility are limited.

1. **Stabilize first.** Confirm impact, who is affected, and whether a safe
   mitigation (disable a flag, roll back, route to manual handling) exists.
2. **Communicate early.** Give the customer a status, next update time, and
   owner. Update even when there is no news.
3. **Reproduce narrowly.** Capture a failing request or record, the version,
   configuration, and recent changes. Prefer synthetic or approved data.
4. **Form hypotheses and test one at a time.** Check recent deploys, schema or
   API changes, credentials and permissions, quotas, network paths, and data
   edge cases. For LLM features, also check prompt, model version, retrieved
   context, and tool outputs.
5. **Use evidence from telemetry.** Correlate logs, traces, and metrics by
   request ID across each system boundary; note where the failure first
   appears.
6. **Fix and verify.** Apply the smallest safe change, verify against the
   original failure, and add a regression test or evaluation case.
7. **Close the loop.** Write a short post-incident note: cause, impact,
   resolution, prevention, and any product feedback to share with internal
   teams.
