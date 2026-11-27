---
name: theory/models_computation/L9493_expanding_register_obstruction
title: "Expanding sequential, positive and diagonal readouts cannot pay the unit edges"
desc: "Regular sublevels and common logarithmic growth exclude three nonlinear rank classes while leaving general nonnegative matrices open."
tags: []
sources: []
id: L9493
statement: "None of the following full canonical LSB-first base-six readouts h satisfies h(n)-h(T(n))>=n mod 2 for every integer n>1 not divisible by 3: (i) a finite deterministic state readout initialized at x=0,p=1, updating x to x+p*w(q,d) and p to lambda(q,d)*p, with fixed nonnegative real digit and terminal weights and every fixed multiplier lambda(q,d)>1, outputting x+p*tau(q); (ii) h(n)=o*M_last*...*M_first*v with a strictly positive integer matrix for each digit and nonzero nonnegative integer initial and output vectors; (iii) the same matrix form with nonnegative integer diagonal digit matrices and nonnegative integer vectors. T is the shortcut map halted at 1. General sparse noncommuting matrices are not excluded."
status: proved
tier: 0
lean: Collatz.L9493.claim
depends_on: [L9491, L9492]
created: 2026-10-28T00:00:00Z
updated: 2026-11-10T01:57:08Z
---

# Expanding sequential, positive and diagonal readouts cannot pay the unit edges

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9493_expanding_register_obstruction/_proof|_proof]]: Regular sublevels and common logarithmic growth exclude three nonlinear rank classes while leaving general nonnegative matrices open.

[[theory/models_computation/L9493_expanding_register_obstruction/evidence/_index|evidence/]]: Literal integer identities and matrix inequalities calibrate the analytic argument.

***

**Statement.** None of the following full canonical LSB-first base-six readouts h satisfies h(n)-h(T(n))>=n mod 2 for every integer n>1 not divisible by 3: (i) a finite deterministic state readout initialized at x=0,p=1, updating x to x+p*w(q,d) and p to lambda(q,d)*p, with fixed nonnegative real digit and terminal weights and every fixed multiplier lambda(q,d)>1, outputting x+p*tau(q); (ii) h(n)=o*M_last*...*M_first*v with a strictly positive integer matrix for each digit and nonzero nonnegative integer initial and output vectors; (iii) the same matrix form with nonnegative integer diagonal digit matrices and nonnegative integer vectors. T is the shortcut map halted at 1. General sparse noncommuting matrices are not excluded.

**Standing.** Author-recorded, tier 0. The [analytic proof](_proof.md) is complete as recorded; independent adversarial examination is absent. The declaration named in the `lean:` field, `Collatz.L9493.claim`, exists in the Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide); it states both digit-order readings of the matrix classes, and its proof uses the Lean proofs of L9491 and L9492. No `Fidelity.lean` pins and no independent whole-statement fidelity audit of that declaration are retained, and the tier stays 0. The [finite calibration](evidence/_index.md) checks identities and controls, not the infinite argument.

[[research/models_computation/base_six_costs/_index|The associated construction]] still seeks universal payment outside the excluded classes. No convergence or divergence conclusion is asserted.

## Roadmap

The three stated exclusions are closed at author standing. Independent scrutiny should examine the uniform last-charge bound, bounded-loss use of L9491, and the logarithmic matrix block estimates. Proper sparse matrix readouts and their correlated cone certificates remain open.
