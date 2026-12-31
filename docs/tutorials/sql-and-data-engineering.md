# Reconcile ticket events with SQL

From the repository root, inspect the six rows in `lab/events.csv`. Predict the number of current tickets. The same ticket number may appear in both regions.

```bash
uv run --group lab python - <<'PY'
from lab.service import snapshot
db = snapshot()
for row in db.execute("""
    SELECT t.tenant, t.ticket, t.version, c.account,
           count(*) OVER (PARTITION BY t.tenant) AS regional_count
    FROM tickets t LEFT JOIN crm c USING (tenant, account)
    ORDER BY t.tenant, t.ticket
"""):
    print(row)
db.close()
PY
```

Expect three north rows and one south row. One duplicate and one superseded version explain the difference from six. North 103 has a null account after the join. Keep it for investigation and exclude it from suggestions.

Run `make test` to replay the feed backwards. In a scratch test insert two different topics at the same version. The first accepted value remains current. Inspect the quarantine table for a conflict and prove that replaying it does not add another rejected row. Use a transaction to commit accepted rows and their checkpoint together.

Compare `EXPLAIN QUERY PLAN SELECT * FROM tickets WHERE tenant='north' AND ticket=101` with a query filtering only by topic. Record the index selected and explain why four rows cannot establish a speedup.

Next, [define the connector contract](enterprise-system-integration.md).
