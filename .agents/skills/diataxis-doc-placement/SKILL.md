---
name: diataxis-doc-placement
description: Use when creating, moving, or organizing documentation and deciding which Diataxis category and documentation path best fit its purpose.
---

# Place documentation with Diataxis

Classify documentation by the reader's need before choosing its filename or
location. Use the repository's existing documentation structure and navigation
as the source of truth; do not impose a new layout when a suitable one already
exists.

## Choose the Diataxis category

- **Tutorials** guide a learner through a first experience. They are
  learning-oriented and provide a safe, successful path.
- **How-to guides** help a reader complete a specific task. They are
  goal-oriented and assume some familiarity with the subject.
- **Reference** documents describe facts, interfaces, options, or behavior.
  They are information-oriented and should be accurate and easy to look up.
- **Explanation** documents build understanding of concepts, context, design,
  or tradeoffs. They are understanding-oriented rather than procedural.

Do not categorize by file format, author, or technology. If a document serves
multiple needs, split it into focused documents where practical and cross-link
them. Keep each page focused on one primary reader need.

## Choose the location

1. Inspect the existing docs tree, site configuration, navigation, and nearby
   pages.
2. Reuse an established section and naming pattern when it matches the
   document's purpose.
3. If the documentation has no established category layout, use clear,
   consistent sections such as `tutorials/`, `how-to-guides/`, `reference/`,
   and `explanation/`.
4. Put the page in the section matching its primary Diataxis category. Keep
   filenames descriptive, concise, and consistent with neighboring pages.
5. Add or update the documentation site's navigation and relevant cross-links.
   Verify all referenced paths resolve.

## Before finishing

Report the selected category and path when the placement is non-obvious. Avoid
moving unrelated pages or creating empty category folders. Preserve existing
links or update them when moving a page.

## Output for the [repository exercise](../../../docs/tutorials/index.md)

Reader intent, category, path, links and validation.

## Example

**Prompt** — Where does a first guided lookup belong?

Place it under tutorials and link the API contract as reference.

## Done when

- [ ] The page appears in navigation and its section index.
