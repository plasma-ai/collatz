---
name: theory/models_computation/annular_gluing/L12836_sharp_newton_tail/_proof
title: "Sharp binary Newton-tail bound: argument"
desc: "Exact author-recorded argument, controls and limitations."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Sharp binary Newton-tail bound: argument

***

Put u=8/9. The coefficient of e_l in Delta^K r_0 is

\[
c_l=\frac19\sum_{j=0}^{\min(K,l)}(-1)^{K-j}{K\choose j}u^{l-j}.
\]

For l<K its sign is (-1)^(K-l). Indeed, after removing this sign the
remaining positive factor is

\[
\sum_{j=0}^l(-u)^{l-j}{K\choose j}
=\sum_{i=0}^l {K-1-i\choose l-i}(1-u)^i>0.
\]

The identity follows by multiplying the generating functions
(1+z)^K/(1+uz), or directly by Pascal's identity. For l>=K,
c_l=9^(-K-1)u^(l-K)>0. The total coefficient sum is zero, since
Delta^K annihilates the constant tail 1. The generating function is
(z-1)^K/(9(1-uz)); at z=-1 it gives sum_l(-1)^l c_l=(-2)^K/17.
Removing the alternating geometric tail yields

\[
\sum_l |c_l|=\frac{2^K}{17}+\frac{16}{17\,9^K}.
\]

The positive and negative masses are equal. Choosing e_l=1 exactly on
one sign class attains half this norm, proving the stated maximum. These
maximizers are arbitrary binary words; no claim that each is the path of
one positive integer is used. The maximum increases with K, is less than
1 at K=5 and is 1000360/531441>1 at K=6.

For a legal integer prefix, r_(n+1)=(9/8)r_n-e_n/8 while
y_(n+1)=(9/8)y_n+e_n/8. Hence y_n+r_n=xi(9/8)^n throughout that
prefix, with xi=y_0+r_0 in [y_0,y_0+1]. Applying Delta^K gives

\[
\Delta^K y_0=\xi/8^K-\Delta^K r_0.
\]

The displayed integer path has successive Newton coefficients
198535,24817,3102,388,48,7,-1. Since 198536<262144=8^6, its sixth
coefficient proves the second part for every binary continuation. This
is a finite positive integer counterexample, not a rational shadow.

## Scope

The sufficient rounding condition (y_0+1)/8^K+M_K<1, where M_K is the
stated maximum, cannot give an arbitrary-length clock: M_K itself exceeds
1 for K>=6. Further restrictions on an actual infinite word might improve
its tail bound; this proposition does not refute every Newton method.
The smaller legal path 56,63,71,80,90 has coefficients 56,7,1,0,0,
so a legal finite prefix can already extend beyond log_8(y_0+1).
