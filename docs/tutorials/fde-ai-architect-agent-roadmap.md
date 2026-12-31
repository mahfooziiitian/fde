# FDE and AI Architect: customer-engagement roadmap

## Outcome

Learn the customer work and engineering work together. Complete one guided
client engagement from first conversation through production and adoption,
then lead a second engagement independently as the capstone.

The goal is not to build an agent for every problem. It is to find the real
problem, agree on success, choose and build an appropriate AI system, evaluate
it, ship it safely, and get people to use it.

For the ordered technical and customer competencies, practice exercises, and
voice-agent example, follow the [FDE foundations learning path](fde-foundations-learning-path.md).

## Learning model

Each concept follows the same sequence:

1. Learn the underlying concept and tradeoffs.
2. Apply it using the Claude stack in the client engagement.
3. Map the design to other providers and frameworks so the skill transfers.

All program build labs use Claude. LangGraph, other agent frameworks, local
models, and AWS Bedrock AgentCore are useful comparison and optional deep-dive
topics; they are not prerequisites for the Claude-based capstone.

## Program format

The sequence is organized by engagement milestones, not a fixed number of
weeks. Course delivery includes 12 live sessions, 7 office hours, 5 build
labs, 40 self-study modules, and one Demo Day. Use the [program
overview](../reference/program-overview.md) for the role mapping, support
format, and certification details.

## Engagement one: guided client delivery

### 1. Find the real problem

**Learn:** Run discovery, understand the user's workflow, distinguish stated
requests from unmet needs, and map stakeholders, constraints, data sources,
and existing systems.

**Practice:** Lead a discovery interview with three stakeholders who have
different priorities. Summarize evidence and separate confirmed facts from
assumptions.

**Evidence:** A problem statement, current-state workflow, stakeholder map,
measurable success criteria, and a clear statement of what should not be
built.

Ask a practitioner to walk through a recent example using synthetic or
appropriately approved records. Record exceptions and decisions alongside
open questions; the person implementing the solution should be able to consult
the people who understand the workflow, including on remote engagements.

### 2. Scope the work and win technical sign-off

**Learn:** Qualify the use case, compare solution options, estimate value and
cost, define a pilot, and explain tradeoffs to a customer's technical and
business decision-makers.

**Practice:** Produce a scoped statement of work, architecture sketch, ROI
assumptions, delivery risks, and pilot plan. Work with the account team to
resolve objections before implementation.

**Evidence:** A customer-ready scope and technical readout that make
acceptance criteria, exclusions, dependencies, and decision owners explicit.

Express the first scope in terms of a user task and its outcome, not only a
list of screens. Check that the selected problem is meaningful to the customer
and achievable within the available platform, access, and delivery capacity.

### 3. Build and connect the Claude solution

**Learn:** Use the Claude API for streaming, structured outputs, vision, and
batch work where appropriate. Engineer prompts and context, measure changes,
and select a model based on task quality, latency, and cost.

Connect the model to client systems using narrow tools with reliable
validation and error handling. Build an MCP server, use RAG with citations
when retrieval is suitable, and query a messy warehouse with SQL. Be able to
explain when a simpler query, deterministic workflow, or source-system change
is a better answer than RAG.

**Practice:** Deliver a vertical slice against approved client interfaces or
data. Begin with read-only operations and include provenance, timeouts, and
useful failure responses.

**Evidence:** A working integration, tool contracts, representative test
cases, a data-flow diagram, and a model/latency/cost comparison.

### 4. Design the agent and prove it works

**Learn:** Write and reason about an agent loop without a framework. Choose
among a deterministic workflow, one agent, or multiple agents. Design context,
memory, and state so the system remains understandable and recoverable.

Build an evaluation set from approved, minimized client examples. Start with
error analysis, measure each change, calibrate an LLM judge against human
labels, and review code you did not write. Threat-model prompt injection,
tool access, sensitive data, and failure paths.

**Practice:** Run offline evaluations and security tests on normal, ambiguous,
unauthorized, and failing cases. Write a post-mortem for a discovered
implementation or evaluation failure.

**Evidence:** Versioned evaluation cases, an error analysis, judge-calibration
notes, threat model, and a release decision tied to explicit criteria.

### 5. Ship, adopt, and hand off

**Learn:** Build the workflow people will use, not just the model call. Cover
the user interface, deployment, observability, change management, ownership,
and rollback.

**Practice:** Build the user-facing screen in React and TypeScript. Ship the
solution in a container with CI that runs relevant evaluations, tracing, and
a rollback path. Work with users to validate the workflow and adoption plan.

**Evidence:** A production or approved pilot deployment, verified security
controls, evaluation and trace views, runbook, rollback instructions, an
executive readout, and a field report for the product team.

Measure delivery, adoption, and outcomes separately. For example, record
whether the workflow was released, whether intended users complete it, and
whether an agreed task metric changed from its baseline. Document the
measurement period, data source, and limitations; do not infer business
impact from user counts alone. Before handoff, ask the receiving owner to
perform a representative operational task using the runbook.

### 6. Capture and test reuse

Identify a delivery pattern that could be useful to another team, such as a
discovery checklist, connector contract, or evaluation case. Separate
customer-specific data, credentials, and business rules from the general
method; obtain approval before sharing any material.

Consider two distinct opportunities: automate a customer's workflow, and
improve how the delivery team performs repeatable work. Start with a
human-reviewed example of the latter before packaging it as instructions or a
skill. A connector supplies access to information or operations; a skill
describes a task. Neither replaces access checks or human review of results.

**Evidence:** A documented reusable asset with a maintenance owner, its
constraints, and a regression example. Ask a second engineer to use it on a
different synthetic or authorized case; record the result and maintenance
cost rather than assuming it is reusable because it exists.

## Engagement two: independent capstone

Lead a second engagement on your own: discover and qualify a problem, agree on
scope, build the Claude-based solution, evaluate it, and present a deployment
and adoption plan. Choose a problem that can be demonstrated safely without
exposing customer data or intellectual property.

The capstone deliverables are:

- A public, open-source project on GitHub, using synthetic or explicitly
  cleared data and code
- A handoff pack with architecture, evaluation results, security decisions,
  runbook, limitations, and next steps
- A demo and executive readout
- A reflection showing what changed between the first and second engagements
- Evidence of whether a reusable asset from the first engagement helped, and
  what it cost to adapt and maintain

## Assessment and credentials

Practice is scored on discovery, scoping, technical sign-off, evaluation, and
executive communication. The program also prepares learners for Claude
**Developer: Foundations** and **Architect: Foundations** certifications.
Preparation is not a guarantee of passing either exam.

For assessment criteria, delivery counts, certification practice resources,
the program certificate, and its intended audience, see the [program
overview](../reference/program-overview.md).

## Cross-stack transfer

The course's hands-on work stays on Claude. The concepts transfer:

- Compare the Claude Agent SDK harness with other agent harnesses.
- Map MCP tools to enterprise gateways and other integration approaches.
- Compare Claude's session behavior with explicit durable workflow state in
  LangGraph.
- Map container, identity, evaluation, and observability needs to platforms
  such as Amazon Bedrock AgentCore Runtime.

Use the [AI engineering frontier](../explanation/ai-engineering-frontier.md)
and its [focused tutorials](index.md) for optional examples on those stacks.
