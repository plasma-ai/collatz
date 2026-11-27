---
name: theory/models_computation/moving_scale_hubs/L5406_weighted_odd_cohort_criterion/_proof
title: "Two odd-cohort estimates suffice for boundedness: argument"
desc: "Exact argument and scope for the claim."
created: 2026-10-26T17:05:24Z
updated: 2026-10-26T17:05:24Z
---

# Two odd-cohort estimates suffice for boundedness: argument

***

Put \(\delta=\log_2(9/8)<1/4\). The direct source has at most two
starts per label and total mass at most \(A/2\); also
\(g_{2A}\le160(2A)^\delta\). Its weighted energy is
\(O(A^{1+\delta})\). From \(\xi=d+K\eta\) and
\((x+y)^2\le2x^2+2y^2\), the assumed bound on \(Q\) gives
\(J(A)=O(A^{5/4})\).

Expand the exact recurrence and use weighted Cauchy--Schwarz:

\[
F(2A)\le O(A)+J(A)+2\sqrt{O(A)J(A)}.
\]

Set \(r=97/40,\lambda=243/100\), so \(\lambda-r=1/200\).
Young's inequality with this difference gives

\[
F(2A)\le\lambda F(A)+486J(A).
\]

Indeed the source coefficient is \(1+r/(\lambda-r)=486\).
The exact comparisons \(9^4<2\cdot8^4\),
\(243^4>32\cdot100^4\), and
\(243^{32}<2^{41}100^{32}\) give
\(1+\delta<5/4<\gamma=\log_2\lambda<2\theta\).
Summing from any fixed dyadic base proves \(F(A)=O(A^\gamma)\).
Since \(g_A\ge1\), \(\max R_A\le\sqrt{F(A)}\).
L5400 supplies \(R_A(a_A)\ge c_b A^\theta/(1+\log_2 A)\) along
any hypothetical unbounded orbit, contradicting \(\gamma/2<\theta\).

Neither upper estimate is supplied by this implication. In particular
the deterministic half-pairing in L5405 does not control the square
after different old components merge at a common upper exit.
