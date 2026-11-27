---
name: theory/models_computation/burst_compression/L12731_elementary_cheap_profile_row
title: "An elementary first minimum gives a cheap nonzero point row"
desc: "Pigeonhole and primitive specialization division give logarithmic height O(n log n) at cutoff n, without useful-original escape."
tags: []
sources: []
id: L12731
statement: |
  For n>=2, t>=0 and the full zero-one profile coefficient matrix with N columns, rank r and d=N-r>0, there is a nonzero integral row R in L_t with H(R)<=(floor(n^2/2)+t+1)ceil((2n+2)^(r/d)). One can further require R(8/9) not to be the zero vector without increasing H or t. At t=n, L12718 implies log2 H=O(n log n), so Credit(n,n)-log2 H tends to infinity uniformly over binary words. No conclusion about either complete original, a nonzero terminal character, or the second useful minimum follows.
status: proved
tier: 0
depends_on: [L12718, L9981]
created: 2026-10-29T22:12:46Z
updated: 2026-10-29T22:20:31Z
---

# An elementary first minimum gives a cheap nonzero point row

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12731_elementary_cheap_profile_row/_proof|_proof]]: Pigeonhole and primitive specialization division give logarithmic height O(n log n) at cutoff n, without useful-original escape.

***

**Statement.** For n>=2, t>=0 and the full zero-one profile coefficient matrix with N columns, rank r and d=N-r>0, there is a nonzero integral row R in L_t with H(R)<=(floor(n^2/2)+t+1)ceil((2n+2)^(r/d)). One can further require R(8/9) not to be the zero vector without increasing H or t. At t=n, L12718 implies log2 H=O(n log n), so Credit(n,n)-log2 H tends to infinity uniformly over binary words. No conclusion about either complete original, a nonzero terminal character, or the second useful minimum follows.

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|the fixed-word literal profile conventions]]. The [argument](_proof.md) retains the precise scope.

**Current verification record.** Author-recorded, tier 0. No independent review or formal verification is recorded. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/tail_sections/evidence/_index|The retained executable evidence]] checks the stated finite identities, integral sections and controls; it does not prove a uniform supplier.

**Dependency roles.** [[theory/models_computation/burst_compression/L12718_sharp_second_profile_index_bound/_index|L12718]] bounds the nullity through the sum of shifted profile indices; [[theory/models_computation/burst_compression/L9981_coefficient_profile_conditional_price/_index|L9981]] converts the elementary height bound into the complete profile credit.

## Roadmap

The proposition is closed at its stated scope. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/tail_sections/_index|The whole proof sketch]] keeps the useful lift-cost and ordinary-source gaps open.
