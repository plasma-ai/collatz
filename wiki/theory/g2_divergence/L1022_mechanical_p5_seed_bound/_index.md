---
name: theory/g2_divergence/L1022_mechanical_p5_seed_bound
title: A uniform seed bound for mechanical P5 words
desc: |
  Every finite mechanical depth word over two and three forces an
  exponential lower bound on its positive integer seed; no infinite
  mechanical P5 word has such a realizer.
tags: []
sources: []
id: L1022
statement: |
  Fix alpha in [0,1] and rho in R. Let
  d_i=2+floor((i+1)alpha+rho)-floor(i alpha+rho), or use ceilings
  throughout. Encode each depth d_i by d_i odd shortcut 3x+1
  steps followed by one even step. If a positive integer n realizes
  the first m>=1 complete blocks, put z_0=n+1 and
  T=sum_(i<m)(d_i+1). Then log_2 z_0>11T/40-4. No restriction
  is required on the depth after the final block. Consequently no
  infinite mechanical P5 word, including any of its shifts, is
  realized by one positive integer.
status: proved
tier: 0
depends_on: []
created: 2026-10-25T00:50:00Z
updated: 2026-10-25T00:55:46Z
---

# A uniform seed bound for mechanical P5 words

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L1022_mechanical_p5_seed_bound/_proof|_proof]]: Repeated depth factors force a large nonzero integer difference while the anchor map supplies an upper bound.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. This is a
special-case exclusion, not the whole L528 target.

The [proof](_proof.md) uses equal factors to obtain a nonzero integer
difference divisible by a large power of two. It is a specialization
of [[research/spine_potential/g2_prime_top_density_kill_l528/leads/escape_time_complexity_floor/_index|the equal-factor and escape-time mechanism]],
whose general complexity principle is background rather than an
imported premise. The mechanical factor bound is rederived directly.

## Roadmap

The uniform bound for all slopes and intercepts is proved. It does
not extend to all words of zero entropy, and its constant alone does
not imply emptiness of the full bilateral P5 predicate.

**How to verify.** Read the [proof](_proof.md) and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/content_arithmetic/evidence/_index|exact rational-grid calibrations]].
The proof, rather than the finite grid, covers every real slope.
