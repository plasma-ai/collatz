---
name: theory/g2_divergence/L4901_formal_tail_minimum_transfer_failures
title: Formal H2 does not supply shallow real tail minima
desc: Balanced excursion tapes refute ordinary and depth-envelope-weighted transfers from shallow
  pd anchors to shallow future tail minima.
tags: []
sources: []
id: L4901
statement: Use the balanced excursion tape of L4900 with k_j=1 for all j, or with k_j=2 for
  all j. Follow the prescribed affine z branches from the auxiliary real starting value z_0=4.
  These trajectories tend to infinity and their formal tapes satisfy H2 and DIV*. In the k=1
  tape every future tail minimum occurs at offset 0, 1 or 2 of a stage, so its depth is at least
  D_j-2. In the k=2 tape put E_t=max_(u>=0)(3d_(t+u)-2u) and U_t=z_t^3(3/2)^E_t. Every future
  tail minimum of U in stage j has depth greater than (3D_j-14)/5. Both tail-minimum sets are
  cofinal and their depths tend to infinity. Future tail minimum means a value no larger than
  any later value. These are formal-tape and real-affine countermodels, not positive integer
  divergent orbits; their two-adic seeds are irrational by L4900.
status: proved
tier: 0
depends_on:
- L4900
created: '2026-10-26T05:48:17Z'
updated: 2026-10-26T05:55:32Z
---

# Formal H2 does not supply shallow real tail minima

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4901_formal_tail_minimum_transfer_failures/_proof|_proof]]: A complete author-recorded argument with exact coefficient normalization and explicit scope.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. There is no
independent whole-statement examination or Lean warrant. The exact finite
checks support only their declared ranges; the infinite assertions rest
on the written proof. L528 remains open.

The two failures have different witnesses: k=1 for the ordinary height
and k=2 for the depth-envelope weight. They show why a low real endpoint
cannot silently be identified with a shallow pd anchor.

**Dependency roles.**
[[theory/g2_divergence/L4900_balanced_excursion_two_period_supply/_index|L4900 supplies the stage grammar, H2/DIV* properties and irrationality]].
The tail-minimum statements are proved separately here. The initial real
value 4 is an auxiliary affine value; its prescribed branches are not
claimed to be the literal Collatz orbit of the integer 3.

**How to verify.** Read the [proof](_proof.md) and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/balanced_excursions/evidence/_index|shared exact evidence over its stated finite domains]].

## Roadmap

The stated result is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/balanced_excursions/_index|full-H2 supplier interface]]
requires a structural estimate beyond these prescribed tapes or banks.
