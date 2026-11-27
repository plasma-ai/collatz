---
name: theory/models_computation/L7738_rapid_run_height_budget
title: "A natural rank for sufficiently rapid run-length changes"
desc: "Integer size and literal divisibility jointly pay unbounded increases of the J-run parameter under an explicit guard."
tags: []
sources: []
id: "L7738"
statement: "For H=g^3 h and J=g^4 h in the positive g/h subsystem, put ell(A)=floor(log2(A+144)). The natural rank R(A,m)=max(0,ell(A)-24m+24) strictly decreases on every enabled rewrite (A,m)->(H(J^m(A)),mprime) with positive integers A,m and mprime>=m+ceil(m/63). The guard J^m being enabled guarantees that the source rank is positive. No payment for arbitrary changes of m or resets of this augmented state is asserted."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T07:00:00Z"
updated: 2026-10-28T07:27:03Z
---

# A natural rank for sufficiently rapid run-length changes

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7738_rapid_run_height_budget/_proof|_proof]]: Author-recorded derivation with exact integer guards and scope limitations.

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
