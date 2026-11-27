---
name: theory/g2_divergence/L9403_binary_macro_filter_width
title: "Integer filters cannot narrow the full binary shadow below twice the threshold"
desc: "For the 243/128 binary-tail shadow and its coset normalization, every integer filter preserving the rational power has torus width at least 2/243."
tags: []
sources: []
id: L9403
statement: |
  Let p=243, q=128, a=q/p. For every infinite binary sequence e
  define h_n=(-e_n+(1-a)*sum_{j>=1}a^(j-1)e_(n+j))/p
  and E_n=(h_n+17+62e_n)/115.
  For an integer polynomial P(X)=sum_{i=0}^d c_i X^i with
  P(p/q)!=0, neither set of torus values sum_i c_i h_i mod1
  or sum_i c_i E_i mod1, as e ranges over all binary sequences,
  is contained in an arc of width less than 2/p.
  The bound is sharp: P=1 for h and P=115 for E attain width 2/p.
  The conclusion concerns the full binary-tail family, not a restricted
  language of infinite ordinary Collatz sources.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T17:00:00Z
updated: 2026-10-28T17:10:19Z
---

# Integer filters cannot narrow the full binary shadow below twice the threshold

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9403_binary_macro_filter_width/_proof|_proof]]: For the 243/128 binary-tail shadow and its coset normalization, every integer filter preserving the rational power has torus width at least 2/243.

***

**Standing.** Author-recorded proof, tier 0. The
[proof](_proof.md) includes wraparound on the circle and the retained
coset. No external small-interval theorem is used as a premise.

**Application boundary.**
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/ge_bin_shadows|The ordinary binary-macro route has a shadow of width $2/243$]],
whereas the compared published theorem requires $1/243$.
This result rules out the stated fixed-linear-filter repair using
only full-tail information. It leaves nonlinear filters and new
restrictions on one ordinary source open.

## Roadmap

The fixed-filter result is proved at author standing.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/evidence/_index|Exact interval-union checks replay annihilating, rescaling and wraparound controls]].
They illustrate the proof and do not substitute for its universal argument.
