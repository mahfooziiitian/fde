# Recover from a knowledge outage

Use a POSIX shell and the [local desk](end-to-end-customer-engagement.md). Stop any running instance. Start the faulted service in one terminal.

```bash
LAB_OUTAGE=1 uv run --group lab uvicorn lab.service:app --port 18080
```

In a second terminal compare the page with the actual workflow.

```bash
curl -s -o /dev/null -w '%{http_code}\n' http://127.0.0.1:18080/
curl -i -H 'Authorization: Bearer north-demo' http://127.0.0.1:18080/tickets/101
```

The shell page returns 200 while the workflow returns 503. Find `dependency=knowledge` in the server log. Record the first failure time, tell the reviewer to use manual review and set a next update time.

Stop the faulted process with Ctrl+C. Restart without the environment override and repeat both checks. Verify N-7 and the south isolation case. Record elapsed recovery time.

For a sample objective of 99% successful eligible lookups per week, 2,000 requests allow 20 failures. An alert on three consecutive synthetic failures can catch an outage before the weekly review. Explain which denials to exclude. Submit a timeline and an [incident follow-up](../how-to-guides/troubleshoot-a-live-customer-issue.md).
