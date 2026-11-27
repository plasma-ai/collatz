---
name: theory/models_computation/burst_compression/L9959_bounded_run_macro_sourceful_prices
title: "Complete sourceful prices for two bounded-run grammars"
desc: "Three-step and eleven-step binary grammars have explicit original-prefix affine forms with positive ternary support surplus; nonvanishing remains separate."
tags: []
sources: []
id: L9959
statement: |
  Let the two grammars be GE3={110,101} and GE11={11110111000,11110110100}, with 1 denoting an odd shortcut step. At macro boundaries, zeta=x+1 obeys Q zeta_(i+1)=P zeta_i+e0+Delta s_i, where (P,Q,e0,Delta)=(9,8,4,2) or (2187,2048,2224,128). Put D0=P-Q, C=D0+2 max(e0,e0+Delta), so C=13 or4843, and alpha=5log2(Q)-2log2(PQ+1). On every binary macro tape and at every m>=4 for GE3 or m>=3 for GE11, there exist j in [0,2m] and a nonzero integral constant-window relation gamma of degree T<=2m-j and length L=m+j, using only the original first 3m letters, whose complete original affine pair (A,B), defined in the proof, has A!=0. For any ordinary source following that tape, Q^(T+L) divides A zeta+B. With g=gcd(A,B)>0,a=A/g,b=B/g and M=log2(Q)(T+L)-v2(g), the guaranteed surplus satisfies M-log2(|a|+|b|)>alpha m-log2(2m+1)-log2(CP/D0). Both ternary alpha values are positive. Every hypothetical positive integer orbit in either grammar diverges and has bounded depth, hence has a cofinal present-dominated subsequence. These facts do not imply a zeta+b!=0 for a fixed positive source. For the literal quinary controls, alpha is negative for GE3 but positive for GE11, so the support-price estimate alone does not distinguish the eleven-step ternary and quinary grammars.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T20:00:00Z
updated: 2026-10-28T20:12:04Z
---

# Complete sourceful prices for two bounded-run grammars

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9959_bounded_run_macro_sourceful_prices/_proof|_proof]]: The exact argument, its arithmetic costs and its stated scope.

***

The [proof](_proof.md) retains every original deposit and the entire gcd
valuation. [[theory/g2_divergence/L4395_binary_sourceful_completeness/_index|L4395 provides the constant-window source-factor descent mechanism]];
the constants and threshold are re-derived here rather than transferred by analogy.

[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|GE3 ordinary-integer exclusion]] and
[[theory/models_computation/burst_compression/L9961_eleven_step_binary_macro_exclusion/_index|GE11 ordinary-integer exclusion]] remain open.
The existing [[theory/models_computation/burst_compression/L9949_binary_macro_integer_exclusion/_index|seven-step binary macro exclusion]] remains separate.

**Evidence.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/projected_charts/evidence/_index|Literal block compositions and finite positive-source forms are checked exactly]].
No Z-number bridge is a premise.

## Roadmap

Supply unbounded paid forms nonzero at the same hypothetical fixed positive
source, or a different source-preserving exclusion. A nonzero source
coefficient is already proved and is not that missing step.


**Current standing.** Author-recorded, tier 0. No independent review or uniform conclusion is inferred from the finite checks.
