---
name: theory/g0_cycles/L2976_closed_product_depth_mass_height/_proof
desc: "Product closure and ordered depth mass give minimum and phase height bounds without substituting the exact rational minimum."
tags: []
sources: []
created: 2026-10-28T15:00:00Z
updated: 2026-10-28T15:00:00Z
---

# theory/g0_cycles/L2976_closed_product_depth_mass_height/_proof

***

Multiply every actual odd row, with its literal multiplier and forcing:

    exp(Lambda)=2^A/mu^K=product_t(1+c/(mu*x_t)).

All x_t>=m>0. Therefore Lambda<cK/(mu*m). Also
log(1+u)>u/(1+u) for u>0 gives Lambda>D/2^A. Combining these
strict inequalities proves m<H0=cK2^A/(mu D). This uses complete
positive closure, not the numerator equality Dm=cS. Negative forcing
or negative labels are outside this premise.

For the depth-mass bound put P(t)=B_t log 2-t log 3 and
f_t=2^(-r_t/K-n_(r_t)), r_t=At mod K. Then
P(t)=t Lambda/K+log f_t. Iterating the actual odd affine rows and
using x_K=m gives

    x_t=exp(-P(t))*(m+(1/3) sum_(u<t)exp(P(u))),
    sum_(u<K)exp(P(u))=3m(exp(Lambda)-1).

Here 1/2<2^(-r/K)<=1 and 1<=exp(t Lambda/K)<exp(Lambda).
Consequently

    M/2 < sum_(t<K) exp(P(t)) < exp(Lambda)*M,
    3^K M/(6D) < m < 2^A M/(3D) <= H0.

The last inequality uses n_r>=0, hence M<=K. Every dyadic denominator
in M is retained. This bound forgets fractional ordered weights; it is
not the exact equality m=S/D.

For a shortcut prefix of i rows with k_i odd rows, its multiplicative
factor is 3^k_i/2^i. The accumulated positive forcing is at most
the accumulated forcing over the full closed cycle, after division
by that factor. Thus the same affine unrolling gives

    x_i <= (3^k_i/2^i)*m*exp(Lambda)
        < (3^k_i/2^i)*exp(Lambda)*HM.

The orientation of the factor is essential. In particular no bound
on the minimum is silently used as a bound on the maximum.
Multiplying all labels and forcing by q multiplies every displayed
height by q. A homogeneous degree-d determinant or form still pays
q^d. These facts are compatible with the ordinary integer norm floor.
