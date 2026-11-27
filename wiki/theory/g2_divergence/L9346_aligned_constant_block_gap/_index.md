---
name: theory/g2_divergence/L9346_aligned_constant_block_gap
title: "No aligned half-prefix merger during a constant M1 episode"
desc: "A rational anchor and two unequal period multipliers bound the actual input-output gap away from zero at every depth of a constant 1110110 episode."
tags: []
sources: []
id: L9346
statement: |
  For the positive shortcut map, let K>=1 be an integer,
  Z>=1 an integer divisible by 3,
  X0=8Z-1 and Y0=(8/3)*Z-1. If the next 7K literal input
  parities are (1110110)^K, then T^j(X0)-T^j(Y0)>=16/3 for
  every 0<=j<=7K. In particular, for an original
  n=u*2^(h+3)-1 with u positive odd and h>=1 integers, and
  its fixed half-prefix m=n>>1,
  no aligned equality T^(h+j)(n)=T^(h-1+j)(m) occurs in such
  an input episode. There are positive ordinary examples of fixed
  odd part 61 with arbitrarily long such episodes beyond their last
  original bit. Hence no constant independent of the original
  bounds the post-bit time to an aligned half-prefix merger or GE
  exit on all these episodes. Unmatched clocks, other prefixes and
  source-dependent bounds are not excluded.
status: proved
tier: 0
depends_on: [L9344]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T01:32:44Z
---

# No aligned half-prefix merger during a constant M1 episode

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9346_aligned_constant_block_gap/_proof|_proof]]: Parity cylinders transfer both anchor words to the actual pair; period expansion of the input derivative and contraction of the output derivative extend the finite gap inequalities.

***

**Standing.** Author-recorded by Plasma AI, tier 0. The
[proof](_proof.md) reduces all depths to one rational periodic orbit
and 213 exact affine inequalities. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/evidence/_index|executable certificate]]
recomputes those inequalities; no independent review is claimed.

**Dependency role.**
[[theory/g2_divergence/L9344_finite_postbit_ge_words/_index|L9344 realizes arbitrarily long constant blocks on separate ordinary sources]].
It is used only for the final uniform-bound consequence.

## Roadmap

The aligned constant-block statement is complete at author standing.
The [supplier analysis](../../../research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/growing_return.md)
retains unrestricted output clocks, other paid prefixes and switching
input words. This theorem is not an obstruction to all such returns,
and the rational anchor is not an ordinary infinite counterexample.
