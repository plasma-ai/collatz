---
name: theory/models_computation/L7742_thue_morse_divisibility_bound
title: "Two-adic product bounds for a Thue-Morse block itinerary"
desc: "An elementary product approximant proves irrationality and an effective finite bound for a fixed bounded-run block code."
tags: []
sources: []
id: "L7742"
statement: "For reduced q=u/v in (0,1), with v odd, beta=v2(u)>0 and v^2<2^(3 beta), the Q_2 value of product over j>=0 of (1-q^(2^j)) is irrational. For the positive g/h subsystem put H=g^3 h, J=g^4 h, P=HJ, Q=JH and choose P or Q according to the binary digit-sum parity of the nonnegative code index. No rational top with a two-adically integral orbit executes this prescribed code or any fixed finite shift indefinitely. The proof gives a computable finite-prefix bound and hence a decreasing exact last-match clock on states retaining a fixed cursor and the position in its block. It does not pay cursor resets or exclude every infinite word in the factor-language closure."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T07:00:00Z"
updated: 2026-10-28T07:27:03Z
---

# Two-adic product bounds for a Thue-Morse block itinerary

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7742_thue_morse_divisibility_bound/_proof|_proof]]: Author-recorded derivation with exact integer guards and scope limitations.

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
