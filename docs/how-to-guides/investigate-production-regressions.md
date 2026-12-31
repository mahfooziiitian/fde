# Investigate production regressions

Use this when quality, latency, cost or correctness gets worse after a change
and no outage is declared. For an active incident, start with
[Troubleshoot a live customer issue](troubleshoot-a-live-customer-issue.md).

1. **Define the regression.** Name the metric, the baseline, when it began and
   which users or tenants are affected.
2. **List what changed.** Releases, prompts, model versions, retrieval data,
   configuration, upstream APIs and traffic mix, aligned on one timeline.
3. **Reproduce with a fixed set.** Run the labeled evaluation cases against the
   old and new versions. A difference in citations or abstentions localizes the
   change. For the lab, run `make evaluate` on each commit.
4. **Slice the data.** Compare by tenant, topic, revision and input length.
   Check `/metrics` counts by status and match X-Request-ID to log lines.
5. **Bisect.** Revert one change at a time in a test environment.
6. **Fix and guard.** Make the smallest change, add the failing case to the
   evaluation set and confirm the metric recovers.
7. **Report.** Cause, impact, fix and the new regression case. Share product
   feedback with the internal team.
