# Enhance the FDE agent skills

Use this guide to improve the portable skills in `.agents/skills/` so they
produce checkable, repository-specific results. The current skills are listed
in [Agent skills](../reference/agent-skills.md).

## 1. Fill gaps in the FDE lifecycle

Add a skill only when a documented workflow has no matching skill. Candidates
and the page each one would build on:

| Proposed skill | Builds on |
| --- | --- |
| `run-discovery-workshop` | [Run a discovery workshop](run-customer-discovery-workshop.md) |
| `design-evaluation-harness` | [Build an AI evaluation harness](../tutorials/build-ai-evaluation-harness.md), `evaluations/` |
| `plan-production-rollout` | [Deploy a production agent](../tutorials/deploy-production-agent.md) |
| `troubleshoot-live-issue` | [Investigate production regressions](investigate-production-regressions.md) |
| `assess-fde-competency` | [Competency matrix](../reference/fde-competency-matrix.md), [assessment rubric](../reference/fde-assessment-rubric.md) |

## 2. Tie each skill to this repository

- Link the skill to the doc, template and `make` target it relies on, for
  example `build-proof-of-concept` to `lab/` and `make lab-smoke`.
- Prefer relative links so tests can resolve them.

## 3. Make the output checkable

Each `SKILL.md` should define:

- A fixed output template, such as a problem statement or a PoC result with a
  pass/fail threshold.
- A short "done when" checklist.
- One worked example. Put longer material in `references/` or `assets/` beside
  the `SKILL.md`.

## 4. Improve triggering

- Start each `description` with "Use when…" and name concrete trigger phrases.
- Keep descriptions from overlapping, for example discovery versus PoC.

## 5. Validate and maintain

- Add a unit test in `tests/unit` that checks every skill has valid
  frontmatter (`name`, `description`), a unique name matching its folder, and
  links that resolve.
- Keep the table in [Agent skills](../reference/agent-skills.md) in sync with
  the folders.
- Try each changed skill on two or three sample prompts and refine it when
  the output drifts from its template.

## Done when

- Every skill has a template, a checklist and a repository link.
- The validation test passes under `make test`.
- `make docs` builds without broken links.
