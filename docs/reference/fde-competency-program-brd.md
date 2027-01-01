# Business requirements: FDE competency program

## Purpose and scope

This BRD formalizes the intended outcomes and requirements for the repository's
self-directed Forward Deployed Engineer (FDE) competency program. It describes
the learning program, not a customer deployment or a new software product.

The program is practice-oriented: learners demonstrate customer-facing and
technical capabilities through artifacts reviewed by a peer. It does not award
credentials or promise employment, and the role emphasis varies by employer.

## Problem statement

FDE work combines customer discovery, technical delivery, adoption, and
handoff. A list of tools or concepts alone does not demonstrate that a learner
can carry an engagement from an unclear request through a reliable, measurable
outcome. The program therefore needs a coherent path from capability areas to
practice and reviewable evidence.

## Intended users and stakeholders

| User or stakeholder | Need |
| --- | --- |
| Self-directed learner | Understand which capabilities to build, practice them on a bounded workflow, and identify what to improve next. |
| Peer reviewer or mentor | Evaluate concrete work, reproduce results, and give feedback on limitations and next steps. |
| Program maintainer | Keep role guidance, practice material, and assessment criteria aligned as the repository evolves. |

These are intended audiences inferred from the current curriculum and
assessment material; they are not the result of external user research.

## Desired outcomes

- Learners connect discovery and stakeholder work to technical choices and
  measurable acceptance criteria.
- Learners build and evaluate a narrow solution while demonstrating data
  handling, integration, security, and operational judgment appropriate to the
  exercise.
- Reviewers can inspect evidence, reproduce key results, and identify limits
  and remaining risks.
- Learners can present value, adoption considerations, ownership, and a
  practical handoff rather than stopping at a successful demo.

## Requirements

| ID | Requirement |
| --- | --- |
| BR-1 | Describe both human capabilities—discovery, communication, scoping, stakeholder management, adoption, and handoff—and technical capabilities—engineering, data, integration, system design, evaluation, security, and operations. |
| BR-2 | Organize practice around an engagement lifecycle, from discovery and design through prototype, production readiness, adoption, and handoff. |
| BR-3 | Associate each major practice with inspectable evidence, such as a problem brief, regression, access test, evaluation report, rollback record, or peer-run handoff. |
| BR-4 | Make practice safe to run locally with synthetic data by default; clearly identify simulated results and keep customer data and secrets out of public artifacts. |
| BR-5 | Support peer review and iteration: learners should be able to repeat weak areas and show new evidence. |
| BR-6 | Present technologies as examples selected for a workflow, not as universal requirements for every FDE role. Distinguish FDE emphasis from adjacent roles where the material does so. |

## Success measures

The existing capstone rubric scores seven evidence areas from 0 to 3, with a
suggested checkpoint of 16/21 and no area below 2. A score is practice
feedback, not a credential or deployment approval.

For ongoing program evaluation, proposed measures are:

- completion of the expected evidence pack for an engagement;
- peer reproduction of the result and ability to explain its limitations;
- improvement in rubric areas repeated after feedback.

The repository does not establish a baseline or target rate for these program
measures. Set targets only after collecting learner and reviewer evidence.

## Scope

**In scope:** role and competency guidance; a staged self-study path; hands-on
examples and synthetic practice data; assessment criteria; repeatable
documentation and build checks.

**Out of scope:** external accreditation, guaranteed hiring outcomes, a managed
learning platform, live instructor-led delivery, and production approval for a
customer system based only on completing repository exercises.

## Constraints, assumptions, and risks

- Current materials assume self-directed practice and recommend peer review.
- The support-desk capstone is local and synthetic; model and cloud exercises
  are optional extensions rather than prerequisites for the core capstone.
- Employers use different role titles and prioritize skills differently.
- A curriculum can overemphasize tools or AI topics; keep fundamentals,
  customer context, evaluation, and operations visible.
- No external learner research or program outcome measurements are represented
  here.

## Open questions

- Which learner level and expected time commitment should future revisions
  target?
- What external reviewers or practitioners should validate the competency
  emphasis?
- Which program-level outcome measures should be tracked, and who will own
  their collection?

## Related design

The content architecture and traceability into existing practice material are
described in the [technical design](../explanation/fde-competency-program-tdd.md).
