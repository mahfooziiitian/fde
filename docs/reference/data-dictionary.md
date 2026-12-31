# Data dictionary

Tables in the lab's SQLite store, plus the `events.csv` input
(columns `tenant, ticket, account, topic, version`).
The HTTP interface is in the [API contracts](api-contracts.md).

| Table | Key | Contents |
| --- | --- | --- |
| crm | tenant, account | Known account memberships |
| tickets | tenant, ticket | Current account, normalized topic and highest accepted version |
| articles | tenant, topic | Approved citation and draft |
| quarantine | reason, payload | Invalid rows and conflicting current versions |
| outbox | tenant, ticket, version | Accepted changes and delivery flag |
| sync_state | id | Resume cursor for the optional paginated ticket import |
| inbox | tenant, ticket, version | Deduplicated notices in the worker's separate database |

Version 1 initializes an empty lab file from events.csv. Reopening it keeps
the stored state. Use a fresh path for a fresh exercise. Back up the file
while the process is stopped before changing schema versions.
