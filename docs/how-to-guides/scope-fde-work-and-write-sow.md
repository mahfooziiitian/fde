# Scope the real problem and write a durable SOW

Use this guide to turn discovery into a statement of work (SOW) that sponsors,
operators, and delivery teams can use to make the same decisions. A durable
SOW describes the problem, measurable outcome, boundaries, and acceptance
evidence; it does not promise a particular implementation before the problem
and constraints are understood.

A SOW is a delivery-planning aid here, not legal contract language. Have the
customer's authorized commercial, procurement, and legal owners review
contractual terms.

## 1. Confirm the problem before proposing a solution

Observe the workflow with the people who do and own the work. Record:

- who is affected and what task they need to complete;
- current steps, exceptions, workarounds, volume, and failure cases;
- the consequence of the problem and who can make the decision;
- the baseline and how it will be measured.

Write a concise problem statement:

> **[User or team]** needs to **[complete a task]** because **[observed impact]**.
> We will evaluate progress using **[metric and baseline]**, owned by
> **[decision owner]**.

Keep reported facts, observed evidence, and assumptions distinct. If
stakeholders disagree about the user, workflow, or outcome, resolve that
disagreement before estimating or committing to a solution. See
[Run a customer discovery workshop](run-customer-discovery-workshop.md).

## 2. Establish the boundaries

List what the engagement will and will not do. Make boundaries specific to
users, workflow, systems, data, environment, and side effects.

| SOW element | Make explicit |
| --- | --- |
| In scope | Users, workflow steps, systems, regions or business units, and deliverables included |
| Out of scope | Deferred workflows, systems, write actions, production rollout, or support obligations |
| Constraints | Data approval, identity, network, residency, retention, compliance, budget, timeline, and change windows |
| Dependencies | Customer-owned access, source data, decisions, test environment, and named owners |
| Assumptions | Unverified conditions, how they will be tested, and when they block progress |
| Stop conditions | Safety, privacy, access, quality, or operational failures that stop the work |

For each critical dependency, record an owner, evidence, test, fallback, and
decision date. Keep unknowns open rather than converting them into commitments.
Use the [customer environment checklist](../reference/customer-readiness-checklist.md)
when the work depends on customer systems.

## 3. Define outcomes and acceptance evidence

For each outcome, name the metric, baseline, target or decision threshold,
measurement method, period, and owner. If the baseline or target is not yet
known, make it a discovery deliverable and set a decision point before the
pilot.

Acceptance criteria should be testable by someone other than the implementer.
Include expected behavior, denied or uncertain cases, and how the evidence is
captured. For AI workflows, measure against labeled cases and include
abstention, access, latency, or cost criteria where they matter to the
decision. A successful demo alone is not acceptance evidence.

Define stop conditions separately from normal acceptance criteria. Examples
include unauthorized data access, a safety boundary being crossed, or a
critical dependency remaining unresolved at the decision date.

## 4. Specify deliverables, owners, and change control

For each deliverable, state its owner, reviewer, acceptance evidence, and due
date or milestone. Typical FDE deliverables include:

- a confirmed problem and baseline;
- a system or data-flow design and risk record;
- a prototype, test results, and limitations;
- a pilot recommendation with explicit go/no-go criteria;
- a runbook, rollback or teardown plan, and receiving owner.

Name customer and delivery responsibilities: who supplies or approves data,
who grants access, who validates workflow behavior, who accepts residual risk,
and who supports the system after handoff.

Record estimates as ranges with assumptions and dependencies. Define how a
change request is assessed: outcome impact, added effort and risk, displaced
work, revised acceptance test, decision owner, and written approval. Do not
silently absorb new requirements into a fixed scope. See
[Manage a mid-pilot scope change](manage-scope-changes.md).

## 5. Review and baseline the SOW

Review the draft with the sponsor, operator, technical or system owner, and
security/data owners as applicable. Ask each to restate the intended outcome
and acceptance test. Resolve differences, record dissent and open questions,
and obtain approval from the accountable customer and delivery owners before
starting dependent work.

Store the approved scope record with its version, date, owners, decisions,
assumptions, exclusions, and acceptance evidence. Update the record and test
plan together when scope changes. The [engagement records](../reference/customer-engagement-templates.md)
include a SOW example, change record, and handoff record.

## Example: regional support guidance

The repository's support-desk scenario is synthetic and illustrative. A real
engagement must replace these entries with customer-confirmed observations.

| SOW field | Illustrative scope |
| --- | --- |
| Outcome | Help a regional reviewer find approved guidance while preserving human review. |
| Baseline | Measure current lookup time and reopen rate before the pilot; no baseline values are assumed here. |
| In scope | Read-only retrieval for two regions, approved articles, and a manual-review path. |
| Exclusions | Automatic refunds, outbound customer messages, and production identities. |
| Dependency | The knowledge owner approves region-specific articles before testing. |
| Acceptance | Five agreed fixture cases pass, inaccessible cases do not disclose data, and a peer demonstrates the fallback. |
| Stop condition | Any cross-region disclosure or unapproved action. |
| Decision | The support lead reviews a pilot proposal at the agreed decision date. |

Use the sample to check whether the boundaries and tests are understandable,
not as a commitment or customer result. For the reusable record format, see
[Engagement records](../reference/customer-engagement-templates.md).
