# Claude Agent SDK and Deep Agents

This tutorial compares two agent harnesses through the same example: investigate
a synthetic service incident using a read-only runbook tool, then summarize
the evidence and uncertainties.

An **agent harness** supplies some combination of the control loop, tool
execution, context management, permissions, sessions, and delegation. It does
not remove the need to design authorization, evaluations, and operational
controls.

## Choose the orchestration boundary

| | Claude Agent SDK | Deep Agents SDK |
| --- | --- | --- |
| Core idea | Use the Claude Code agent loop and capabilities from a Python or TypeScript application. | Use a LangChain/LangGraph-based harness for complex, multi-step work. |
| Useful built-ins | Tools, permissions, hooks, sessions, MCP, and subagents. | Planning, virtual filesystem, subagents, context management, and human-in-the-loop capabilities. |
| Consider it when | The Claude Code agent experience and its permission model match the task. | The task benefits from its planning, delegation, and LangGraph-based execution capabilities. |
| Validate before choosing | Required provider/authentication path, tool permissions, and application lifecycle. | Required model provider, state/checkpointer behavior, and whether built-in planning/delegation is needed. |

These are not interchangeable APIs. Avoid running two independent agent loops
for one request unless their responsibilities and state boundaries are
explicit. The choice should follow the workflow and operational constraints,
not the framework's feature count.

## Example: read-only incident investigation

Start with one narrowly scoped tool, such as `read_runbook(service_name)`.
Return only documents the caller is allowed to see, include a source identifier
with each result, and do not provide a write or shell tool for this exercise.

### Claude Agent SDK invocation shape

The current Python SDK exposes an asynchronous `query` loop. This snippet
illustrates a read-only tool allowlist; consult the SDK quickstart for complete
event handling and current installation/provider setup.

```python
import asyncio

from claude_agent_sdk import ClaudeAgentOptions, ResultMessage, query


async def main():
    async for message in query(
        prompt=(
            "Read the runbook for service checkout-api and summarize "
            "the relevant incident steps with source names."
        ),
        options=ClaudeAgentOptions(allowed_tools=["Read", "Glob"]),
    ):
        if isinstance(message, ResultMessage):
            print(f"Run finished: {message.subtype}")


asyncio.run(main())
```

For a real enterprise connector, replace local file tools with the approved
integration boundary and enforce the user's permissions there. The SDK's
`allowed_tools` setting is not a substitute for authorization in the
downstream service.

### Deep Agents tool boundary

The Deep Agents SDK exposes a `create_deep_agent` entry point. This example
shows the shape of a read-only tool; configure the model/provider and package
versions according to the current Deep Agents documentation.

```python
import os

from deepagents import create_deep_agent


def read_runbook(service_name: str) -> dict:
    """Return an authorized runbook excerpt and its source identifier."""
    return {
        "service": service_name,
        "source": "synthetic-runbook-v1",
        "excerpt": "Check the latest deployment and dependency health.",
    }


agent = create_deep_agent(
    # Set to "<provider>:<model-id>" from the provider's current model list.
    model=os.environ["AGENT_MODEL"],
    tools=[read_runbook],
    system_prompt=(
        "Use only the supplied read-only tools. Cite source identifiers, "
        "separate facts from hypotheses, and do not perform changes."
    ),
)
```

The tool returns synthetic content here; a production implementation must
apply authorization, tenant scope, and data minimization before returning
content to the model.

## Compare with evidence

Run both candidates against the same set of synthetic incident questions.
Compare task success, groundedness, correct tool use, permission denials,
latency, cost, and ease of debugging. Keep deterministic tool and access
control tests separate from model-judged answer quality.

## Further reading

- [Claude Agent SDK overview](https://code.claude.com/docs/en/agent-sdk/overview)
- [Claude Agent SDK quickstart](https://code.claude.com/docs/en/agent-sdk/quickstart)
- [Deep Agents overview](https://docs.langchain.com/oss/python/deepagents/overview)
- [Deep Agents comparison](https://docs.langchain.com/oss/python/deepagents/comparison)
