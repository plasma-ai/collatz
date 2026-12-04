---
name: theory/g2_divergence/L4976_positive_periodic_approximation
title: "Positive integers and growing periodic parity approximants"
desc: |
  L4976: Agreement with a negative eventually periodic parity point is bounded by its ordinary positive numerator.
tags: []
sources: []
id: L4976
statement: |
  Let U,V be finite binary words, V nonempty with n=|V| and m ones,
  and3^m>2^n. Let x_W be the rational2-adic shortcut3x+1 point with parity
  W=UV^infinity. Then x_W=-A/D<0, with A a positive integer and
  D=3^m(U)(3^m-2^n) odd. If a positive integer N has the same first L
  parity bits, then2^L<=ND+A=D(N+|x_W|). If W is a concatenation of
  110 and1110 from a block start, |x_W|<=5, and therefore
  L<=log2(N+5)+(m(U)+m)log2(3). No complexity dichotomy or exclusion of
  arbitrary nonperiodic P5 words is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T22:06:32Z
updated: 2026-10-27T22:06:32Z
---

# Positive integers and growing periodic parity approximants

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4976_positive_periodic_approximation/_proof|_proof]]: Agreement with a negative eventually periodic parity point is bounded by its ordinary positive numerator.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is asserted.



The [proof](_proof.md) supplies the stated result. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/_index|The research argument distinguishes its use from the open uniform estimate]].

## Roadmap

The scoped approximation bound is complete. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/limitations|A repetition argument still needs a proved generic-word input; the selected-count route remains distinct]].

**How to verify.** Read the proof and run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/evidence/_index|the corpus-local finite evidence]]. Finite checks do not prove an asymptotic count.
