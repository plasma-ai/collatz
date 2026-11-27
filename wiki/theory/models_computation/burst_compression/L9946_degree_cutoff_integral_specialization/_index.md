---
name: theory/models_computation/burst_compression/L9946_degree_cutoff_integral_specialization
title: "Minimal polynomial degree does not make specialization index-free"
desc: "Order-four binary windows refute both surjectivity at the largest minimal degree and a factor-one bound for the full lattice's last minimum."
tags: []
sources: []
id: L9946
statement: |
  For every n>=2 and every binary window w of length 3n-1, let K be L4476's normalized polynomial kernel, let d be its largest characteristic-zero minimal degree, and put M_d=K intersect Z[Y]^(2n+1) intersect {degree<=d}, S_d={9^d R(8/9):R in M_d}, and Lambda=ker_Q(T_w(8/9)) intersect Z^(2n+1). Then S_d=Lambda and lambda_(n+1)^infinity(Lambda)<=9^d, where lambda_(n+1)^infinity is the least radius containing n+1 rationally independent lattice vectors.
status: refuted
tier: 0
depends_on: ["L4476"]
created: 2026-10-28T13:00:00Z
updated: 2026-10-28T13:46:37Z
---

# Minimal polynomial degree does not make specialization index-free

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9946_degree_cutoff_integral_specialization/_refutation|_refutation]]: Complete integral kernels at order four retain factors 19, 17, 40 and 3; surjectivity and height remain distinct questions.

***

The [refutation](_refutation.md) uses the complete saturated coefficient
kernel and exact coordinate ideals. Its last-minimum values are certified
by matching lower and upper bounds, not by an unsuccessful basis reduction.

**Dependency role.**
[[theory/models_computation/burst_compression/L4476_short_polynomial_relation/_index|L4476 supplies the formal kernel and minimal-degree conventions being tested]].

**Current verification record.** Author-recorded refutation, tier 0.

**How to verify.** Run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/polynomial_saturation/_index|shared exact evidence, which reconstructs the full coefficient and original integer lattices]].

## Roadmap

The factor-one and index-free statement is refuted. A subquadratic
coefficient-height allowance, or surplus degree with a charged saturation
argument, is not refuted by these finite examples.
