---
name: theory/models_computation/burst_compression/L9948_gaussian_edge_span
title: "A paid Gaussian span for a single edge defect"
desc: "An explicit integral polynomial correction supplies a full independent family at quadratic degree with every original prefix cost retained."
tags: []
sources: []
id: L9948
statement: |
  For n>=2 let w be the length-(3n-1) window consisting of one followed by zeros, at the original indices 6n+1,...,9n-1. Its normalized binary-ramp polynomial kernel contains n+1 integer polynomial vectors of degrees at most D=n(3n-1)/2-1 whose values at q=8/9 are independent and have coordinate absolute value at most 2*9^n. Homogenizing all rows by 9^D therefore gives n+1 independent original integral kernel vectors of infinity norm at most 2*9^(D+n). With E=68n^2+46n and V=120n^2+75n+7 their full original-prefix margin V-log_2(5||r||_infinity 3^E) is greater than 7n^2. No arbitrary-window assertion is made.
status: proved
tier: 0
depends_on: ["L4470", "L4476"]
created: 2026-10-28T13:00:00Z
updated: 2026-10-28T13:46:37Z
---

# A paid Gaussian span for a single edge defect

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9948_gaussian_edge_span/_proof|_proof]]: An explicit cancellation preserves a triangular independent minor and gives a fully paid quadratic specialization bound.

***

The [proof](_proof.md) cancels the single changed matrix entry by an explicit
Gaussian product. It controls integral height as well as degree.

**Dependency roles.**
[[theory/models_computation/burst_compression/L4476_short_polynomial_relation/_index|L4476 supplies the normalized Toeplitz equations]];
[[theory/models_computation/burst_compression/L4470_uniform_rectangular_certificate/_index|L4470 supplies the full original denominator and precision]].

**Current verification record.** Author-recorded proof, tier 0. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/polynomial_saturation/_index|exact evidence checks the symbolic identities, independence and complete height at orders two through sixteen]].

## Roadmap

The stated edge family is complete at author standing. It is a structural
test for integral polynomial correction, not new coverage beyond the
long constant windows already handled by L4475. General central-window
correction remains part of the open supplier L9947.
