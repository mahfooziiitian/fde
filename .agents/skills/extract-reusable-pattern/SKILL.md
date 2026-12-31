---
name: extract-reusable-pattern
description: Use when turning a customer implementation into a reusable component.
---

# Extract reusable pattern

Separate invariants from customer-specific configuration and rights. Ask another engineer to apply the contract to a second synthetic case. Measure adaptation effort.

Consult the [repository guide](../../../docs/how-to-guides/productize-customer-solution.md). Label simulated evidence and leave unavailable observations unknown.

## Output

Contract, exclusions, second use, adoption cost and maintenance owner.

## Example

**Prompt** — Can ticket deduplication transfer to manufacturing?

Test the delivery key with a revision identifier and keep domain mappings separate.

## Done when

- [ ] Reuse has evidence from another workflow or is labeled hypothetical.
