---
name: theory/models_computation/burst_compression/L9952_staircase_degree_floor_paid_integer_span
title: "A staircase degree floor with a paid integer repair"
desc: "At order 24 in one fixed Thue--Morse word the staircase module fails its degree budget, while a full original integer span has more than 5395 bits of paid margin."
tags: []
sources: []
id: L9952
statement: |
  Let n=24, epsilon_j=popcount(j) mod 2, C_j=sum_(a<j)epsilon_a, and T_(i,k)(Y)=Y^((i-k)(i-k-1)/2+C_(192+i-k)-C_192), i=1,...,24, k=0,...,48. For h=0,...,25 let D_h be its determinant on columns h,...,h+23. Let S_h, h=0,...,24, be the primitive cofactor kernel vector on columns h,...,h+24, and let S be their Q[Y]-span. Every 25 Q(Y)-independent rows in S have sum of individual degrees at least 63448, hence one degree at least 2538. With E=40272 and V=70927, 5*9^2538*3^E>2^V, so the coefficient-degree upper-bound certificate cannot pay an integral such family at this order. Nevertheless the full original integer kernel ker_Z T(8/9) contains 25 Q-independent vectors whose maximum infinity norm H has bit length 1700 and satisfies 5 H 3^E 2^5395<2^V. For the order-24 center-defect window 0^47 1 0^23 there is also such a full family whose maximum infinity norm H_c has bit length 1712 and satisfies 5 H_c 3^E 2^5383<2^V. No lower bound on actual evaluated staircase norms or cofinal obstruction is asserted.
status: proved
tier: 0
depends_on: ["L4470", "L4471"]
created: 2026-10-28T17:00:00Z
updated: 2026-10-28T17:29:40Z
---

# A staircase degree floor with a paid integer repair

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9952_staircase_degree_floor_paid_integer_span/_proof|_proof]]: A triangular exterior coordinate bounds every family in the circuit module; direct integer rows give a separate paid span.

***

The [proof and exact reconstruction](_proof.md) retain the same word on
both sides of the comparison. Degree reduction inside a fixed polynomial
module does not exhaust the original integral kernel.

**Dependency roles.** [[theory/models_computation/burst_compression/L4470_uniform_rectangular_certificate/_index|L4470 supplies the full original-prefix prices]];
[[theory/models_computation/burst_compression/L4471_rectangular_evaluation_rank/_index|L4471 supplies the full kernel dimension and rank-two consumer]].

**Current verification record.** Author-recorded, tier 0, with [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/integral_selection/evidence/_index|the exact finite evidence and its rerun command]].
The finite full spans are upper bounds, not exact successive minima.

## Roadmap

The finite result is complete. The
[[theory/models_computation/burst_compression/L9954_cofinal_two_prime_last_minimum/_index|cofinal two-prime last-minimum supplier remains open]].
