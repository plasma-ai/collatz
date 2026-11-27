---
name: theory/g2_divergence/L4295_p5_affine_batching_minimum
title: "Minimum slope for uniform dyadic affine P5 batching"
desc: "Allowing arbitrary fixed batches does not improve the slope within the constant dyadic affine class."
tags: []
sources: []
id: L4295
statement: |
  Let a,b be dyadic rationals with a>0. Suppose for some integer k>=1
  that y=av+b uniformly recodes every k-block word of the formal maps
  8v'=9v and 16v'=27v-1 into a shortcut 3x+1 parity word with the
  same total length and odd count: the resulting affine endpoint identity
  holds identically in v for each input word. Then a>=17. The bound is
  attained at k=1 by a=17,b=-5 and the output words 110,0111.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T14:43:13Z
updated: 2026-10-26T14:57:14Z
---

# Minimum slope for uniform dyadic affine P5 batching

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4295_p5_affine_batching_minimum/_proof|_proof]]: Exact argument, hypotheses, computational reduction and remaining scope.

***

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent
verification is asserted. The [full argument](_proof.md) and
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/evidence/_index|shared exact evidence]] state the proof and computational scope.

Allowing arbitrary fixed batches does not improve the slope within the constant dyadic affine class.

## Roadmap

The stated proposition is proved at author standing. It does not resolve
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/_index|the remaining original-source H2 operation and coverage problem]].

## How to verify

Read the proof and, from the repository root, run:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/evidence/main.py
~~~
