---
name: theory/models_computation/L8431_overlapping_phase_cycle_surgery
desc: "Two families of overlapping actual-source means pay every strict phase height, with an explicit closing divisor and phase-separation hypotheses."
tags: []
sources: []
id: L8431
statement: "Fix a positive ordinary integer T_q cycle, q positive and odd, with whole maximum M, primitive period p, displayed type (N,K), and two actual tracks at shifts 0,d. Over r>=1 complete source windings suppose a schedule consists of common letters and one of two fixed-j move families: (A) inputs 10^(2j),0^(2j)1, output 0^j10^j and weights 2^j:1; or (B) inputs 1^(2j)0,01^(2j), output 1^j01^j and weights 3^j:2^j, where j>=1. Let L be the sum of the weights. If gcd(L,2^(rN)-3^(rK))=1 and d is neither 0 nor -2j modulo p in A, or neither 0 nor 2j modulo p in B, the output is a positive ordinary integer T_q cycle of strictly smaller whole maximum. For q=1 and a nonterminal source the output is nonterminal. Family A at j=1 or 3 needs no additional determinant guard. Universal occurrence is not asserted."
status: proved
tier: 0
depends_on: [L8432]
created: 2026-10-28T08:23:24Z
updated: 2026-10-28T08:23:24Z
---

# theory/models_computation/L8431_overlapping_phase_cycle_surgery

[[theory/models_computation/_index|..]]

[[theory/models_computation/L8431_overlapping_phase_cycle_surgery/_proof|_proof]]: Carry identities and convex combinations of separated actual source rows give complete strict whole-maximum descent.

[[theory/models_computation/L8431_overlapping_phase_cycle_surgery/evidence/_index|evidence/]]: Public exact checks of actual-source carry means, all stated peak coefficients, complete cyclic witnesses, and finite counterexamples.

***

## Roadmap

The [proof](_proof.md) pays peaks with different actual source phases.
The schedule may overlap along the source and is not the consecutive-core
layout of L8429. Its denominator and every native branch are supplied by
[[theory/models_computation/L8432_cyclic_mean_integrality/_index|the closed-source weighted-mean law]].
The conditional theorem is complete; a universal schedule supplier is
open in the
[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/overlapping_means/_index|overlapping-phase sketch]].

## Evidence and standing

Author-recorded, tier 0. No independent review is claimed. The
[evidence](evidence/_index.md) checks peak coefficients for j=1 through
10, complete cyclic witnesses, phase-coincidence and unpaid-divisor
controls. The written identities prove the full j range.
