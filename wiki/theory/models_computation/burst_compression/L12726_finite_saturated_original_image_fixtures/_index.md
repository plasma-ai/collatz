---
name: theory/models_computation/burst_compression/L12726_finite_saturated_original_image_fixtures
title: "Complete finite original-image lattices and paid preimages"
desc: "Sixteen saturated profile lattices retain both complete originals, seven paid independent pairs, and native-five controls."
tags: []
sources: []
id: L12726
statement: |
  For the local word 0^(n-2)1^(2n-1)01 with all prefix bits outside 6n+1,...,9n-1 zero, at n=5,6,8,10 and t=0,1,2,3, the complete saturated lattices L_t have respective dimension lists (5,6,12,18), (7,8,13,20), (11,12,14,23), (15,16,17,25). Their complete original-image ranks are one until t=2 at n=5,6,8 and until t=3 at n=10, and two thereafter in this grid. At every one of these seven rank-two cells the retained two integral preimages have independent complete originals and Credit(n,t)>log2 max H; their strict native-three surpluses are positive and their fully charged native-five surpluses negative. This finite statement asserts no optimal useful minimum, uniform supplier, or ordinary-source coverage.
status: proved
tier: 0
depends_on: [L9981]
created: 2026-10-29T19:15:00Z
updated: 2026-10-29T19:26:28Z
---

# Complete finite original-image lattices and paid preimages

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12726_finite_saturated_original_image_fixtures/_proof|_proof]]: Sixteen saturated profile lattices retain both complete originals, seven paid independent pairs, and native-five controls.

***

**Statement.** For the local word 0^(n-2)1^(2n-1)01 with all prefix bits outside 6n+1,...,9n-1 zero, at n=5,6,8,10 and t=0,1,2,3, the complete saturated lattices L_t have respective dimension lists (5,6,12,18), (7,8,13,20), (11,12,14,23), (15,16,17,25). Their complete original-image ranks are one until t=2 at n=5,6,8 and until t=3 at n=10, and two thereafter in this grid. At every one of these seven rank-two cells the retained two integral preimages have independent complete originals and Credit(n,t)>log2 max H; their strict native-three surpluses are positive and their fully charged native-five surpluses negative. This finite statement asserts no optimal useful minimum, uniform supplier, or ordinary-source coverage.

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|the literal fixed-word profile conventions]]. The [argument](_proof.md) keeps the complete original map and its prefix.

**Current verification record.** Author-recorded, tier 0. The argument and finite witnesses have no independent review or formal verification. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/evidence/_index|the exact executable evidence]] checks its stated finite clauses; it does not independently verify an infinite conclusion.

**Dependency role.** [[theory/models_computation/burst_compression/L9981_coefficient_profile_conditional_price/_index|L9981]] translates the retained integral preimages into the profile price; the lattice dimensions, image ranks and native costs are exact finite computations.



## Roadmap

The stated proposition is closed at its stated scope. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/_index|the original-image proof sketch]] distinguishes the remaining integral lift, original visibility, and ordinary-source coverage gaps. No conclusion about L528 follows from this card alone.
