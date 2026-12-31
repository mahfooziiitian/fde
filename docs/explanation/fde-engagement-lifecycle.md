# The FDE engagement lifecycle

An engagement moves through six phases. The phases are a teaching model drawn
from the guides in this repository, not an industry standard. Real work loops
back: a failed pilot returns to discovery, and adoption data reopens scope.
Each phase ends with evidence that lets the customer decide whether to continue.

| Phase | Goal | Typical output | Exit evidence | Practice it |
| --- | --- | --- | --- | --- |
| 1. Discover | Turn a request into a scoped problem | Problem statement, constraints, success metric | Sponsor and operator agree on the same outcome | [Run a discovery workshop](../how-to-guides/run-customer-discovery-workshop.md) |
| 2. Design | Choose an approach and its boundaries | Architecture, data access, risks | Reviewed design with named owners | [Architecture review checklist](../reference/architecture-review-checklist.md) |
| 3. Prototype | Test the riskiest hypothesis cheaply | Proof of concept on synthetic data | Pass/fail against a stated threshold | [Guided support pilot](../tutorials/guided-support-pilot.md) |
| 4. Productionize | Make it tested, observable and reversible | Deployment, evaluations, rollback plan | Production readiness checks pass | [Move a prototype to production](../how-to-guides/move-a-prototype-to-production.md) |
| 5. Adopt | Get the workflow used and measured | Training, runbook, adoption metrics | Outcome compared with the baseline | [Measure adoption](../how-to-guides/measure-customer-adoption.md) |
| 6. Hand off and feed back | Let the customer own it; improve the product | Owner and backup, reusable assets, feedback | 30-day review done | [Enable customer teams](../how-to-guides/enable-customer-teams.md) |

## What happens at each transition

- **Discover to design.** Do not start design until success is measurable. If
  stakeholders disagree, [resolve the conflict](../how-to-guides/handle-stakeholder-conflicts.md)
  first.
- **Design to prototype.** Prototype the assumption most likely to be wrong,
  such as data access or answer quality, not the easiest part.
- **Prototype to production.** A demo is not a release. Add an evaluation set,
  observability, access controls and a rehearsed rollback. See
  [Release and roll back the lab](../how-to-guides/operate-the-lab.md).
- **Production to adoption.** Delivery is not adoption. Track eligible cases,
  usage and rework against a pre-pilot baseline.
- **Adoption to handoff.** The customer performs routine tasks unaided before
  you step back.

## Work that runs through every phase

| Thread | Why it spans phases |
| --- | --- |
| Scope control | Requests change mid-pilot. [Manage scope changes](../how-to-guides/manage-scope-changes.md) openly. |
| Stakeholder communication | Decisions need a record. Use the [engagement templates](../reference/customer-engagement-templates.md). |
| Risk and compliance | Data access and privacy apply from discovery on. See [compliance and data privacy](compliance-and-data-privacy.md). |
| Incident response | Failures happen in pilots too. [Troubleshoot a live issue](../how-to-guides/troubleshoot-a-live-customer-issue.md). |

## Where loops send you back

| Signal | Go back to |
| --- | --- |
| Pilot misses its threshold | Discover: was the problem or metric wrong? |
| Evaluations regress after a change | Prototype or productionize: investigate before widening. |
| Usage falls despite stable delivery | Adopt: interview operators and check rework. |
| Repeated exceptions across teams | Feed back: write product feedback and extract a reusable asset. |

The same ideas appear as habits in the [principles](fde-principles.md). The
[support desk lab](support-desk-architecture.md) lets you rehearse every phase
with synthetic data.
