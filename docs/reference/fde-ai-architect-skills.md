# FDE and AI Architect skills employers can assess

This is a practical competency map, not a live survey of job postings.
Employers use different titles and weigh skills differently. Demonstrate
capability with artifacts and outcomes rather than listing tools alone.

## Core competency map

| Competency | FDE emphasis | AI Architect emphasis | Portfolio evidence |
| --- | --- | --- | --- |
| Customer discovery | Understand workflows, constraints, stakeholders, and adoption needs. | Convert business outcomes into architecture requirements and decision criteria. | A concise problem brief with measurable acceptance criteria. |
| Systems integration | Map APIs, data ownership, identity, and operational constraints. | Design service boundaries, context flows, and failure behavior. | A system/context diagram and an integration contract. |
| Agent and model engineering | Build a vertical slice that solves a real user task. | Choose between deterministic workflows, agents, models, and retrieval patterns. | A small working prototype and an ADR explaining tradeoffs. |
| Security and responsible AI | Work safely with customer data and permissions. | Define trust boundaries, threat controls, guardrails, and governance. | A threat model, authorization matrix, and negative tests. |
| Evaluation and observability | Use user feedback and traces to diagnose gaps. | Define quality, latency, reliability, and cost measures. | A versioned evaluation set and a report that explains failures. |
| Cloud delivery and operations | Deploy, demo, and hand off a useful solution. | Plan identity, network, scaling, rollout, monitoring, and rollback. | A deployment diagram, runbook, and tested rollback plan. |
| Communication and ownership | Collaborate with customer teams and make progress under ambiguity. | Explain decisions, risks, and operating responsibilities to technical and business audiences. | A demo narrative, clear limitations, and an ownership/handoff plan. |
| Reusable delivery | Identify recurring needs without exposing customer-specific material. | Decide which capabilities belong in a supported shared platform. | A reusable asset, a maintenance owner, and evidence another engineer used it. |

## Building the foundations

Choose the technologies that match the role and customer environment; the
examples below are learning options, not universal hiring requirements.
Start with the fundamentals, then build a vertical slice and revisit weaker
areas using the evidence from the engagement.

| Area | Build capability in | Practice and evidence |
| --- | --- | --- |
| Software engineering | A primary language such as Python; Git and code review; unit and integration testing; CI. Add TypeScript, JavaScript, Java, or Go when useful. | Deliver a tested change through a reviewed pull request. |
| Data | SQL joins, common table expressions, window functions, query plans, schema design and indexes; ETL and ELT basics. | Query a synthetic relational dataset, explain an optimization, and document a small data pipeline. |
| Cloud and operations | One cloud platform; compute, storage, networking, identity and access management; containers, infrastructure as code, logging, and monitoring. | Deploy a small service to an authorized environment and demonstrate an alert, rollback, and teardown. |
| Full-stack integration | REST and GraphQL basics, client and server APIs, authentication and authorization, and a simple user interface. | Integrate a protected API and show a useful workflow with denied-access tests. |
| AI and data systems | Model fundamentals, prompting, retrieval, vector search, agent tools, evaluation, and model operations. Study customization where it is supported and justified. | Build a permission-aware prototype and compare its evaluation results to a baseline. |
| System design and ambiguity | Break a business problem into components; scope a viable pilot; weigh reliability, latency, cost, and maintainability. | Present a context diagram and decision record with explicit constraints and alternatives. |
| Customer leadership | Discovery, workshops, active listening, expectation setting, stakeholder management, and knowledge transfer. | Produce a discovery brief, executive readout, and operator handoff reviewed by a peer. |

For optional depth, explore distributed data processing, microservices,
Kubernetes, and additional cloud platforms when the target role needs them.
Privacy laws and industry rules depend on the deployment and jurisdiction;
work with qualified customer and organizational owners to identify applicable
requirements.

## Example portfolio progression

1. **Discovery artifact:** problem statement, current workflow, stakeholders,
   measurable outcome, and assumptions.
2. **Architecture artifact:** data-flow and trust-boundary diagram with an ADR
   for agent/harness, model, context, and state choices.
3. **Working slice:** a narrow agent using permission-checked tools and
   synthetic data.
4. **Quality artifact:** repeatable evaluations, deterministic access tests,
   observed failure analysis, and a release decision.
5. **Operations artifact:** authenticated deployment, dashboards or traces,
   alert ownership, and rollback instructions.
6. **Handoff:** demo runbook, known limitations, next steps, and feedback from
   a user or reviewer.
7. **Reuse:** a sanitized method or component with a regression case, ownership,
   and a second engineer's feedback from a separate task.

## Interview and growth signals

A strong candidate can explain why an agent is appropriate, what evidence
would change that decision, how a user is authorized at every data boundary,
how quality is measured, and what happens when dependencies fail. They can
also describe a tradeoff they made and a failure they learned from.

For a staged learning plan, follow the [FDE and AI Architect roadmap](../tutorials/fde-ai-architect-agent-roadmap.md).

For a practitioner's account of linking customer delivery to reusable
platforms, see Adnan Masood's
[Forward Deployed Engineer — Role, Skills, and Delivery Model](https://medium.com/@adnanmasood/forward-deployed-engineer-role-skills-and-delivery-model-51a30431b07b)
(2026).
