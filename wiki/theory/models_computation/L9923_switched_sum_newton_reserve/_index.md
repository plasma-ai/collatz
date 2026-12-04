---
name: theory/models_computation/L9923_switched_sum_newton_reserve
title: "A switched sum reserve and its one-switch floor"
desc: "An actual-history sum norm contracts with switch financing and has an all-height zero/one-switch floor, while its global floor remains open."
tags: []
sources: []
id: "L9923"
statement: "On the native arc domains of L9918, let V_B=(|A_B|+2^B)/q^B, Gamma_B=k^5(q/4)^r V_B, and a=(2q+1)/(4q). Then Gamma_next<=a Gamma, J_a(Gamma) is total natural, and it strictly pays exactly when Gamma>1 at its source. The floor Gamma>1 holds at every nonterminal native state with r<=1. If this floor holds at every nonterminal state, then the max floor of L9919 also holds at every nonterminal state. Neither global premise is asserted."
status: "proved"
tier: 0
depends_on: ["L9919"]
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T00:42:45Z
---

# A switched sum reserve and its one-switch floor

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9923_switched_sum_newton_reserve/_proof|_proof]]: An actual-history sum norm contracts with switch financing and has an all-height zero/one-switch floor, while its global floor remains open.

***

**Statement.** On the native arc domains of L9918, let V_B=(|A_B|+2^B)/q^B, Gamma_B=k^5(q/4)^r V_B, and a=(2q+1)/(4q). Then Gamma_next<=a Gamma, J_a(Gamma) is total natural, and it strictly pays exactly when Gamma>1 at its source. The floor Gamma>1 holds at every nonterminal native state with r<=1. If this floor holds at every nonterminal state, then the max floor of L9919 also holds at every nonterminal state. Neither global premise is asserted.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and its
finite checks have not received independent examination or Lean verification.
No all-input Collatz rank is asserted.

**Dependency roles.** [[theory/models_computation/L9919_max_newton_reserve/_index|L9919 supplies the actual Newton recurrence, quantizer criterion and max envelope]].

**How to verify.** Read the proof and run, from the repository root,
`uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/inverse_history/newton_reserves/evidence/main.py`.
The [[research/models_computation/nonlinear_divisibility_reserves/inverse_history/newton_reserves/evidence/_index|evidence contract states its exact finite scope]].

## Roadmap

The stated result is closed at author standing. The
[[research/models_computation/nonlinear_divisibility_reserves/inverse_history/newton_reserves/_index|research sketch identifies the unpaid all-input link]].
