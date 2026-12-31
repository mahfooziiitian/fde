# Deploy an application-owned agent to AgentCore Runtime

Use AgentCore Runtime when you need to host an agent loop or workflow that your
application owns, such as a LangGraph-backed agent. For a managed,
configuration-based loop where you do not need to own orchestration code,
compare **AgentCore Harness** instead.

AgentCore Harness and custom harness engineering are different concepts:

- **Custom harness engineering:** your code defines the agent's loop, tools,
  permissions, and workflow.
- **AgentCore Harness:** a managed, configuration-driven loop.
- **AgentCore Runtime:** hosts your application code and its framework in a
  managed runtime.

See the [AWS AgentCore developer guide](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html)
for current service capabilities.

## Example: promote a support-investigation agent

The example promotes a read-only local prototype to a controlled development
deployment. It uses a custom loop, LangGraph for workflow state, and a
permission-checked context adapter. It does not imply the prototype is
production-ready.

## Deployment path

1. **Confirm the workload and trust boundaries.** Identify users, data
   classifications, required tools, state retention, and expected traffic.
2. **Choose the Runtime protocol before building the image.** Match the
   protocol to the client boundary and verify its current container contract.
3. **Package the application.** Build an ARM64 image that satisfies the
   selected protocol's startup, health, port, and graceful-shutdown
   requirements.
4. **Configure identity and access.** Use a least-privilege runtime execution
   role with the appropriate trust conditions. Require an authorizer for
   production invocation; scope network access to required dependencies.
5. **Handle secrets and telemetry.** Retrieve secrets at runtime rather than
   placing them in environment variables. Encrypt and set retention for logs;
   remember that runtime request/response payloads may be logged automatically.
   Redact sensitive fields before exporting traces or evaluation data.
6. **Create and verify the Runtime endpoint.** Wait for the endpoint to report
   ready and confirm its health before invoking it.
7. **Validate and release gradually.** Test authentication, tool permissions,
   state recovery, latency, failures, and evaluation criteria. Preserve a
   known-good image and document rollback.

The exact protocol endpoints, configuration fields, regions, and API names
change over time; use the current AWS documentation before implementing a
deployment.

## Operations example

For a traceable investigation, record a correlation ID, model and prompt
version, tool names, step durations, and evaluation outcome. Do not log raw
credentials or unredacted customer content. Configure alarms for runtime
errors and latency, and test that a failed deployment can be rolled back.

If LangGraph owns workflow checkpoints, treat those checkpoints separately
from optional AgentCore Memory. Define retention, encryption, and access
controls for each store.

When using AgentCore Evaluations, verify the current OpenTelemetry attribute
requirements. The evaluation pipeline needs agent input, output, tool-call
details, and per-step latency; scrub sensitive values before exporting traces.

## Further reading

- [Amazon Bedrock AgentCore](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html)
- [FDE and AI Architect roadmap](fde-ai-architect-agent-roadmap.md)
- [Responsible agent engineering](../how-to-guides/responsible-agent-engineering.md)
