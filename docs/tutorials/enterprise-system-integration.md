# Connect support systems

Draw the three sources in `lab/service.py`. The ticket export owns the issue, the CRM owns account membership and the knowledge base owns approved wording. SQLite stands in for the three systems.

1. Call the running [desk](end-to-end-customer-engagement.md) with `curl -i -H 'Authorization: Bearer north-demo' http://127.0.0.1:18080/tickets/101`. Repeat with south-demo. Record the two citations.
2. Omit the header, then try south-demo on 102. Expect 401 and 404 respectively. Explain why a caller-supplied region parameter cannot establish access.
3. In a test snapshot add C9 to the north CRM. Query the join again. Only north 103 should gain a matching account. Record who could authorize this repair.
4. Replace the CSV reader in a scratch adapter with two fake pages that overlap by one event. Feed both to `ingest`. Simulate a timeout on page two, resume from the last committed cursor and compare with the original four rows.

Submit a contract naming field owners, version rules, timeout behavior, and rejected-record handling. For a federated deployment map a validated identity to membership on the server and test revocation. The demo tokens cannot provide that guarantee.

## Background: integration concepts

- **System of record:** one system owns each field. Copies are caches, and
  conflicts are resolved by the owner's rules, not by whichever write arrives last.
- **Contracts:** agree on field names, types, versions and error codes, and test
  them with contract tests before connecting live systems.
- **Delivery semantics:** networks deliver messages at least once, so make
  writes idempotent (here, the version check in `ingest`) and keep a cursor so a
  failed run can resume.
- **Rate limits and timeouts:** respect provider limits, back off between
  retries, and bound every call.
- **Rejected records:** quarantine bad records with a reason and an owner rather
  than dropping or silently fixing them.
- **Authorization:** map the caller's validated identity to tenant membership on
  the server for every request.

Common pitfalls: trusting client-supplied tenant or region values, unbounded
retries that amplify an outage, and mappings that nobody owns.

Next, [model delivery failures](distributed-system-design.md).
