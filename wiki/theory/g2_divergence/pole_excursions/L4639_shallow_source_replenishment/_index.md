---
name: theory/g2_divergence/pole_excursions/L4639_shallow_source_replenishment
title: "Bounded full input depth permits unbounded original common-word growth"
desc: "Bounded full input depth permits unbounded original common-word growth."
tags: []
sources: []
id: "L4639"
statement: "For every integer r>=1 there are arbitrarily large ordinary positive n=6 mod103 and fixed 0<m=A(T^36(n))<n with literal input B U^r 11111 and paired output U^r during the common blocks, where U=11110111000. The input converges, its full depths at times 36 and 36+11r are 12 and 15, every displayed original input multiplier is at least one, and the original K_m at the common-block boundaries is below (n+1)/10. The paired phase has J=2,c=3143/9 at these boundaries and the input multiplier gains (2187/2048)^r. Hence bounded full input depth, bounded phase exponent and original payment alone do not bound growth across all replenishing intervals. These are different sources as r varies and are not complete intervals between nonpositive-J boundaries."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-27T14:00:00Z"
updated: 2026-10-27T14:11:41Z
---

# Bounded full input depth permits unbounded original common-word growth

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4639_shallow_source_replenishment/_proof|_proof]]: Exact argument, integrality, controls and scope.

***

**Statement.** For every integer r>=1 there are arbitrarily large ordinary positive n=6 mod103 and fixed 0<m=A(T^36(n))<n with literal input B U^r 11111 and paired output U^r during the common blocks, where U=11110111000. The input converges, its full depths at times 36 and 36+11r are 12 and 15, every displayed original input multiplier is at least one, and the original K_m at the common-block boundaries is below (n+1)/10. The paired phase has J=2,c=3143/9 at these boundaries and the input multiplier gains (2187/2048)^r. Hence bounded full input depth, bounded phase exponent and original payment alone do not bound growth across all replenishing intervals. These are different sources as r varies and are not complete intervals between nonpositive-J boundaries.

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent review or Lean warrant is claimed.

**Dependency roles.** The proof is self-contained.

**Consequence.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/reset_returns/_index|The original-source argument]] states how this result changes the exit construction and which coverage inputs remain open.

## Roadmap

The stated result is complete at author standing. Cofinal paid acquisition and later uniformly bounded full-depth exits on a prescribed divergent ordinary source remain open.

## How to verify

Read the [proof](_proof.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/reset_returns/evidence/_index|replay the exact owned evidence at its stated finite scope]]. The executable checks do not supply an infinite ordinary source or prove L528.
