# Enhance the FDE agent skills

Use this guide to improve the portable skills in `.agents/skills/` so they
produce checkable, repository-specific results. The current skills are listed
in [Agent skills](../reference/agent-skills.md).

## 1. Fill gaps in the FDE lifecycle

Check the [skill catalog](../reference/agent-skills.md) first. The catalog
includes environment assessment, architecture, evaluation, rollout, incident
response, adoption, feedback, reuse and competency assessment. Extend an
existing workflow when the desired result and evidence are the same.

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

- Run `tests/unit/test_skills.py` to check every skill has valid
  frontmatter (`name`, `description`), a unique name matching its folder, and
  links that resolve.
- Keep the table in [Agent skills](../reference/agent-skills.md) in sync with
  the folders.
- Try each changed skill on two or three sample prompts and refine it when
  the output drifts from its template.

## Done when

- Every skill has a template, a checklist and a repository link.
- The validation test passes under `make test`.
- `make docs-build` builds without broken links.
