---
name: theory/models_computation/burst_compression/L9954_cofinal_two_prime_last_minimum
title: "Cofinal last-direction bound for the two-prime kernel"
desc: "An open arithmetic supplier bounds the last integral direction by the actual row-cleared entry height times a subquadratic factor."
tags: []
sources: []
id: L9954
statement: |
  For every fixed infinite binary word epsilon, define Phi(h)=h(h-1)/2+C_(8n+h)-C_(8n), C_j=sum_(a<j)epsilon_a, e_i=max_(0<=k<=2n) Phi(i-k), and A_(i,k)=8^Phi(i-k)*9^(e_i-Phi(i-k)) for i=1,...,n and k=0,...,2n. Let Lambda_n=ker_Z A and H_n=max_(i,k) A_(i,k). There exist an unbounded set S of integers n>=2 and nonnegative real h_n for n in S with h_n/n^2 tending to zero along S such that lambda_(n+1)(Lambda_n, infinity norm)<=H_n*2^h_n. Equivalently at those orders Lambda_n contains n+1 rationally independent integer vectors within that norm bound. The assertion is cofinal for one fixed word, not a choice of a new word or source at each order.
status: open
depends_on: []
created: 2026-10-28T17:00:00Z
updated: 2026-12-09T06:46:49Z
---

# Cofinal last-direction bound for the two-prime kernel

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9954_cofinal_two_prime_last_minimum/consumer|consumer]]: A quadratic entry-height estimate leaves positive surplus while retaining the original source and prefix.

***

This bypasses the polynomial degree and point-saturation costs by estimating
the required directions directly in the original integer kernel. The
[conditional consumer](consumer.md) proves that the stated bound would
exclude every fixed rational binary-ramp source with all prefix costs paid.

[[theory/models_computation/burst_compression/L9952_staircase_degree_floor_paid_integer_span/_index|The order-24 integer witnesses first-test the proposed bound on the center defect and the same Thue--Morse word]].
[[theory/models_computation/burst_compression/L9953_logconcave_toeplitz_last_minimum/_index|The log-concave Toeplitz counterexample rules out deriving it from those generic properties alone]].

**Current standing.** Open, with no tier. The sufficient bound is not
asserted equivalent to L528 or independently confirmed as strictly weaker than it.

The alternative
[[theory/models_computation/burst_compression/L9956_separated_chart_paid_transfer/_index|separated-chart height transfer]]
can feed the same original-source consumer without proving this stronger
entry-height bound. Its own cofinal integral selection remains open.

## Roadmap

Use the actual two-prime powers and
$\Phi(h+1)-\Phi(h)=h+\epsilon_{8n+h}$ to control the last required
direction, with the same word across unbounded orders. A determinant or
first-minimum bound alone leaves this step open. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/integral_selection/_index|the integral-selection sketch states the cofinal gap and coverage limits]].
