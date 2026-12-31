---
name: repository-folder-placement
description: Use when creating or moving files and deciding the right repository directory, folder boundaries, or structural organization.
---

# Place files in the repository

Follow the repository's actual structure and tooling conventions. Choose a
location based on what owns the file and how it is used, not on a preferred
universal folder layout.

## Workflow

1. Inspect nearby files and the repository tree, then check relevant
   configuration such as build rules, test discovery, documentation settings,
   and import paths.
2. Identify the file's purpose, consumers, and lifecycle. Place it beside the
   code or content that owns it when that is the established pattern.
3. Prefer an existing directory if it clearly fits. Create a new directory
   only when it represents a meaningful, cohesive boundary or when multiple
   related files need a home.
4. Keep production code, tests, documentation, examples, generated output, and
   configuration in the locations already used by the project. If the project
   has no convention, choose a simple structure and explain the choice.
5. When moving a file, find and update imports, links, configuration, scripts,
   and other references that depend on its old path.
6. Run focused checks that exercise path-sensitive behavior, such as tests,
   documentation builds, or configured lint/build commands.

## Guardrails

- Do not create speculative empty folders or reorganize unrelated files.
- Do not add a folder solely because a file type could fit there; prioritize
  ownership and usage.
- Avoid duplicate copies of source content. Use a single canonical location
  and link to it where possible.
- Preserve repository-specific naming and casing conventions.
- Summarize new or changed paths and mention any remaining path references that
  could not be verified.

## Output for the [repository exercise](../../../docs/explanation/support-desk-architecture.md)

Owning component, path, affected references and focused check.

## Example

**Prompt** — Where does the import retry test belong?

Place the isolated fake-page test beside tests/unit/test_connector.py.

## Done when

- [ ] The chosen path follows nearby conventions and tests discover it.
