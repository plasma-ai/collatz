---
name: theory/g2_divergence/L4831_joint_local_nonincrease
title: "A joint residual correction need not decrease the window cost"
desc: "Consecutive full shallow cuts 72 and 74 of the original source 27 refute local non-increase after quadratic products, simultaneous residual directions and old-space reoptimization."
tags: []
sources: []
id: L4831
statement: |
  For every positive shortcut 3x+1 source, integer scale r>=0 and consecutive
  full-pd cuts 4<=A<B of depth at most two, the following finite rule
  satisfies w_B<=w_A. At A retain the original columns of L4820 from
  cuts 4,min(16,A),A and scales 0 through r, add all centered quadratic
  products, optimize, and add simultaneously every centered product of
  the minimizer with an original generator. Reoptimize the whole space.
  At B retain every resulting polynomial with its old coefficients, add
  the original columns from cuts 4,min(16,B),B and scales 0 through r,
  add all quadratic products of the accumulated original generators,
  optimize and perform the same simultaneous residual extension with
  full reoptimization. Here w_N minimizes
  ||1-q||_2^2+4^(-r)||Q_N q||_2^2 and Q_N is the complete original
  successor polynomial. Linear dependence is removed without changing
  any of the specified spans.
status: refuted
tier: 0
depends_on: [L4820, L4830]
created: 2026-10-27T21:30:00Z
updated: 2026-10-27T21:33:25Z
---

# A joint residual correction need not decrease the window cost

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4831_joint_local_nonincrease/_refutation|_refutation]]: Author refutation of L4831: Consecutive full shallow cuts 72 and 74 of the original source 27 refute local non-increase after quadratic products, simultaneous residual directions and old-space reoptimization.

***

**Standing.** Author-recorded refutation, tier 0. The statement is false for source 27, A=72, B=74 and r=3:

    33/5000 < w_B-w_A < 67/10000.

Both cuts are consecutive full-pd times, certified from the source's entire periodic tail. All calculations are rational. The complete old-space and new-space gain is included; the comparison is not a single-direction line search.

**Dependency roles.** [[theory/g2_divergence/L4820_positive_scale_dissipation_budget/_index|L4820 defines the original shallow columns and retained scale closure]]. [[theory/g2_divergence/L4830_conditional_product_optimum/_index|L4830 supplies the full Schur correction and exact signed window identity]].

This refutes the finite local rule as stated. It does not refute the complete-product optimum, a cofinal bound with a permanent source allowance, or a claim restricted to hypothetical divergent histories. The first residual extension has degree at most three in original generators; the second has degree at most four because old cubic columns are retained.

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/evidence/_index|exact replay reconstructs this counterexample and nine further control windows]] without relying on saved costs.

## Roadmap

The local claim is refuted. [[theory/g2_divergence/L4832_conditional_source_payment/_index|The all-product signed amortized repair remains open at its fixed-source conditional payment]].
