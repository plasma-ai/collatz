---
name: theory/g2_divergence/L10273_finite_pair_weight_search
title: Complete finite search for useful dyadic prefix pairs
desc: Explicit two-sided cutoffs contain every dyadic weight whose nonzero original pair reaches a given positive quality.
tags: []
sources: []
id: L10273
statement: |
  Use the actual positive original prefixes and the notation of L4913.
  For E != 0 let Q be the primitive quality there. Put L=N_j-N_i,
  v_i=v2(X_i), v_j=v2(X_j), and fix any real q>0.
  Choose positive integers D_+,D_- such that
  D_+>L+v_j-v_i, 2^D_+-3^O>2^(N_j+v_j)*C/q,
  D_->-L+v_i-v_j, 2^D_-*3^O-1>2^(N_i+v_i)*C/q.
  Then every integer weight d with E != 0 and Q>=q satisfies
  1-D_-<=d<=D_+-1. Such cutoffs always exist.
status: proved
tier: 0
depends_on: [L4913]
created: 2026-10-28T04:45:00Z
updated: 2026-10-28T05:00:54Z
---

# Complete finite search for useful dyadic prefix pairs

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10273_finite_pair_weight_search/_proof|_proof]]: Complete author argument at the stated parameter range.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is complete at the stated scope; no independent examination or formal verification is asserted.

**Dependency.** [[theory/g2_divergence/L4913_original_pair_content/_index|L4913]] supplies the actual-prefix notation and complete pair content used in this statement and proof.

**Role.** This removes terminal availability and rational-clearing assumptions from the algebraic pair search. It proves completeness for one supplied pair, not a cofinal quality rate on one orbit.

**How to verify.** Read the proof and replay the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/original_pair_selection/evidence/_index|exact finite checks]]. The computations test the specified finite domains and witnesses; the universal conclusion rests on the argument.

## Roadmap

The stated proposition is complete at author standing. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/original_pair_selection/_index|original-pair construction]] still lacks a source-specific, unbounded same-row quality rate. This result supplies no proof of L528.
