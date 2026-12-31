# Compliance and data privacy for FDEs

FDEs handle customer data in regulated settings, so privacy and compliance
shape design from discovery onward. This page explains the concepts; it is not
legal advice. Confirm obligations with the customer's legal and security teams.

## Why it matters

AI deployments add new risks: personal data in prompts and logs, data sent to
third-party model providers, outputs that are hard to explain, and automated
actions with real consequences.

## Questions to ask early

- What data is involved, and is any of it personal, financial, health, or
  otherwise sensitive?
- Which regulations or policies apply (for example GDPR for personal data of
  people in the EU, or sector rules in finance and healthcare)?
- Where must data reside, and who may process it? Is a model provider an
  approved processor?
- How long may data and logs be retained, and how are deletion requests met?
- Who approves the solution, and what evidence do they need?

## Design principles

- **Data minimization:** send only what the task needs; redact or pseudonymize
  where possible.
- **Purpose limitation:** use data only for the agreed purpose.
- **Least privilege and tenant isolation:** enforce access on the server side.
- **Auditability:** keep sanitized records of who did what and which version
  of a model, prompt, or rule produced an output.
- **Human oversight:** require approval for consequential actions.
- **Synthetic or approved data** for development and evaluation.

## Evidence to prepare

Data-flow diagram, data inventory, retention and deletion approach, access
model, subprocessor list, risk register, and evaluation results covering
sensitive cases.

See [Responsible agent engineering](../how-to-guides/responsible-agent-engineering.md)
for the technical checklist.
