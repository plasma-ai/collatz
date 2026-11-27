---
name: theory/models_computation/moving_scale_hubs/L5448_quantified_record_transfer/_proof
title: "Record transfer preserves fixed power savings and scale quantifiers \u2014 proof"
desc: "A positive power gap gives a polynomial record bound with the same scale quantifier; a critical little-o bound has no supplied polynomial rate."
created: 2026-10-27T08:45:00Z
updated: 2026-10-27T08:45:00Z
---

# Record transfer preserves fixed power savings and scale quantifiers — proof

***

Write \(d_0=2^{-46-2\theta}\) and \(h=\lceil R^\kappa\rceil\).
If \(n_0\le R/256\) and \(M(n_0)\ge h\), the
[[theory/models_computation/moving_scale_hubs/L5440_polynomial_climber_consumer/_index|early fertile-point construction]]
gives a fertile odd \(w\le2n_0\) after a prefix bounded by \(2n_0<h\).
This root reaches some integer \(v\ge h\). With \(X=R/2\ge64w\),
[[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_index|the boxed predecessor floor]]
therefore gives, for either choice of \(S\),

\[
S(R)\ge2^{-46-\theta}(R/w)^\theta
       \ge d_0(R/n_0)^\theta. \tag{1}
\]

The counted objects are distinct positive integer starts below \(R\).
For the hub supremum they all visit this one \(v\); for the climber count
they all reach the height. Repeated visits create no extra start.

When \(S(R)>0\), put

\[
x_R=\min\left\{R/256,\ R\left(\frac{d_0}{2S(R)}\right)^{1/\theta}\right\}.
\]

Every integer \(n_0<x_R\) has \(M(n_0)<h\), since otherwise (1)
would force \(S(R)>2S(R)\). When \(S(R)=0\), the same conclusion holds
with \(x_R=R/256\). To express a closed record interval, use
\(y_R=\lfloor x_R/2\rfloor\) once \(x_R\ge4\).

If \(S(R)\le CR^\rho\), fixed \(0\le\rho<\theta\), then
\(x_R\ge cR^{1-\rho/\theta}\). Consequently the integers
\(y_R\) tend to infinity along cofinal admissible scales and

\[
M^*(y_R)<\lceil R^\kappa\rceil
 \le C' y_R^{\kappa\theta/(\theta-\rho)}.
\]

For an eventual hypothesis, use instead a fixed smaller multiple of
\(R^{1-\rho/\theta}\) as the record cutoff. Consecutive dyadic \(R\)
then have cutoff ratios bounded by a constant, so monotonicity of \(M^*\)
extends the same power bound to every sufficiently large real \(x\).

Conversely suppose \(M^*(x)\le A x^\lambda\) on cofinal \(x\).
Necessarily \(\lambda\ge1\), since \(M^*(x)\ge\lfloor x\rfloor\).
Set \(R=2^{\lfloor\log_2x\rfloor}\), so \(R\le x<2R\).
For fixed \(\kappa>\lambda\), every source below \(R\) has peak at
most \(A(2R)^\lambda<R^\kappa\) at sufficiently large selected scales.
Thus both versions of \(S\) are zero there. For an eventual record bound,
take every sufficiently large dyadic \(R\). This proves the stated
existence equivalence while allowing the height exponent to change.

At the critical cofinal rate \(S(R)=o(R^\theta)\), the displayed
\(x_R\) tends to infinity but need not grow as a fixed positive power of
\(R\). For the numerical rate \(S(R)/R^\theta=1/\log R\), it grows
only like \((\log R)^{1/\theta}\). This is a limitation of the inference,
not a counterexample Collatz orbit. In particular no cofinal
\(x^{3+\varepsilon}\) record consequence is asserted from the critical
cofinal adaptive-budget hypothesis.

Finally the converse supplies zero counts above a strictly larger height
power than the record exponent. It does not supply an upper estimate for
\(E(a)=\#\{1\le n\le a:T^j(n)=a\text{ for some }j\}\), whose source
window reaches its target. Neither that diagonal converse nor a uniform
root-dependent version of a published floor is used.
