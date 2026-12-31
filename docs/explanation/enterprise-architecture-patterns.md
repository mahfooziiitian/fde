# Enterprise integration patterns

The [desk](../tutorials/end-to-end-customer-engagement.md) reads a local snapshot. Real integrations differ in how long a stale answer remains useful and which system can authorize a decision.

| Pattern | Useful when | Failure to plan for |
| --- | --- | --- |
| Nightly file from a legacy system | Volume is predictable and yesterday’s data is adequate | Partial uploads need a manifest and reconciliation |
| Live SaaS API | Membership must be checked at lookup time | Quotas and outages require bounded waits and fallback |
| Change data capture (CDC) | Many consumers need recent changes without polling | Deletes, late events and backfills require versioned checkpoints |
| Webhook plus reconciliation | The provider supports notifications but delivery can fail | Duplicates and missed events require replay and periodic comparison |

A useful split is to cache approved wording with an expiry while checking membership against a trusted source at request time. A missing entitlement must withhold the result. Sign-in through a federated provider identifies the user. Application permissions still determine which account and article the user can access.

## Deployment tradeoffs

A small managed container keeps operating work low. Kubernetes can fit an existing platform with shared policy and scaling controls, but requires an owner for upgrades and incidents. A hybrid design can leave records on site and send only approved fields across a gateway. A second cloud adds failover options along with a second identity, networking and recovery surface.

For a large backfill, partition by tenant and record range. Compare counts and rejected rows before advancing the stream checkpoint. An orchestrator can track retries across partitions. Extra workers help only while the source and destination have spare capacity.

See the [replay exercise](../tutorials/distributed-system-design.md) and [local inference comparison](../tutorials/local-inference-and-open-models.md) for two independent design decisions.
