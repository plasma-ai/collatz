---
name: theory/models_computation/burst_compression/L12720_row_valuation_original_certificate
title: "A row-specific original determinant certificate"
desc: "Actual coordinate valuations give a sufficient leading-term test for the complete original determinant."
tags: []
sources: []
id: L12720
statement: |
  For two rows R,S of the literal polynomial kernel, suppose both vanish before k_0. Set a_k=min(v2(R_k(q)),v2(S_k(q))), h=min_k(a_k+3Phi(n+1-k)), d=v2((R_(k_0)Lambda_(n+1)(S)-S_(k_0)Lambda_(n+1)(R))(q)), v_tau=24n+7, q=8/9, and c_i=q^(binom(8n,2)+8ni+C_(8n))z^(8n+i), z=128/243. If d+v_tau k_0 is strictly less than both min_(k>k_0)(a_k+h+v_tau k) and min_(k>=k_0)(a_k+h+v_tau k)+21n+10, then the complete original determinant is nonzero and has valuation v2(c_(n+1))+v_tau k_0+d. Infinite valuations are permitted, and minima over empty sets are infinity. Original scalings by odd denominators preserve this valuation.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T19:15:00Z
updated: 2026-10-29T19:26:28Z
---

# A row-specific original determinant certificate

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12720_row_valuation_original_certificate/_proof|_proof]]: Actual coordinate valuations give a sufficient leading-term test for the complete original determinant.

***

**Statement.** For two rows R,S of the literal polynomial kernel, suppose both vanish before k_0. Set a_k=min(v2(R_k(q)),v2(S_k(q))), h=min_k(a_k+3Phi(n+1-k)), d=v2((R_(k_0)Lambda_(n+1)(S)-S_(k_0)Lambda_(n+1)(R))(q)), v_tau=24n+7, q=8/9, and c_i=q^(binom(8n,2)+8ni+C_(8n))z^(8n+i), z=128/243. If d+v_tau k_0 is strictly less than both min_(k>k_0)(a_k+h+v_tau k) and min_(k>=k_0)(a_k+h+v_tau k)+21n+10, then the complete original determinant is nonzero and has valuation v2(c_(n+1))+v_tau k_0+d. Infinite valuations are permitted, and minima over empty sets are infinity. Original scalings by odd denominators preserve this valuation.

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|the literal fixed-word profile conventions]]. The [argument](_proof.md) keeps the complete original map and its prefix.

**Current verification record.** Author-recorded, tier 0. The argument and finite witnesses have no independent review or formal verification. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/evidence/_index|the exact executable evidence]] checks its stated finite clauses; it does not independently verify an infinite conclusion.





## Roadmap

The stated proposition is closed at its stated scope. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/_index|the original-image proof sketch]] distinguishes the remaining integral lift, original visibility, and ordinary-source coverage gaps. No conclusion about L528 follows from this card alone.
