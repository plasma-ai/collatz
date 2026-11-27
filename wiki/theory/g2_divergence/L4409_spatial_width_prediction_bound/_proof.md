---
name: theory/g2_divergence/L4409_spatial_width_prediction_bound/_proof
title: A spatial factor and a time outer trial
desc: Root pairing bounds the coefficients of a spatial spectral factor, and time prediction converts that pointwise bound into the energy estimate.
tags: []
sources: []
created: 2026-10-26T22:20:00Z
updated: 2026-10-26T22:20:00Z
---

# A spatial factor and a time outer trial

We prove [[theory/g2_divergence/L4409_spatial_width_prediction_bound/_index|the
spatial-width estimate]]. Removing a common spatial monomial
changes neither the boundary weight nor the energy. For each
fixed boundary s, write the resulting polynomial as P(u),
of degree at most d.

The strictly positive Laurent polynomial 1+|P|^2 admits a
polynomial factor q with |q|^2=1+|P|^2, q(0)>0, and all
zeros outside the closed unit disk. To see this directly,
multiply the Laurent polynomial by the appropriate power
of u. Its nonzero roots pair under alpha -> 1/bar(alpha),
and strict positivity excludes unit-circle roots. Choose the
outside root from each pair and normalize the resulting
polynomial by a positive constant. This gives the claimed
factor; a lower actual degree is harmless.

Writing q=q_0 product_j(1-u/alpha_j), |alpha_j|>1, gives

$$
q_0^2=\exp\int_{\mathbb T_u}\log(1+|P|^2),\qquad
|q_j|\leq {d\choose j}q_0.
$$

If F=sum_j A_j(s)u^j, Parseval and the binomial identity give

$$
v(s):=1+\sum_j|A_j(s)|^2
 =\sum_j|q_j|^2
 \leq {2d\choose d}
       \exp\int_{\mathbb T_u}\log(1+|F(s,u)|^2).
\tag{1}
$$

Choose the time-only outer a with |a|^2=1/v and a(0)>0.
The trial h=a/a(0) has origin one and total graph energy
exp(integral_s log v). Integrating (1) proves the upper bound.
The lower bound is the projection inequality in
[[theory/g2_divergence/L4408_phase_corrected_graph_projection/_index|L4408]].

For F=uA+u^2B, put C=1+|A|^2+|B|^2. The elementary degree-one
factorization gives exactly

$$
\int_{\mathbb T_u}\log(1+|uA+u^2B|^2)
 =\log\frac{C+\sqrt{C^2-4|AB|^2}}2.
$$

The argument of the logarithm lies between C/2 and C.
Thus the time-only trial already proves E<=2 exp(M).
No spatially analytic choice of the parameter-dependent
factor q was required: q was used only in the pointwise
inequality (1).
