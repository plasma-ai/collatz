---
name: theory/g2_divergence/L4801_dyadic_logarithmic_correlation_identity/_proof
title: "An exact dyadic correlation budget for logarithmic mass \u2014 proof"
desc: "Root pairing expresses graph logarithmic mass as a terminal residue mass minus nonnegative correlated Jensen credits."
tags: []
sources: []
created: 2026-10-27T09:03:00Z
updated: 2026-10-27T09:03:00Z
---

# An exact dyadic correlation budget for logarithmic mass — proof

This proves [[theory/g2_divergence/L4801_dyadic_logarithmic_correlation_identity/_index|L4801]]. All circle measures are normalized.

For each parent residue r the exact polynomial identity is

$$
A_{q,r}(s,u)=E_r(s,u^2)+uO_r(s,u^2).
\tag{1}
$$

Pair the two roots u and -u of v. The two values of
1+sum_r |A_(q,r)|^2 are H+Z and H-Z. By Cauchy-Schwarz,
|Z|<=sum_r(|E_r|^2+|O_r|^2)<H. Their mean logarithm is

$$
\log H+\frac12\log(1-Z^2/H^2).
\tag{2}
$$

The square removes the root choice, and normalized root pairing
preserves Haar measure. Integrating (2) proves B_q=B_(q+1)-J_q
and J_q>=0. Summing gives the finite telescope. Notice that the
sum of the correlated products is **inside** the square and the
logarithm; independent branch averages would be a different object.

If the states are distinct and the modulus exceeds their maximum,
each occupied residue polynomial is one time monomial, hence
H_Q=N+1 identically. At higher levels each parent has only one
nonempty child, so Z=0. This proves the distinct-state formula

$$
M_N=\log(N+1)-\sum_{q\geq0}J_q.
\tag{3}
$$

If values repeat, the actual terminal quantity is instead

$$
B_Q=\int_{\mathbb T_s}\log\left(1+
\sum_v\left|\sum_{t<N:x_t=v}s^t\right|^2\right).
\tag{4}
$$

It must not be replaced by log(N+1). For an eventually periodic
graph a time-only period denominator cancels all but finitely many
initial and terminal coefficients of this vector polynomial, so
the same Jensen argument bounds (4) uniformly in N. Therefore
bounded cycles need not generate credits growing like log N.

On a divergent actual integer orbit the states are distinct.
The missing arithmetic estimate is then
sum_q J_q(N_j)>=log(N_j+1)-C(n,V) along unbounded cuts of one
fixed H2(V) source. It is equivalent to bounded logarithmic mass
on those cuts, not a strictly weaker keystone. The finite identity
does not establish that estimate. Integrality is used in the
residue splitting; the original shortcut forcing has not yet been
used to compare the resulting correlations under u -> u^3.
