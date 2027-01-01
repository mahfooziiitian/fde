# Technical design: FDE competency program

## Purpose and boundary

This document describes how the repository's FDE learning program maps role
competencies into practice and reviewable evidence. It is a design for a
documentation-and-practice system, not a runtime application architecture.
The [business requirements](../reference/fde-competency-program-brd.md) define
the intended outcomes and constraints.

## Design principles

- Pair customer-facing judgment with technical execution; do not score tool
  familiarity by itself.
- Teach through a workflow and its artifacts, not an exhaustive technology
  catalog.
- Make exercises bounded and repeatable with synthetic data.
- Evaluate results, access boundaries, failure behavior, and handoff as well
  as the happy path.
- Treat the role map as adaptable: employer expectations and technology choices
  vary.

## Content architecture

| Layer | Repository source | Responsibility |
| --- | --- | --- |
| Role and capability model | [FDE and AI Architect skills](../reference/fde-ai-architect-skills.md) | Distinguish the FDE emphasis and connect capabilities to portfolio evidence. |
| Curriculum overview | [FDE self-study curriculum](../reference/program-overview.md) | Explain the self-directed format, role coverage, and broad practice goals. |
| Ordered practice | [FDE practice sequence](../reference/fde-competency-matrix.md) | Map ten exercises from discovery to peer-reviewed handoff. |
| Learning exercises | `docs/tutorials/` and `docs/how-to-guides/` | Teach a bounded technical or customer-engagement task. |
| Safe practice environment | `lab/`, `examples/`, and `evaluations/` | Supply synthetic support workflows, runnable examples, and labeled evaluation cases. |
| Assessment and feedback | [Capstone assessment rubric](../reference/fde-assessment-rubric.md) | Score demonstrated evidence, identify gaps, and repeat weak areas. |

The learner flow is:

1. Select the workflow and agree on a measurable outcome.
2. Produce discovery and design artifacts before building.
3. Implement and test a narrow slice with synthetic data.
4. Evaluate quality, access, failure behavior, and operational readiness.
5. Present value and adoption considerations, then hand the work to a peer.
6. Review evidence, repeat gaps, and record limitations and remaining risks.

The path is a teaching sequence, not a linear production lifecycle. Evidence
that invalidates a problem or design should send the learner back to discovery
or design.

## Competency-to-evidence mapping

| Capability thread | Practice examples | Evidence to review |
| --- | --- | --- |
| Customer discovery and scope | Discovery workshop; [SOW scoping guide](../how-to-guides/scope-fde-work-and-write-sow.md); scope-change exercise | Problem statement, baseline, exclusions, measurable acceptance criteria, and decision owner |
| Risk-first prototyping | [Rapid prototyping guide](../how-to-guides/rapid-prototyping-for-fde.md); guided support pilot | Hypothesis, pass/fail criteria, smallest representative slice, observed results, and stop/iterate/proceed decision |
| Communication and stakeholder work | Technical objection, conflict, and executive-demo exercises | Decision narrative, risks, stakeholder agreement, and feedback |
| Engineering, data, and integration | Python debugging, SQL reconciliation, synthetic system integration, and [authorized customer-system integration](../how-to-guides/integrate-customer-systems-safely.md) | Reviewed change, regression, reconciled rows, interface contract, approvals, and denied-access results |
| System design, security, and reliability | Architecture review, delivery replay, and outage drill | Context or trust-boundary diagram, failure trace, access tests, recovery timeline, and rollback |
| AI and evaluation | Retrieval or agent evaluation exercises | Versioned cases, baseline comparison, failure analysis, and a release decision |
| Cloud delivery and operations | Packaging, deployment, and observability exercises | Rebuild instructions, runbook, monitoring evidence, teardown, and tested rollback |
| Value, adoption, and handoff | Pilot measurement and enablement exercises | Denominators and assumptions, adoption decision, peer-run handoff, and ownership |

These examples identify the current repository practice areas; they are not
universal requirements for every FDE job or customer engagement.

## Assessment design

Use the existing seven-area rubric: discovery; engineering; data and access;
user experience; reliability; value; and handoff. Each area is scored from 0
to 3: absent evidence, proposal, demonstrated result, or a peer-reproduced
result with explained limits.

The existing suggested checkpoint is 16/21 with no area below 2. Treat it as a
practice checkpoint only. Unauthorized disclosure or an automatic refund is a
blocking safety failure in the capstone regardless of score. A rubric pass
does not establish business impact or production readiness.

## Content and navigation integration

- Place lookup-oriented program requirements in `docs/reference/` and
  architecture rationale in `docs/explanation/`.
- Add each new page to its section index and `mkdocs.yml` navigation. Link the
  BRD and TDD to each other and from the self-study curriculum.
- Keep examples consistent with the site's Diataxis categories and existing
  links; do not duplicate the competency map or rubric when a cross-link is
  sufficient.
- Use `make docs-build` to validate site generation. The docs workflow also
  checks Markdown links; `make check` includes the docs build alongside code
  checks.

## Requirement traceability

| BRD requirement | Design element |
| --- | --- |
| BR-1 | Role and capability model plus competency-to-evidence mapping |
| BR-2 | Ordered practice sequence and learner flow |
| BR-3 | Evidence column in the mapping and the assessment rubric |
| BR-4 | Synthetic lab, examples, and evaluation fixtures |
| BR-5 | Peer reproduction, rubric feedback, and repeat loop |
| BR-6 | Role map caveats and technology-as-example framing |

## Decisions and tradeoffs

- **Artifacts over tool checklists:** concrete evidence is more reviewable, but
  peer review takes time and does not guarantee transfer to every environment.
- **Local synthetic practice:** lowers setup and data risk, but simulated
  outcomes do not prove customer impact or production suitability.
- **One shared path with optional depth:** keeps a coherent FDE foundation,
  while allowing AI- or cloud-focused extensions; it does not imply every
  learner needs every technology.
- **Documentation as the delivery surface:** keeps the program easy to inspect
  and version, but progression and learner outcomes are not automatically
  tracked by an LMS.
