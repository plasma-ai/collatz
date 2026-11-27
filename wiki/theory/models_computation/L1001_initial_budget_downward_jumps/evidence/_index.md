---
name: theory/models_computation/L1001_initial_budget_downward_jumps/evidence
desc: "Exact return-word, affine-intercept, inverse-selector and finite positive-pair clock checks for the initial-budget theorem."
tags: []
sources: []
created: 2026-10-24T16:31:00Z
updated: 2026-10-24T16:39:41Z
---

# theory/models_computation/L1001_initial_budget_downward_jumps/evidence

[[theory/models_computation/L1001_initial_budget_downward_jumps/_index|..]]

[[theory/models_computation/L1001_initial_budget_downward_jumps/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root as stated on the claim card.
Normal and quick modes have the same complete finite scope. The driver
uses integer arithmetic and explicit Checker failures, so Python
optimization does not remove any obligation.

It reconstructs the two 22-step return words and affine constants;
checks the universal selector's rational coefficient inequality and
integer boundary fixtures through 2^4096; and checks the outward prefixes
and common-odd holding examples at every length 2 through 256. Direct
holding times are compared with v_2(X-Y) for unequal endpoints from 1
through 128, under 3x+1, 3x-1 and 5x+1. The recorded control cycles are
checked literally, including the entry of adjacent starts 4,5 and 12,13.

The infinite descending-selector argument and its contradiction with
quadratic coercivity are analytic. No finite sample establishes them.
