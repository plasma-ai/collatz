---
name: theory/spine_potential/paid_excursion/L11403_uniform_filtered_binary_kernel_height
title: "L11403: Uniform filtered binary kernel height is false"
desc: "For each fixed native cutoff, absence of small coefficient-sign relations does not give any uniform exponential spanning bound."
tags: []
sources: []
id: L11403
statement: |
  For each Q in {8,128,2048}, there exist finite constants C_Q>0
   and a_Q>=0 such that for every M>=2 and binary word e of length
   3M-1, if H_(M+1)=(e_(i+j))_(i,j<=M) is nonsingular and every
   nonzero integer kernel vector of A=(e_(i+j))_(i<M,j<2M) has
   delta(c)>=Q, where delta(c)=max(sum_(c_j>0)c_j,-sum_(c_j<0)c_j),
   then ker_Q A has an integer rational-spanning set B with
   max_(c in B)||c||_infinity<=C_Q exp(a_Q M).
status: refuted
tier: 0
depends_on: [L11402]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T13:14:01Z
---

# L11403: Uniform filtered binary kernel height is false

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11403_uniform_filtered_binary_kernel_height/_refutation|_refutation]]: For each fixed native cutoff, absence of small coefficient-sign relations does not give any uniform exponential spanning bound.

***

The [refutation](_refutation.md) disproves the assertion separately
 for each listed Q. Unfiltered binary windows and windows with distinct
 columns also fail to have such a uniform bound.
 **Dependency role.** [[theory/spine_potential/paid_excursion/L11402_filtered_binary_kernel_barrier/_index|L11402 supplies arbitrarily large normal windows with the full relation cutoff and a lower bound on every spanning set]].
 This is an author-recorded refutation, tier 0. It does not refute a
 source-dependent subsequence statement on one positive infinite orbit.

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/evidence/_index|local evidence entry point]] recomputes the exact finite checks and controls. Its finite coverage does not replace the proof or confer independent standing.

## Roadmap

The statement is settled at author scope; the source-dependent upper price remains open.
The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/kernel_prices|kernel-price argument]] states the remaining implications and failed suppliers.
