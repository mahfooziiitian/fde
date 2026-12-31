# Deploy a production agent

Start with the [runnable desk and MCP exercise](guided-support-pilot.md).
Use the [private Fargate rehearsal](../how-to-guides/deploy-private-desk.md)
to practice releasing the rules baseline. Keep live model access and
enterprise authentication separate until their release checks pass.

A path from a working prototype to a supported agent. It is a sequence of
gates, not a single platform; the hosting target is chosen last.

1. **Fix the scope.** One workflow, named users, read-only tools first and a
   manual fallback. Record the success metric and baseline.
2. **Pass the evaluation gate.** The
   [evaluation harness](build-ai-evaluation-harness.md) shows no cross-boundary
   answers and meets the agreed accuracy and deferral rates.
3. **Secure it.** Server-side authorization, least privilege, secrets from a
   store, sanitized telemetry and human approval for consequential actions.
   See [Responsible agent engineering](../how-to-guides/responsible-agent-engineering.md).
4. **Package reproducibly.** Pinned dependencies and image, infrastructure as
   code (see `infrastructure/`) and a health or readiness probe.
5. **Choose the runtime.** Self-hosted containers, or
   [AgentCore Runtime](agentcore-runtime.md) for application-owned agent code.
6. **Release in stages.** Pilot group, go/no-go criteria and a rehearsed
   rollback. Use the [readiness checklist](../reference/production-readiness-checklist.md).
7. **Operate.** Alerts, cost limits and an owner. When behavior changes, use
   [Investigate production regressions](../how-to-guides/investigate-production-regressions.md).
8. **Hand off.** Runbook, evaluation set and ownership, as in
   [Enable customer teams](../how-to-guides/enable-customer-teams.md).
