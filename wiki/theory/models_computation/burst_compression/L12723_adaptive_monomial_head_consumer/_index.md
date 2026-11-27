---
name: theory/models_computation/burst_compression/L12723_adaptive_monomial_head_consumer
title: "An adaptive monomial head separates the ordinary source"
desc: "Actual orders, rather than the prescribed lower boundary alone, give a conditional one-row integer consumer."
tags: []
sources: []
id: L12723
statement: |
  Let n>=2 and R in L_t have first nonzero coordinate h with R_h=cY^a, c!=0, ord R_k>=a-n(k-h) for every nonzero k>h, and H(R)<=2^n|c|. At q=8/9,z=128/243 its complete original Q is nonzero and |P/Q|<6. If one fixed eligible increasing-ramp ordinary source admits such rows at cofinal orders with Credit(n,t)-log2 H(R) tending to infinity, that source cannot exist. The positive source pin is 1+b_0>=129; the reflected signed-three pin 1-b_0<=-127 is separated by the same estimate. No uniform existence or height bound for these rows is asserted.
status: proved
tier: 0
depends_on: [L4467, L9981]
created: 2026-10-29T19:15:00Z
updated: 2026-10-29T19:26:28Z
---

# An adaptive monomial head separates the ordinary source

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12723_adaptive_monomial_head_consumer/_proof|_proof]]: Actual orders, rather than the prescribed lower boundary alone, give a conditional one-row integer consumer.

***

**Statement.** Let n>=2 and R in L_t have first nonzero coordinate h with R_h=cY^a, c!=0, ord R_k>=a-n(k-h) for every nonzero k>h, and H(R)<=2^n|c|. At q=8/9,z=128/243 its complete original Q is nonzero and |P/Q|<6. If one fixed eligible increasing-ramp ordinary source admits such rows at cofinal orders with Credit(n,t)-log2 H(R) tending to infinity, that source cannot exist. The positive source pin is 1+b_0>=129; the reflected signed-three pin 1-b_0<=-127 is separated by the same estimate. No uniform existence or height bound for these rows is asserted.

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|the literal fixed-word profile conventions]]. The [argument](_proof.md) keeps the complete original map and its prefix.

**Current verification record.** Author-recorded, tier 0. The argument and finite witnesses have no independent review or formal verification. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/evidence/_index|the exact executable evidence]] checks its stated finite clauses; it does not independently verify an infinite conclusion.

**Dependency roles.** [[theory/models_computation/burst_compression/L4467_no33_accelerated_series/_index|L4467]] gives the ordinary ramp source and its fixed pin; [[theory/models_computation/burst_compression/L9981_coefficient_profile_conditional_price/_index|L9981]] supplies the full integral height and two-adic precision. The head-cone estimate is proved directly.



## Roadmap

The stated proposition is closed at its stated scope. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/_index|the original-image proof sketch]] distinguishes the remaining integral lift, original visibility, and ordinary-source coverage gaps. No conclusion about L528 follows from this card alone.
