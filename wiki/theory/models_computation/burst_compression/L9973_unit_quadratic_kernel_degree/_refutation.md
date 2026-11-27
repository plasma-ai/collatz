---
name: theory/models_computation/burst_compression/L9973_unit_quadratic_kernel_degree/_refutation
title: "Every binary Toeplitz kernel has largest minimal degree at most n squared: refutation"
desc: "Exact argument, controls, and scope of the stated proposition."
tags: []
sources: []
created: 2026-10-29T01:00:00Z
updated: 2026-10-29T01:00:00Z
---

# Every binary Toeplitz kernel has largest minimal degree at most n squared: refutation

***

At $n=4$, take the local word

```
00010010010.
```

It is indexed by positions $6n+1,\ldots,9n-1$ in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/boundary_lifts/conventions|the fixed-word conventions and complete original prices]]; it can be
extended by zeros to a fixed infinite word. Exact polynomial elimination
over $\mathbb Q[Y]$ gives minimal degrees

$$[5,5,10,10,18].$$

In [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/boundary_lifts/evidence/_index|the exact executable witnesses]], the routine `polynomial_basis.kernel` applies polynomial
row subtraction to $T^T$ while retaining its unimodular transform. The
transform rows over the zero rows form a basis of the entire polynomial
kernel: the other reduced rows have distinct leading positions and are
independent over $\mathbb Q[Y]$. A second reduction of the kernel basis
again uses unimodular row operations. Its five distinct leading positions
give the predictable-degree property and certify the displayed minimal
degrees. The replay checks the original polynomial residuals and those
leading positions using exact rational coefficients.

Thus $18>16$ refutes the statement. This is not a modular-rank inference.
It leaves open a cofinal estimate $\mu_{\max}\le\kappa n^2+O(n)$
with $\kappa<3.855785214\ldots$, and it does not rule out a cheaper
direct construction of just the two needed boundary directions.
