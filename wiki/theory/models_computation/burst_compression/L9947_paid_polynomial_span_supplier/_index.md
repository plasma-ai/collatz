---
name: theory/models_computation/burst_compression/L9947_paid_polynomial_span_supplier
title: "Cofinal paid evaluation of a bounded polynomial coefficient body"
desc: "An open same-word supplier asks for a full evaluated span with quadratic individual degree and subquadratic coefficient height."
tags: []
sources: []
id: L9947
statement: |
  For every fixed infinite binary word epsilon, there exist an unbounded set S of integers n>=2 and nonnegative real h_n for n in S with h_n/n^2 tending to zero along S such that the normalized polynomial kernel T_(i,k)(Y)=Y^Phi(i-k), i=1,...,n and k=0,...,2n, Phi(m)=m(m-1)/2+C_(8n+m)-C_(8n), C_j=sum_(a<j)epsilon_a, contains n+1 integer polynomial vectors of individual degree at most 2n^2 and coefficient infinity height at most 2^h_n whose evaluations at 8/9 are linearly independent over Q.
status: open
depends_on: []
created: 2026-10-28T13:00:00Z
updated: 2026-10-28T17:29:40Z
---

# Cofinal paid evaluation of a bounded polynomial coefficient body

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9947_paid_polynomial_span_supplier/consumer|consumer]]: Rank-two evaluation and full original-prefix prices consume a rationally independent integral family; a basis of the complete integer lattice is unnecessary.

***

This is a sufficient arithmetic supplier for binary-ramp exclusion. It
asserts a full rational span, not a basis of the complete integer lattice.
It makes no actual-H2 or arbitrary-no33 coverage assertion.

The [conditional consumer](consumer.md) pays each complete specialization
denominator and original prefix. The stronger uniform version, with one
subquadratic height bound for every window at all sufficiently large orders,
would imply the stated same-word cofinal version.

**Current standing.** Open; no tier. The
[[theory/models_computation/burst_compression/L9944_surplus_degree_product_height/_index|surplus-degree theorem bounds the product of heights and the point defect, conditionally on a largest-degree estimate]].
It does not prove the required evaluated independence.

## Roadmap

- [ ] Bound the largest minimal polynomial degree below $2n^2$ with
  a fixed positive quadratic slack for this particular cutoff.
- [ ] Retain full rank at $8/9$ while controlling individual degrees and
  integral coefficient heights together.
- [x] Test the proposed coefficient body on the center and one fixed
  Thue--Morse word through $n=8$, retaining complete witnesses and prices.

The
[[theory/models_computation/burst_compression/L9950_filtered_boundary_and_origin_index/_index|filtered boundary theorem]]
identifies a narrower obstruction than full modular lifting, and
[[theory/models_computation/burst_compression/L9951_origin_index_eight_repair/_index|the index-eight fixture]]
first-tests both boundary repairs with their full prices. The alternative
[[theory/models_computation/burst_compression/L9954_cofinal_two_prime_last_minimum/_index|direct integer supplier]]
bypasses polynomial degree; it does not prove this polynomial statement.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/polynomial_saturation/_index|research sketch distinguishes these gaps from the established consumers and finite tests]].
