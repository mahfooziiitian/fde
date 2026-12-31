# AI engineering frontier

This collection turns current agent-engineering topics into practical study
paths. It extends the [FDE and AI Architect roadmap](../tutorials/fde-ai-architect-agent-roadmap.md):
the roadmap provides the sequence; these pages add examples, tradeoffs, and
diagrams.

The central architectural idea is to keep the agent loop, model access,
enterprise context, durable state, and evaluation observable as separate
responsibilities. They can be combined in different products, but they are not
the same capability.

![Reference architecture separating the user application, agent runtime, model gateway, LangGraph state, MCP context, enterprise systems, and evaluation controls.](../assets/diagrams/agent-system-map.svg)

## Topic map

| Development | Practical question | Guide |
| --- | --- | --- |
| Harness engineering | How do I bound and observe the agent's tool-use loop? | [Agent teams and improvement loops](agent-teams-and-recursive-improvement.md) |
| Local inference and free models | When does a local/open-weight model make sense, and what does “free” mean? | [Local inference tutorial](../tutorials/local-inference-and-open-models.md) |
| Agent teams, swarms, and fleets | When is delegation worth its coordination cost? | [Agent teams and improvement loops](agent-teams-and-recursive-improvement.md) |
| Claude Agent SDK and Deep Agents | Which harness fits the task and operating model? | [Harness comparison and example](../tutorials/claude-agent-sdk-and-deep-agents.md) |
| Recursive self-improvement | How can an agent improve from evidence without changing itself unsafely? | [Agent teams and improvement loops](agent-teams-and-recursive-improvement.md) |
| Employer-facing skills | What should an FDE or AI Architect be able to demonstrate? | [Skills and portfolio evidence](../reference/fde-ai-architect-skills.md) |
| Durable state with LangGraph | How can a workflow resume safely after interruption? | [LangGraph and enterprise context](../tutorials/langgraph-enterprise-context.md) |
| AI gateways and enterprise context layers | How should model traffic and enterprise data access be governed? | [LangGraph and enterprise context](../tutorials/langgraph-enterprise-context.md) |
| Responsible AI, security, and guardrails | What controls and tests belong before deployment? | [Responsible agent engineering](../how-to-guides/responsible-agent-engineering.md) |
| Agents on Amazon Bedrock AgentCore | How does application-owned agent code reach a managed runtime? | [AgentCore Runtime tutorial](../tutorials/agentcore-runtime.md) |
| Evals and observability | How do we measure quality and diagnose production behavior? | [Responsible agent engineering](../how-to-guides/responsible-agent-engineering.md) |

## A practical progression

Start with one user problem and a small, read-only agent. Run a local model to
learn the request/response path, then compare a harness such as the Claude
Agent SDK or Deep Agents. Add an enterprise context boundary only after the
user identity and data permissions are understood. Add durable workflow state
when the task must survive interruptions. Evaluate each change before
expanding access, traffic, or autonomy.

“Exciting” is not the same as production-ready. Open model weights can have
license and operating costs; multi-agent patterns add coordination and failure
modes; self-improvement should propose measured changes rather than silently
rewrite a live agent. Use the linked guides to test these ideas against a real
requirement.

## Keep product details current

Agent SDKs, model catalogs, MCP capabilities, and cloud services change
quickly. The examples distinguish concepts from version-sensitive setup. Check
the linked official documentation and each model's license before adopting an
implementation.
