---
name: theory/g2_divergence/L4298_first_image_binary_filter_rigidity
title: "All-degree linear rigidity of a contracting filter image"
desc: "Every finite real binary-output linear filter on the entire first image language is a shift."
tags: []
sources: []
id: L4298
statement: |
  Let F=-1-X^2+X^4+X^5+X^6+X^7-X^8. Take the graph on the
  eight-bit states 42,74,82,84,85,86,90,106,149,165,169,170,171,173,181,213,
  with an edge obtained by appending a bit when the next state remains
  in this set and F on the nine-bit word is 0 or 1. Label it by that
  output value, and let Y be the binary output language of all infinite
  paths. If G in R[X] has G(1)=1 and G(S)y is binary for every y in Y,
  then G=X^j for some integer j>=0.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T14:43:13Z
updated: 2026-10-26T14:57:14Z
---

# All-degree linear rigidity of a contracting filter image

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4298_first_image_binary_filter_rigidity/_proof|_proof]]: Exact argument, hypotheses, computational reduction and remaining scope.

***

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent
verification is asserted. The [full argument](_proof.md) and
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/evidence/_index|shared exact evidence]] state the proof and computational scope.

Every finite real binary-output linear filter on the entire first image language is a shift.

## Roadmap

The stated proposition is proved at author standing. It does not resolve
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/_index|the remaining original-source H2 operation and coverage problem]].

## How to verify

Read the proof and, from the repository root, run:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/evidence/main.py
~~~
