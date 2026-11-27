---
name: theory/models_computation/burst_compression/L12722_sharp_suffix_monomial_head_excess
title: "The sharp monomial-head excess for a suffix of ones"
desc: "An all-degree obstruction to minimal heads has an explicit paid repair with actual head order."
tags: []
sources: []
id: L12722
statement: |
  Let n>=4 and 1<=r<=n-2. In the local window 6n+1,...,9n-1 put ones exactly at 9n-r,...,9n-1, with arbitrary prefix outside that window. Among all cutoffs t>=0 and all integral kernel rows whose first nonzero coordinate h is cY^(o_h+delta), c!=0, the smallest possible delta is floor(r^2/4). It is attained at h=r,t=0 by G^r_(r+m)=(-1)^m Y^(n^2-rm)[n,m]_Y. The rows G^r and G^(r+1) lie in L_0, have H<=2^n, independent complete original images, and profile surplus at least Credit(n,0)-n. Their actual real tail/head ratios are less than 1/2. One fixed infinite binary word realizes r=n-2 at each order n=4*2^j; it gives no ordinary-source or cofinal-selection conclusion.
status: proved
tier: 0
depends_on: [L12109, L9981]
created: 2026-10-29T19:15:00Z
updated: 2026-10-29T19:26:28Z
---

# The sharp monomial-head excess for a suffix of ones

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12722_sharp_suffix_monomial_head_excess/_proof|_proof]]: An all-degree obstruction to minimal heads has an explicit paid repair with actual head order.

***

**Statement.** Let n>=4 and 1<=r<=n-2. In the local window 6n+1,...,9n-1 put ones exactly at 9n-r,...,9n-1, with arbitrary prefix outside that window. Among all cutoffs t>=0 and all integral kernel rows whose first nonzero coordinate h is cY^(o_h+delta), c!=0, the smallest possible delta is floor(r^2/4). It is attained at h=r,t=0 by G^r_(r+m)=(-1)^m Y^(n^2-rm)[n,m]_Y. The rows G^r and G^(r+1) lie in L_0, have H<=2^n, independent complete original images, and profile surplus at least Credit(n,0)-n. Their actual real tail/head ratios are less than 1/2. One fixed infinite binary word realizes r=n-2 at each order n=4*2^j; it gives no ordinary-source or cofinal-selection conclusion.

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|the literal fixed-word profile conventions]]. The [argument](_proof.md) keeps the complete original map and its prefix.

**Current verification record.** Author-recorded, tier 0. The argument and finite witnesses have no independent review or formal verification. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/evidence/_index|the exact executable evidence]] checks its stated finite clauses; it does not independently verify an infinite conclusion.

**Dependency roles.** [[theory/models_computation/burst_compression/L12109_paid_constant_block_original_pairs/_index|L12109]] supplies complete original independence on the constant block; [[theory/models_computation/burst_compression/L9981_coefficient_profile_conditional_price/_index|L9981]] supplies the integral profile price. The all-degree lower bound is proved directly.



## Roadmap

The stated proposition is closed at its stated scope. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/_index|the original-image proof sketch]] distinguishes the remaining integral lift, original visibility, and ordinary-source coverage gaps. No conclusion about L528 follows from this card alone.
