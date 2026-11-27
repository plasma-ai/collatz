---
name: theory/g2_divergence/L4366_primitive_direction_quotient_cost
title: "Exact cost in a primitive image direction"
desc: "A rank-two integral image contains multiples of every primitive pair; with a rank-one full image kernel, weighted l1 cost over all nonzero scalars has an exact finite minimization."
tags: []
sources: []
id: L4366
statement: |
  Let K<=Z^n be an integral lattice, phi:K->Z^2 an integral map
  of rational rank two, and v=(a,b) a primitive nonzero integer pair.
  The positive scalars k with kv in phi(K) form k_0 Z_(>0),
  where k_0 is the least common denominator of v H^(-1) for a
  row HNF basis H of phi(K). If phi(c_0)=k_0 v and J=ker phi,
  all preimages of nonzero multiples of v are k c_0+J, k!=0.
  In particular rank two gives every primitive projective direction,
  but by itself supplies no coefficient-cost bound.
  Suppose J has rank one. For positive rational weights w_i and
  a rational linear form r, the minimum of
  sum_i w_i |c_i|+|r(c)| over those preimages is computed exactly by
  clearing denominators, choosing any basis v_1,v_2 of their rank-two
  preimage lattice, and the following finite procedure. In the weighted
  embedding, let G be the Gram matrix and let H_0 be the cost of a
  known nonzero-image vector. It suffices to enumerate integers
  |y|<=floor(sqrt(H_0^2 G_11/det G)); for each y minimize over
  integer x by the floors and ceilings of the breakpoints of
  the convex piecewise-linear l1 cost of x v_1+y v_2, excluding
  the zero-image point and testing its adjacent integers when needed.
  The least positive image scalar need not minimize this cost.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T19:00:00Z
updated: 2026-10-31T22:10:48Z
---

# Exact cost in a primitive image direction

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4366_primitive_direction_quotient_cost/_proof|_proof]]: A rank-two integral image contains multiples of every primitive pair; with a rank-one full image kernel, weighted l1 cost over all nonzero scalars has an exact finite minimization.

***

**Standing.** Author-recorded proof, tier 0. No independent examination
or Lean warrant is claimed. This is not a proof of L528.

The [proof](_proof.md) establishes the stated scope.

**Context.**
[[theory/g2_divergence/L4363_aligned_residue_correction/_index|L4363's residue-correction rows define the constraints of the finite Collatz counterexample]],
which the evidence rebuilds and checks directly; no result of L4363 is a
premise. The abstract lattice and optimization assertions use only the
hypotheses in the statement.


The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/return_images|return-image analysis explains the application and the remaining primitive-height gap]].

**How to verify.** Read the proof and run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`
from the repository root. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|evidence page states the finite inputs, arithmetic and limitations]].
Infinite conclusions rest on the written argument, not the finite checks.

## Roadmap

The proposition is proved at author standing. A uniform primitive-height
estimate using the original bounded-depth pd condition remains open.
