---
name: theory/models_computation/L9491_mixed_radix_additive_obstruction
title: "Mixed-radix additive costs cannot pay all unit edges"
desc: "Literal cylinder steering, finite-word AP means and periodic-centre bounds exclude every fixed mixed radix and binary-plus-ternary additive sums."
tags: []
sources: []
id: L9491
statement: "Let T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n>1, halted at 1. A radix readout is a finite deterministic automaton accumulating nonnegative real transition and terminal weights on the full canonical LSB-first numeral. No function h in either of the following classes satisfies h(n)-h(T(n))>=n mod 2 for every integer n>1 not divisible by 3: one readout in any fixed radix 2^a*3^b with positive integers a,b; or the sum of one binary and one ternary readout. In particular no nonnegative rational readout in either class is weakly decreasing on all such edges and strictly decreasing on all odd ones."
status: proved
tier: 0
lean: Collatz.L9491.claim
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-11-06T20:43:05Z
---

# Mixed-radix additive costs cannot pay all unit edges

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9491_mixed_radix_additive_obstruction/_proof|_proof]]: Common component means and exact AP-window estimates contradict a literal long odd chain; periodic centres also exclude binary-plus-ternary sums.

[[theory/models_computation/L9491_mixed_radix_additive_obstruction/evidence/_index|evidence/]]: Integer families, AP-window counts and periodic-centre blocks calibrate the analytic proof; native cycles are negative controls.

***

**Statement.** Let T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n>1, halted at 1. A radix readout is a finite deterministic automaton accumulating nonnegative real transition and terminal weights on the full canonical LSB-first numeral. No function h in either of the following classes satisfies h(n)-h(T(n))>=n mod 2 for every integer n>1 not divisible by 3: one readout in any fixed radix 2^a*3^b with positive integers a,b; or the sum of one binary and one ternary readout. In particular no nonnegative rational readout in either class is weakly decreasing on all such edges and strictly decreasing on all odd ones.

**Standing.** Author-recorded, tier 0. The analytic argument is complete as recorded. The declaration named in the `lean:` field, `Collatz.L9491.claim`, exists in the Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no independent whole-statement fidelity audit of that declaration are retained, and no independent adversarial examination is retained, so the tier stays at 0. This is an obstruction to two certificate classes, not a result asserting convergence or divergence.

The [proof](_proof.md) handles arbitrary state structures, different closed components, correlated endpoints and canonical top digits. Its elementary estimates are derived in the proof; no external normality theorem is a premise. The [finite checks](evidence/_index.md) calibrate the formulas and controls, without replacing the limiting argument.

[[research/models_computation/base_six_costs/_index|The affected construction]] retains the conditional natural-tuple implication and the complete arithmetic product. The theorem excludes its additive payment antecedent; nonlinear register readouts remain outside the statement.

## Roadmap

The stated obstruction is closed at author standing. Targeted independent scrutiny should test the component-mean forcing, the two AP-window bounds, and the fixed-denominator-before-long-word order of limits. A paying comparison outside the stated classes remains open.
