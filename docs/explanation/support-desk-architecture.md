# Support desk architecture

```text
React form ── bearer request ──► FastAPI ──► identity and reader mapping
                                   │                 │
                                   │◄── tenant ──────┘
                                   ▼
CSV ──► validation ──► tickets + CRM membership ──► regional article
           │              │                              │
           ▼              ▼                              ▼
       quarantine      outbox ──► worker ──► inbox    reviewer
```

A ticket number alone cannot identify a customer. Both regions own ticket
101. The handler derives the region from the identity and constrains the
ticket, membership and article joins to that region. An unknown account
hides the ticket. An unknown topic on an accessible ticket allows manual
review. These are separate product decisions.

## Decision record

The default snapshot makes each exercise repeatable without provisioning a
database. File-backed mode trades that reset behavior for replay across
restarts. The [delivery worker](../tutorials/distributed-system-design.md)
commits a notice to the receiving database before acknowledging it. A crash
between those writes causes a retry. The inbox key prevents a second insert.

The desk returns approved text. The separate [manufacturing benchmark](../tutorials/build-ai-evaluation-harness.md)
explores the cost of adding a model to retrieval. Neither workflow sends
messages to customers. The [API contract](../reference/api-contracts.md)
describes the identity options and remaining local assumptions.
