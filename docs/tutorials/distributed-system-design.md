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

Expect `('review', 3)` three times. This protects the current row inside one database. The desk rebuilds its snapshot on each request, so restarting cannot demonstrate durable recovery.

Sketch a durable worker with a queue and persistent database. Commit the version and pending notification together, then acknowledge. Have the sender reuse a stable operation ID. Inject a failure after sending and before marking completion. Explain how a recipient that ignores operation IDs could still send two replies.

Submit a sequence diagram covering retry limits, delayed retries, dead-letter review and a metric for oldest queued event. Decide when stale guidance should be withheld.

Next, [test the operator interface](full-stack-application-development.md).
