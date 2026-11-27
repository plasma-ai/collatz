---
name: theory/models_computation/burst_compression/L9971_repeated_complementary_macro_exclusion
title: "Long repeated or complementary macro blocks exclude a fixed positive source"
desc: "A repeated or complementary block criterion uses integer divisibility and a full original-prefix height bound."
tags: []
sources: []
id: L9971
statement: |
  Let P>Q>=2 be coprime integers and e_0,e_1 positive integers. No fixed positive integer source can have positive integer states satisfying Q zeta_(k+1)=P zeta_k+e_(s_k) for one binary tape s if, at unbounded lengths m, two consecutive length-m blocks beginning at j are equal or complementary and m log_2 Q-(j+m)log_2(P/Q) tends to infinity. In particular the fixed Thue-Morse macro tape is excluded when P<Q^2, including the literal GE3, GE11 and GE_bin maps and their stated quinary analogues.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T01:00:00Z
updated: 2026-10-29T01:42:11Z
---

# Long repeated or complementary macro blocks exclude a fixed positive source

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9971_repeated_complementary_macro_exclusion/_proof|_proof]]: Exact argument, controls, and scope of the stated proposition.

***

The statement uses [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/boundary_lifts/conventions|the fixed-word conventions and complete original prices]] where applicable. The [proof](_proof.md)
records the complete author argument. Its standing is tier 0; no independent
verification or whole-target conclusion is asserted. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/boundary_lifts/evidence/_index|the exact executable witnesses]] checks the
finite instances and exact arithmetic described there.

## Roadmap

The stated proposition is closed at its recorded scope. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/boundary_lifts/_index|the two-direction construction and remaining gaps]] identifies the stronger open construction.
