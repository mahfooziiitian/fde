# LangGraph durable state and enterprise context

This tutorial combines two concerns that are often confused:

- **Durable workflow state:** what the agent was doing and how its graph should
  resume after an interruption.
- **Enterprise context:** what information and actions the requesting user is
  authorized to access.

LangGraph checkpointers persist graph state for a thread. MCP standardizes how
an application can connect to external context and tools; MCP does not itself
enforce enterprise authorization.

![An agent runtime uses a model gateway for model access, LangGraph for durable workflow state, and an MCP context layer for authorized enterprise data.](../assets/diagrams/agent-system-map.svg)

## Example: resume a service investigation

Suppose a support investigation retrieves a case, checks service health, and
waits for an operator to approve a response. Persist the graph by thread so it
can resume after approval or process restart.

The following is a persistence seam around an already-defined graph builder.
Use a persistent checkpointer such as PostgreSQL for durable state; an
in-memory saver is suitable for local tests but is lost on process restart.

```python
import os

from langgraph.checkpoint.postgres import PostgresSaver
from langgraph.types import Command

with PostgresSaver.from_conn_string(os.environ["DATABASE_URL"]) as checkpointer:
    checkpointer.setup()
    graph = builder.compile(checkpointer=checkpointer)

    config = {"configurable": {"thread_id": "synthetic-case-42"}}
    graph.invoke(initial_state, config)

    # Resume a graph paused at an interrupt, using the same thread_id.
    graph.invoke(Command(resume={"approved": True}), config)
```

Keep database credentials in a secret manager or approved runtime secret
provider. The `builder`, initial state, and approval node are application
specific; it must define the interrupt that accepts this resume value. Add an
interruption/restart test and make external writes idempotent or
approval-gated.

## Separate the gateways

An **AI gateway** governs model requests: provider routing, model allowlists,
usage limits, budgets, and model-call telemetry. An **enterprise context
layer** governs access to business data and actions: identity propagation,
resource permissions, tenant filtering, and audit records. They can be
implemented by different services.

### Example request flow

For “Which deployment caused this synthetic support case?”:

1. Authenticate the user and resolve their tenant and permissions.
2. The AI gateway routes the model request under the application's model
   policy.
3. The agent requests a deployment lookup through an MCP client.
4. The MCP server checks the user/tenant scope and queries the authorized
   system of record.
5. The tool returns only the permitted fields plus source and timestamp.
6. LangGraph checkpoints the workflow state; the agent cites the returned
   source and reports missing evidence.

An MCP tool contract might be `find_deployments(service, time_range)` returning
deployment IDs, timestamps, and source references. It should not accept a
tenant identifier supplied by the model as proof of authorization; bind access
to the authenticated caller.

## Production checks

- Checkpoints contain only data needed to resume; define retention and access
  policies for persisted state.
- Keep short-term thread checkpoints separate from optional cross-thread
  memory or user preferences.
- Apply authorization at the context/data boundary, not just in prompts.
- Test unauthorized, cross-tenant, stale, and unavailable-source cases.
- Trace model and tool steps while redacting sensitive inputs and outputs.
- Review the current [LangGraph persistence
  documentation](https://docs.langchain.com/oss/python/langgraph/persistence)
  and [MCP specification](https://modelcontextprotocol.io/specification/latest)
  for current APIs and protocol requirements.
