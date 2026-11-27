---
name: theory/models_computation/L7739_partial_theta_irrationality
title: "A two-adic partial-theta irrationality criterion"
desc: "Explicit polynomial approximants separate a quadratic two-adic error from their archimedean denominator height."
tags: []
sources: []
id: "L7739"
statement: "Let q=u/v and z=r/s be reduced positive rationals in (0,1), with v and s odd, beta=v2(u)>0 and gamma=v2(r)>0. If v^2<2^(3 beta), the value in Q_2 of the convergent series sum over n>=0 of q^(n(n-1)/2) z^n is irrational. The proof constructs degree-bounded polynomial approximants with exact nonzero error valuation beta*N*(3N+1)/2+gamma*(2N+1). It does not identify the real and two-adic limits."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T07:00:00Z"
updated: 2026-10-28T07:27:03Z
---

# A two-adic partial-theta irrationality criterion

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7739_partial_theta_irrationality/_proof|_proof]]: Author-recorded derivation with exact integer guards and scope limitations.

***

The [author proof](_proof.md) establishes the stated result at tier 0.
No independent review or formal verification is claimed.

**Evidence.** [[research/models_computation/automatic_order_compatibility/pattern_budgets/evidence/_index|The exact pattern-budget replay]]
checks identities, native guards and finite witnesses. Finite checks do not
certify the general proof or its unproved extensions.

## Roadmap

The stated result has no remaining proof obligation at author standing.
[[research/models_computation/automatic_order_compatibility/pattern_budgets/_index|The all-edge construction]] retains the distinct open
problems of paying arbitrary changes of description and covering all native
edges. No solution of the Collatz conjecture is asserted.
