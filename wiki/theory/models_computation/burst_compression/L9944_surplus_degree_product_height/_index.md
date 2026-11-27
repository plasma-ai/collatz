---
name: theory/models_computation/burst_compression/L9944_surplus_degree_product_height
title: "Surplus degree bounds a full polynomial span's product height"
desc: "Weighted successive minima give integral polynomial rows with small product height and a subquadratic total defect at the required rational point."
tags: []
sources: []
id: L9944
statement: |
  Let K be the normalized binary-window polynomial kernel of L4476 at order n, of rank r=n+1, with reduced minimal degrees d_1<=...<=d_r. Fix D>=d_r. Let C_D be its integer coefficient matrix on N=(2n+1)(D+1) coefficients, a=rank_Q(C_D), k=N-a, s_i=D-d_i+1, and s=s_r. There exist R_1,...,R_r in K intersect Z[Y]^(2n+1), independent over Q(Y), each of degree at most D, with positive coefficient infinity heights H_i satisfying product_i H_i <= (k^(k/2)(2n+1)^(a/2))^(1/s). Every maximal minor of their row matrix has coefficient height at most B_Pl=r!(D+1)^(r-1) product_i H_i. If h is the largest common multiplicity of 9Y-8 in its nonzero maximal minors, then h<=log_9(B_Pl), and dividing those minors by (9Y-8)^h does not increase their coefficient heights. In particular, a uniform bound d_r<=kappa*n^2+O(n), with fixed kappa and D=(kappa+eta)n^2+O(n) for fixed eta>0, gives log_2(product_i H_i)=O(n log n) and h=O(n log n). No full-rank specialization or inexpensive integral row saturation is asserted.
status: proved
tier: 0
depends_on: ["L4476"]
created: 2026-10-28T13:00:00Z
updated: 2026-10-28T13:46:37Z
---

# Surplus degree bounds a full polynomial span's product height

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9944_surplus_degree_product_height/_proof|_proof]]: The filtered dimensions of function-field subspaces force a product-height bound; integral Gauss division bounds the point defect.

***

The [proof](_proof.md) selects rows from the complete saturated integer
coefficient lattice. It therefore charges the integral coefficient problem
before evaluation. The point-defect bound concerns exterior coordinates;
recovering affordable individual rows remains a separate problem.

**Dependency role.**
[[theory/models_computation/burst_compression/L4476_short_polynomial_relation/_index|L4476 supplies the normalized matrix, its reduced polynomial kernel basis and the predictable-degree property]].

**Current verification record.** Author-recorded proof, tier 0. No independent
verification or uniform bound on the largest minimal degree is claimed.

**How to verify.** Read the proof. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/polynomial_saturation/_index|polynomial-saturation evidence checks the exact finite families and the limits of the missing specialization inference]].
It does not certify this all-order argument.

## Roadmap

The product-height and point-defect implications are complete at author
standing. The
[[theory/models_computation/burst_compression/L9947_paid_polynomial_span_supplier/_index|cofinal paid evaluated-span supplier]]
still requires a uniform degree bound and affordable control at the point.
