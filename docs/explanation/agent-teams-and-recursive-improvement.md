# Agent teams and bounded improvement

Use multiple agents or an improvement loop only when they address a measured
need. More agents do not automatically mean better quality: delegation adds
latency, cost, coordination, and additional trust boundaries.

## Team, swarm, and fleet

The terms are used inconsistently across products. This guide uses these
working distinctions:

- **Team:** a defined set of agents with assigned roles, usually coordinated
  by a supervisor or workflow.
- **Swarm:** a more dynamic pattern where agents can discover or delegate work
  among peers. It needs stronger controls for loops, duplicate work, and
  conflicting conclusions.
- **Fleet:** many deployed agents managed as operational resources: identity,
  versions, ownership, access, health, evaluation, and lifecycle matter as
  much as individual task execution.

Choose a single agent or deterministic workflow when one loop can handle the
task. A team is useful when work can be split into independent pieces and
checked in parallel. A fleet is an operations and governance problem, not
simply a large team.

## Example: investigate a service-impact question

For “Which customers may be affected by this release?”, a bounded team could
use:

1. A supervisor to define the subquestions and collect evidence.
2. A read-only release researcher to retrieve deployment metadata.
3. A read-only service researcher to retrieve ownership and dependency data.
4. An evidence reviewer to check citations, time ranges, and missing records.
5. A final response step that reports uncertainty and requests human review
   before any customer notification or change.

Give each worker only the tools and data it needs. Keep external writes behind
an explicit approval gate. Use typed task inputs and outputs so a worker
cannot silently broaden another worker's assignment.

![A supervisor delegates scoped read-only work to specialist agents, checks results, and gates consequential actions for human approval.](../assets/diagrams/agent-team-pattern.svg)

Before adding another agent, compare the single-agent baseline with the team
on the same evaluation cases. Measure end-to-end success, factual grounding,
tool errors, latency, cost, and review burden. Keep the team only if it
improves the target outcome enough to justify the extra complexity.

## Recursive self-improvement without uncontrolled self-modification

Treat “self-improvement” as a controlled engineering loop. The agent can
identify failure patterns and propose a change to a prompt, tool description,
workflow, or evaluation set. It should not silently rewrite its own deployed
code, permissions, or production instructions.

![An evidence-driven development loop evaluates changes before deployment and feeds failures back into discovery.](../assets/diagrams/adlc-evaluation-loop.svg)

### Example improvement loop

1. A sampled trace shows the agent chose the wrong read-only tool for a known
   request type.
2. An engineer labels the failure and checks whether the tool description,
   routing logic, source data, or model behavior caused it.
3. The system proposes a narrow change, such as a clearer tool description or
   an additional regression case.
4. Run the candidate against a fixed offline suite, including denied-access,
   ambiguous, and adversarial cases.
5. A reviewer approves the versioned change; deploy gradually and compare
   quality, latency, and cost.
6. Roll back if agreed release criteria regress.

Do not let a production agent modify its evaluator to make its own score look
better. Keep evaluator changes, agent changes, and evaluation data versioned
and reviewed independently. Separate online suggestions from deployment
authority.

## When to stop

Prefer the simpler architecture when:

- Delegated tasks share state or depend heavily on each other's output.
- Tool or data permissions cannot be isolated per role.
- The task has a clear deterministic sequence.
- Evaluation cannot distinguish a real improvement from random variation.
- The added latency, cost, or operational ownership is not acceptable.

For implementation examples, see the [Claude Agent SDK and Deep Agents
tutorial](../tutorials/claude-agent-sdk-and-deep-agents.md) and the [evaluation
and security guide](../how-to-guides/responsible-agent-engineering.md).
