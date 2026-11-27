---
name: theory/models_computation/burst_compression/L9956_separated_chart_paid_transfer
title: "Separated-column transfer with the complete integer price"
desc: "Every binary word has a separated chart with unit extreme terms and a sharp quadratic dependent-degree cap; Mahler measure pays its full integral lift."
tags: []
sources: []
id: L9956
statement: |
  For n>=2 and a binary local word, let Phi,T,A be the matrices defined in the proof. Put J={0,2,...,2n-2}, Jc its complement, r=n+1, delta=det T_J and N=adj(T_J)T_Jc. Then delta has unique lowest term Y^mn and unique highest term (-1)^(n(n-1)/2)Y^mm, where mn=sum_(i=1)^n Phi(i-2(i-1)) and mm=sum_(i=1)^n Phi(i-2(n-i)). The exact valuations are v2(det A_J)=3mn and v3(det A_J)=2(sum e_i-mm). With B=max(0,max_(j,k)(deg N_jk-mm)), one has B<=floor(4n^2/3), and this bound is attained for the zero word. Every P in Z[Y]^r of degree at most D with delta dividing NP over Q[Y] lifts to R=(-NP/delta,P) in Z[Y]^(2n+1), with degree at most D+B. If r such P have coefficient height at most H and independent values at 8/9, then 9^(D+B)R(8/9) are r independent rows of ker_Z A of norm at most 17^(D+B) r n! (D+1)H. Consequently, for one fixed infinite word, families on unbounded orders with c_n-(D+B)log2(17)-log2(H)-log2((n+1)n!(D+1)) tending to infinity exclude its fixed rational binary-ramp source by L4470 and L4471, where c_n=120n^2+75n+7-(68n^2+46n)log2(3)-log2(5). In particular D<=n^2 and log2 H=o(n^2), with the other stated hypotheses, suffice. Existence of these families is not asserted.
status: proved
tier: 0
depends_on: ["L4470", "L4471"]
created: 2026-10-28T20:00:00Z
updated: 2026-10-28T20:12:04Z
---

# Separated-column transfer with the complete integer price

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9956_separated_chart_paid_transfer/_proof|_proof]]: The exact argument, its arithmetic costs and its stated scope.

***

The [proof](_proof.md) supplies a uniform chart and height transfer.
It does not supply the integral free-coordinate families.

**Dependency roles.** [[theory/models_computation/burst_compression/L4470_uniform_rectangular_certificate/_index|L4470 supplies the full original-prefix height and dyadic precision]];
[[theory/models_computation/burst_compression/L4471_rectangular_evaluation_rank/_index|L4471 supplies evaluation rank two on the original rational kernel]].

**Evidence.** [[theory/models_computation/burst_compression/L9957_projected_spans_and_boundary_failures/_index|The exact paid families and boundary failures first-test the transfer]].
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/projected_charts/evidence/_index|The shared checker reconstructs them from retained integer coefficients]].

## Roadmap

[[theory/models_computation/burst_compression/L9958_cofinal_separated_integral_supplier/_index|The cofinal integral selection is the remaining supplier]].
Arbitrary-no33 and actual-H2 coverage, and the bounded-run macro exclusions,
remain distinct open obligations for L528.


**Current standing.** Author-recorded, tier 0. No independent review or uniform conclusion is inferred from the finite checks.
