---
name: theory/models_computation/L7715_dense_word_readout_balances
title: "Exact balances against dense word readouts"
desc: "Let Phi(n) contain transition counts and the final-state indicator of the 20916-state reachable product of the two dense quotient tables in L7710, on canonical MSB-first ternary n>1, and set Phi(1)=0. No finite lexicographic tuple of signed real linear readouts of Phi strictly decreases on all ternary-unit shortcut edges. After adjoining v2(n), v2(n+1), v2(n+10) and binary length, with all features zero at one, the same exclusion holds whenever each coordinate coefficient on v2(n) is nonnegative; all other coefficients may be signed."
tags: []
sources: []
id: L7715
statement: "Let Phi(n) contain transition counts and the final-state indicator of the 20916-state reachable product of the two dense quotient tables in L7710, on canonical MSB-first ternary n>1, and set Phi(1)=0. No finite lexicographic tuple of signed real linear readouts of Phi strictly decreases on all ternary-unit shortcut edges. After adjoining v2(n), v2(n+1), v2(n+10) and binary length, with all features zero at one, the same exclusion holds whenever each coordinate coefficient on v2(n) is nonnegative; all other coefficients may be signed."
status: proved
tier: 0
depends_on: ["L7710"]
created: 2026-10-27T17:50:00Z
updated: 2026-10-27T17:43:54Z
---

# Exact balances against dense word readouts

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7715_dense_word_readout_balances/_proof|_proof]]: Exact arguments and the scope of the finite certificates.

***

Author-recorded, tier 0. No independent examination or Lean proof is claimed.

[[theory/models_computation/L7710_exact_minplus_word_quotients/_index|L7710 supplies the exact dense quotient tables]]; the proof permits new arbitrary readout weights on their product.

The [proof](_proof.md) gives the argument. The shared
[[research/models_computation/automatic_order_compatibility/invariants_and_budgets/evidence/_index|exact executable evidence]] checks the finite inputs.

## Roadmap

These scoped statements are closed at author standing. The
[[research/models_computation/automatic_order_compatibility/invariants_and_budgets/_index|global comparison construction]] remains open.
