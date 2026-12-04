---
name: theory/models_computation/L9920_conditional_newton_clock_bounds
title: "Conditional common bounds for the signed GE clock"
desc: "Three explicit actual-history floor hypotheses imply uniform lower bounds for the signed inverse-history clock, including terminal boundary allowances."
tags: []
sources: []
id: "L9920"
statement: "For the GE arc coset, let NF denote Gamma>1 at every nonterminal state for L9923, MF denote G>1 there for L9919, and HA denote M_B>=4*2^B there. Respectively, NF implies R_*(t)>-642, MF implies R_*(t)>-745, and HA implies R_*(t)>-1174 for every ordinary positive integer t, where R_* is the signed inverse-history clock of L9907. None of NF, MF or HA is asserted globally."
status: "proved"
tier: 0
depends_on: ["L9907", "L9919", "L9923"]
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T00:44:57Z
---

# Conditional common bounds for the signed GE clock

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9920_conditional_newton_clock_bounds/_proof|_proof]]: Three explicit actual-history floor hypotheses imply uniform lower bounds for the signed inverse-history clock, including terminal boundary allowances.

***

**Statement.** For the GE arc coset, let NF denote Gamma>1 at every nonterminal state for L9923, MF denote G>1 there for L9919, and HA denote M_B>=4*2^B there. Respectively, NF implies R_*(t)>-642, MF implies R_*(t)>-745, and HA implies R_*(t)>-1174 for every ordinary positive integer t, where R_* is the signed inverse-history clock of L9907. None of NF, MF or HA is asserted globally.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and its
finite checks have not received independent examination or Lean verification.
No all-input Collatz rank is asserted.

**Dependency roles.** [[theory/models_computation/L9907_integer_switch_clock/_index|L9907 supplies the signed clock and its native edge debit]]. [[theory/models_computation/L9919_max_newton_reserve/_index|L9919 supplies the max envelope and actual-root convention]]. [[theory/models_computation/L9923_switched_sum_newton_reserve/_index|L9923 supplies the sum floor and its contraction]].

**How to verify.** Read the proof and run, from the repository root,
`uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/inverse_history/newton_reserves/evidence/main.py`.
The [[research/models_computation/nonlinear_divisibility_reserves/inverse_history/newton_reserves/evidence/_index|evidence contract states its exact finite scope]].

## Roadmap

The stated result is closed at author standing. The
[[research/models_computation/nonlinear_divisibility_reserves/inverse_history/newton_reserves/_index|research sketch identifies the unpaid all-input link]].
