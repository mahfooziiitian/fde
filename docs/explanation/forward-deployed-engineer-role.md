# What is a Forward Deployed Engineer?

A Forward Deployed Engineer (FDE) is an engineer who works directly with
customers to implement and improve technical systems within their workflows,
infrastructure, and business constraints. The work connects a product or
technical capability to a customer's actual problem.

An FDE may write production code, integrate APIs and data, investigate
operational failures, and work with customer teams on adoption. Product and
backend engineers can do these things too: the distinction is the FDE's
close involvement in a particular customer's deployment and the feedback
they bring back to the product team. Titles and responsibilities vary.

## What the work involves

| Responsibility | Example |
| --- | --- |
| Discover and design | Interview users and technical owners; turn a vague request into a scoped problem with measurable success criteria. |
| Develop and integrate | Build an API connector or workflow using approved data and existing customer systems. |
| Deploy and operate | Help turn a prototype into a tested, observable deployment with owners, access controls, and a rollback plan. |
| Troubleshoot | Investigate production errors, data or schema mismatches, and performance issues with the appropriate customer operators. |
| Collaborate | Explain technical tradeoffs to stakeholders and share recurring deployment issues with the product team. |
| Enable and hand off | Train users and operators, document the workflow, and agree on support and ownership. |

Responsibility is not necessarily unilateral authority. Production changes,
security decisions, and customer data access require the relevant customer's
approval and participation from their system owners.

## Continuity from discovery to delivery

The FDE connects three kinds of work: understanding a customer's problem,
deciding which part is worth solving, and engineering a solution. Staying
involved across these activities helps preserve the exceptions, approval
rules, and operational constraints that can be lost in handoffs. Specialists
are still essential when a decision requires deeper domain, security, or
technical expertise.

For example, a request for a faster reporting screen might turn out to be a
problem with inconsistent upstream data. Observing the people who prepare and
use a report can reveal whether changing the data flow, rather than the screen,
is the more useful first step. Agree on a scope that is both valuable to the
customer and feasible with the available team and platform.

Forward deployment means proximity to the problem, not necessarily a permanent
onsite presence. Remote teams need deliberate access to users, approved
workflow walkthroughs, and a shared record of decisions so the people building
the system understand the reason behind the requirements.

## Customer outcomes and reusable foundations

The immediate goal is a useful customer result. A delivery team can also
improve its shared platform by identifying patterns that recur across
engagements, such as a connector interface or an evaluation procedure. Keep
customer credentials, data, and local rules within their authorized boundary;
assign an owner to any shared component and verify that another team can use
it before counting it as reusable.

This distinction also applies to measurement: the number of features shipped,
the number of people using them, and a change in business outcomes are
different signals. Agree on a baseline and measurement method with the
customer instead of treating usage or a successful demo as proof of impact.

## Why the role matters for AI

An AI demo can be convincing without working reliably inside an organization.
Customers may need the solution to integrate with existing APIs, legacy
systems, proprietary data, access policies, and operational processes. The
FDE helps the teams decide where an AI model is useful, measure its impact,
and operate the resulting system safely.

Typical work includes connecting models to approved data, optimizing
latency and cost, evaluating outputs, redesigning workflows, and relaying
real-world failure cases to product and research teams. Security and
compliance are shared responsibilities: involve the customer's security,
privacy, and legal owners rather than treating an implementation as compliant
simply because it follows a checklist.

## Skills and career tradeoffs

The role combines software engineering, problem-solving under ambiguity,
communication, business awareness, and ownership. Breadth helps with discovery
and integration, while sufficient depth is needed to debug and ship safely.
The [skills reference](../reference/fde-ai-architect-skills.md) maps those
capabilities to portfolio evidence.

The work can offer variety, customer exposure, and paths into technical
leadership, architecture, product, or entrepreneurship. It can also involve
ambiguous requirements, competing priorities, production pressure, and travel
or on-site work. Compensation, travel, and career progression vary by
employer, location, and experience; evaluate current job-specific information
rather than assuming a universal range.

## From learning to practice

Use the [foundations learning path](../tutorials/fde-foundations-learning-path.md)
to build the necessary technical judgment. Apply it in the
[customer-engagement roadmap](../tutorials/fde-ai-architect-agent-roadmap.md):
discover a problem, build and evaluate a solution, then deploy, support
adoption, and hand off.

## Further reading

- Adnan Masood, [Forward Deployed Engineer — Role, Skills, and Delivery Model](https://medium.com/@adnanmasood/forward-deployed-engineer-role-skills-and-delivery-model-51a30431b07b)
  (2026), for a practitioner's perspective on continuity, customer adoption,
  shared platforms, and delivery practices.
