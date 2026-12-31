# Agent skills

This repository includes portable Agent Skills in `.agents/skills/`. Each skill
uses the open `SKILL.md` format and avoids product-specific instructions so the
same workflow can be used by GitHub Copilot and Codex.

| Skill | Use it to |
| --- | --- |
| `discover-customer-problem` | Turn a request into a problem statement, constraints, and measurable outcomes. |
| `plan-learning-roadmap` | Build a staged, hands-on plan for learning a role or technical capability. |
| `build-proof-of-concept` | Test a technical hypothesis with a small, measurable experiment. |
| `prepare-demo-handoff` | Create a reproducible demo runbook and clear handoff. |
| `diataxis-doc-placement` | Classify documentation by user need and place it in the matching Diataxis section. |
| `repository-folder-placement` | Choose file and folder locations that fit the repository's existing structure. |
| `assess-customer-environment` | Use when assessing a customer environment before a pilot. |
| `design-solution-architecture` | Use when designing a solution from a scoped customer workflow. |
| `design-evaluation-harness` | Use when designing labeled evaluation cases and release gates. |
| `plan-production-rollout` | Use when planning a staged release and rollback rehearsal. |
| `troubleshoot-live-issue` | Use when triaging a customer incident with limited visibility. |
| `assess-fde-competency` | Use when scoring an FDE engagement from portfolio evidence. |
| `estimate-business-value` | Use when estimating financial value of an assisted workflow. |
| `review-production-readiness` | Use when reviewing release evidence for a go or hold decision. |
| `measure-customer-adoption` | Use when analyzing eligible workflow usage and rework. |
| `capture-product-feedback` | Use when turning field observations into a product proposal. |
| `conduct-architecture-review` | Use when challenging an existing architecture before technical sign-off. |
| `extract-reusable-pattern` | Use when turning a customer implementation into a reusable component. |

Invoke a skill by name when its workflow fits the task. Skills provide
repeatable guidance; they do not replace the repository's existing engineering
standards or the user's explicit instructions.

To improve these skills, see [Enhance the FDE agent skills](../how-to-guides/enhance-fde-skills.md).
