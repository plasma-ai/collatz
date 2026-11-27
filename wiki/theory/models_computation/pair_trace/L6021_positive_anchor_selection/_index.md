---
name: theory/models_computation/pair_trace/L6021_positive_anchor_selection
desc: "A first completion crossing need not supply any positive ternary anchor that clears to an integer before its match with the actual orbit ends."
tags: []
sources: []
id: L6021
statement: |
  For the shortcut 3x+1 map, let n and n+delta be positive integers
  with delta>=1. Write X_s=T^s(n), Y_s=T^s(n+delta),
  A_s=3^O_s/2^s and B_s=3^P_s/2^s, where O_s and P_s
  count odd steps. Suppose t is the first time with
  X_t/A_t>(Y_t+1)/B_t and A_s>=1 for 0<=s<=t.
  Put d=P_t-O_t, g=3^d and K=gX_t-Y_t; these satisfy d>=1,K>=2.
  Then there exists an integer 1<=c<K such that the rational
  rho=(K-c)/g reaches an integer in at most v_2(Y_t+c)
  iterations. The rational shortcut map uses the parity of the
  reduced numerator, whose denominator is odd.
status: refuted
tier: 0
depends_on: []
created: 2026-10-26T22:10:27Z
updated: 2026-10-26T22:18:00Z
---

# theory/models_computation/pair_trace/L6021_positive_anchor_selection

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6021_positive_anchor_selection/_refutation|_refutation]]: An exact time-37 crossing defeats every positive anchor; a modular selector and a zero-root construction isolate the remaining coverage problem.

[[theory/models_computation/pair_trace/L6021_positive_anchor_selection/evidence/_index|evidence/]]: Exact positive-anchor counterexample, modular selector and zero-root repair.

***

The [refutation](_refutation.md) fixes one positive integer and
exhausts its four available positive anchors. The failure occurs
while the original coefficient prefix is noncontracting.
It persists on a full binary cylinder.

The same page proves the exact modular selection criterion and
a negative zero-anchor repair on a narrower cylinder. The repair
does not force contraction on every source.

## Verification

Author-recorded refutation, tier 0; no independent review or Lean
proof. The [evidence](evidence/_index.md)
checks the first crossing, all four reduced denominators, the
counterexample cylinder, and its time-42 repair. Its documented
command runs from the repository root.

## Roadmap

The universal positive-anchor assertion is false. Adaptive
negative anchors and entirely different incoming words remain
available in the [[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/joint_anchor_returns/_index|joint-return construction]].
This refutes neither all-start JOIN nor first-gain existence.
