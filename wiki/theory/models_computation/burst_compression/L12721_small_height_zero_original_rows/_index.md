---
name: theory/models_computation/burst_compression/L12721_small_height_zero_original_rows
title: "Small integral coefficients can have zero complete originals"
desc: "A polynomial shift encoding gives paid ternary zero-image controls at linear cutoff."
tags: []
sources: []
id: L12721
statement: |
  For the zero binary word, n>=4, 0<=j<=n-2, and b in {3,5}, let W_(j+m)=(-1)^m Y^(n^2+j+1-(j+1)m)[n+1,m]_Y for 0<=m<=n+1, and let R=(bS-2Y^(8n+2))W, where S shifts coordinates right and unused coordinates are zero. Then R is a nonzero integral profile row with t=max(0,8n+j+3-j(n-j)), H(R)<=(b+2)max_m binom(n+1,m), and complete original pair zero at q_b=8/b^2,z_b=128/b^5. At b=3 its profile credit minus log2 H tends to infinity uniformly in j. The rows for distinct j are point independent by their first nonzero coordinates.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T19:15:00Z
updated: 2026-10-29T19:26:28Z
---

# Small integral coefficients can have zero complete originals

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12721_small_height_zero_original_rows/_proof|_proof]]: A polynomial shift encoding gives paid ternary zero-image controls at linear cutoff.

***

**Statement.** For the zero binary word, n>=4, 0<=j<=n-2, and b in {3,5}, let W_(j+m)=(-1)^m Y^(n^2+j+1-(j+1)m)[n+1,m]_Y for 0<=m<=n+1, and let R=(bS-2Y^(8n+2))W, where S shifts coordinates right and unused coordinates are zero. Then R is a nonzero integral profile row with t=max(0,8n+j+3-j(n-j)), H(R)<=(b+2)max_m binom(n+1,m), and complete original pair zero at q_b=8/b^2,z_b=128/b^5. At b=3 its profile credit minus log2 H tends to infinity uniformly in j. The rows for distinct j are point independent by their first nonzero coordinates.

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|the literal fixed-word profile conventions]]. The [argument](_proof.md) keeps the complete original map and its prefix.

**Current verification record.** Author-recorded, tier 0. The argument and finite witnesses have no independent review or formal verification. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/evidence/_index|the exact executable evidence]] checks its stated finite clauses; it does not independently verify an infinite conclusion.





## Roadmap

The stated proposition is closed at its stated scope. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/_index|the original-image proof sketch]] distinguishes the remaining integral lift, original visibility, and ordinary-source coverage gaps. No conclusion about L528 follows from this card alone.
