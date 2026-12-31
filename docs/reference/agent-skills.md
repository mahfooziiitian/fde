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

Invoke a skill by name when its workflow fits the task. Skills provide
repeatable guidance; they do not replace the repository's existing engineering
standards or the user's explicit instructions.

To improve these skills, see [Enhance the FDE agent skills](../how-to-guides/enhance-fde-skills.md).
