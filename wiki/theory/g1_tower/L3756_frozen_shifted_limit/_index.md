---
name: theory/g1_tower/L3756_frozen_shifted_limit
desc: Every divergent positive ternary shortcut orbit has a finite frozen shifted limit, with an explicit future-minimum tail bound but no asserted Diophantine rate or arithmetic class.
tags: []
sources: []
id: L3756
statement: |
  For a divergent positive shortcut 3x+1 orbit x_t, put y_t=x_t+1,
  o_t=#odd inputs before t, H_t=2^t/3^o_t and Y_t=H_t y_t.
  Let K=8/(1-2^(-1/40)) and m_t=min_(i>=t)x_i. Then m_t tends
  to infinity, Y_t increases to a finite xi_n with
  n+1<=xi_n<=(n+1)exp(K), and
  0<=log(xi_n/Y_t)<=K m_t^(-1/40).
  The complete infinite even-step tail epsilon_t=(xi_n-Y_t)/H_t
  equals sum_(i>=t, x_i even)H_i/H_t and is bounded by
  y_t(exp(K m_t^(-1/40))-1). At an even input its first term is one.
  No H1 assumption is needed. No bound log epsilon_(t+D)=o(o_t),
  algebraicity of xi_n, exclusion of divergent orbits, or claim about
  repeated cycles or the quinary map is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T21:41:17Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L3756_frozen_shifted_limit

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3756_frozen_shifted_limit/_proof|_proof]]: A finite integer-prefix census gives reciprocal summability, convergence of the shifted product, and the precise height-dependent infinite-tail bound.

***

Author-recorded, tier zero. The [proof](_proof.md) includes the finite
distinct-prefix reciprocal estimate and its application to the shifted
coordinate. It imports no unproved H1 phase estimate.

[[theory/spine_potential/L683_garcia_tal_floor/_index|L683 already records full reciprocal summability on divergent ternary orbits]].
That is an alternative input for limit existence. The proof here includes
the quantitative finite-prefix estimate to expose the exact tail scope.
It is the estimate in the preserved L6000 argument within
[[theory/g1_tower/L3195_h1_subpolynomial_carry/_index|L3195's retained reciprocal-bound subject]],
not a claim of novelty for reciprocal summability.

[[theory/g1_tower/L3755_joint_prices_and_signed_relations/_index|L3755 shows why real-small tolls do not by themselves have small Haar-character cost]].
The
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/multiplicative_returns/_index|source-conditioned sketch]]
still needs its signed upper estimate. The Diophantine alternative needs
a normalized tail rate and an arithmetic class for xi_n.

## Verification

The universal conclusion is the proof. Finite product, sum, suffix and
cycle identities are checked by
[[theory/g1_tower/L3755_joint_prices_and_signed_relations/evidence/_index|the joint exact evidence]],
which asserts no infinite divergent example. No independent review is claimed.

## Roadmap

The stated existence and tail bound for the frozen shifted limit are closed at author standing (tier 0; no independent review or Lean formalization). Obtaining either the signed upper estimate in [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/multiplicative_returns/_index|the multiplicative-returns sketch]] or a normalized Diophantine tail rate and arithmetic class for $\xi_n$ remains open.
