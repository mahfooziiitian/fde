# FDE self-study curriculum

This repository offers self-directed practice. It does not enroll readers in
an external program, provide live instruction or award credentials. External
course schedules, certification titles and verification services are outside
the scope of this guide.

## Two engagements

1. Start with the [support desk](../tutorials/end-to-end-customer-engagement.md).
   Work through a customer problem with a peer. Save the discovery brief,
   regression tests, recovery log and a decision on the pilot.
2. Lead the [manufacturing engagement](../tutorials/build-ai-evaluation-harness.md).
   Change the data assumptions, measure retrieval mistakes and defend a
   release decision. Keep a private handoff pack for review.

The examples run locally without a model. The Claude exercises in the
[roadmap](../tutorials/fde-ai-architect-agent-roadmap.md) are optional extensions.
Use the [rubric](fde-assessment-rubric.md) to identify work to repeat.
Publish only material you own or have permission to share. The repository
license reserves rights to the included code and documentation.

See the [business requirements](fde-competency-program-brd.md) and
[technical design](../explanation/fde-competency-program-tdd.md) for the
competency program's intended outcomes and content architecture.

## Role coverage

| Role | Work to demonstrate | Example evidence |
| --- | --- | --- |
| Forward-deployed engineer | Work inside a customer team from discovery through production. | First engagement plus an independently led capstone. |
| Solutions architect | Choose a design and defend it to a customer's technical team. | Architecture decisions, deployment tradeoffs and a rollback plan. |
| Solutions engineer / technical pre-sales | Qualify a use case and earn technical sign-off. | Pilot plan, technical win, scope, and ROI assumptions. |
| Applied AI engineer | Build agents, retrieval, integrations, and evaluations on real workflows. | Claude API, tools, MCP, RAG, agent loop, and evaluation artifacts. |
| AI consultant / delivery lead | Scope work, manage stakeholders, and drive adoption. | Discovery, statement of work, rollout, change management, and executive readout. |
| Technical account manager | Sustain adoption and identify what should happen after launch. | Activation, acceleration, expansion, and field report. |

The titles and responsibilities vary by employer; the table describes
overlapping work, not a promise of placement into a specific role.

## Capabilities and proof of work

### Discover and scope

- Lead discovery with stakeholders who have competing priorities.
- Turn a vague request into a problem statement and success measures.
- Write a scope of work and push back when the requested solution does not
  address the problem.
- Work with the account team to achieve technical sign-off before a contract
  or pilot.

### Build and integrate

- Use the Claude API for streaming, structured output, vision, and batch
  workflows.
- Engineer prompts and context, and measure changes.
- Select models using task quality, latency, and cost, with a cost model.
- Design tools with reliable schemas and error handling; build and test an MCP
  server.
- Build RAG with citations and explain when retrieval is not the right answer.
- Query a messy data warehouse with SQL.

### Design and evaluate agents

- Write an agent loop without a framework.
- Choose between a deterministic workflow, one agent, and a team of agents.
- Manage context, memory, and state for reliable execution.
- Build evaluations from error analysis, calibrate an LLM judge against human
  labels, and investigate unfamiliar code.
- Defend against prompt injection and document security decisions.

### Ship and drive adoption

- Build a user-facing workflow with React and TypeScript.
- Ship a container with CI that runs evaluations, tracing, and rollback
  procedures.
- Give an executive readout and write a field report that informs the product
  team.
