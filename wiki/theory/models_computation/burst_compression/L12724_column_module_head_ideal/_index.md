---
name: theory/models_computation/burst_compression/L12724_column_module_head_ideal
title: "A determinant-ideal criterion for polynomial monomial heads"
desc: "The exact annihilator of a suffix column quotient decides all-degree head existence, without pricing its integral lift."
tags: []
sources: []
id: L12724
statement: |
  Let A be the lower-profile matrix A_(i,k)=Y^(o_k+Phi(i-k)) over Q[Y], after common row Laurent powers are cleared, and let M_h be its column module on k>=h. If rank M_h exceeds rank M_(h+1), no polynomial kernel relation begins at h. Otherwise project injectively onto s rows of the common rank-s function-field span, and let D_h,D_(h+1) be gcds of all maximal minors in that same row chart, retaining powers of Y. Then a_h=D_(h+1)/D_h generates the exact ideal of possible normalized first coordinates U_h=Y^(-o_h)R_h in polynomial relations with earlier coordinates zero. A monomial head exists at h at some finite cutoff exactly when a_h is a rational unit times Y^delta; delta is the least possible excess above o_h, also for integral relations with unrestricted nonzero head coefficient. No degree or coefficient-height bound for an integral lift follows from this criterion.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T19:15:00Z
updated: 2026-10-29T19:26:28Z
---

# A determinant-ideal criterion for polynomial monomial heads

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12724_column_module_head_ideal/_proof|_proof]]: The exact annihilator of a suffix column quotient decides all-degree head existence, without pricing its integral lift.

***

**Statement.** Let A be the lower-profile matrix A_(i,k)=Y^(o_k+Phi(i-k)) over Q[Y], after common row Laurent powers are cleared, and let M_h be its column module on k>=h. If rank M_h exceeds rank M_(h+1), no polynomial kernel relation begins at h. Otherwise project injectively onto s rows of the common rank-s function-field span, and let D_h,D_(h+1) be gcds of all maximal minors in that same row chart, retaining powers of Y. Then a_h=D_(h+1)/D_h generates the exact ideal of possible normalized first coordinates U_h=Y^(-o_h)R_h in polynomial relations with earlier coordinates zero. A monomial head exists at h at some finite cutoff exactly when a_h is a rational unit times Y^delta; delta is the least possible excess above o_h, also for integral relations with unrestricted nonzero head coefficient. No degree or coefficient-height bound for an integral lift follows from this criterion.

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|the literal fixed-word profile conventions]]. The [argument](_proof.md) keeps the complete original map and its prefix.

**Current verification record.** Author-recorded, tier 0. The argument and finite witnesses have no independent review or formal verification. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/evidence/_index|the exact executable evidence]] checks its stated finite clauses; it does not independently verify an infinite conclusion.





## Roadmap

The stated proposition is closed at its stated scope. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/_index|the original-image proof sketch]] distinguishes the remaining integral lift, original visibility, and ordinary-source coverage gaps. No conclusion about L528 follows from this card alone.
