# Replay a failed delivery

A worker commits a batch and crashes before acknowledging it. The queue sends the batch again. Use the local ingestion function to test what survives.

```bash
uv run --group lab python - <<'PY'
from lab.service import snapshot, ingest
db = snapshot()
event = dict(tenant="north", ticket=101, account="C1", topic="review", version=3)
for version in [3, 3, 2]:
    ingest(db, [dict(event, version=version)])
    print(db.execute("SELECT topic,version FROM tickets WHERE tenant='north' AND ticket=101").fetchone())
db.close()
PY
```

Expect `('review', 3)` three times. This protects the current row inside one database. The default desk uses an in-memory snapshot. Switch to two SQLite files for a crash drill.

## Recover after a committed delivery

Run each line separately from the repository root. The first worker invocation
intentionally raises an interruption after writing one notice.

```bash
work=$(mktemp -d)
uv run --group lab python -m lab.worker "$work/source.sqlite" "$work/sink.sqlite" --interrupt
uv run --group lab python -m lab.worker "$work/source.sqlite" "$work/sink.sqlite"
uv run --group lab python -m lab.worker "$work/source.sqlite" "$work/sink.sqlite"
```

Expect four new inbox rows on recovery and zero on the final run. Five
distinct versions survive from six input rows. The receiver deduplicates by
tenant, ticket and version, so retrying the unacknowledged notice is safe.
The worker exits on failure. A supervisor would need a retry limit and an
escalation policy. Explain why email delivery might behave differently.

Submit a sequence diagram covering retry limits, delayed retries, dead-letter review and a metric for oldest queued event. Decide when stale guidance should be withheld.

Next, [test the operator interface](full-stack-application-development.md).
