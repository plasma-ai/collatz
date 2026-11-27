---
name: theory/g2_divergence/L4804_graph_lag_collision_energy/_proof
title: "Logarithmic mass requires growing normalized lag-collision energy \u2014 proof"
desc: "An exact fourth-moment formula gives a necessary mass condition, while distinct shallow parity words already collide on the complete source 27."
tags: []
sources: []
created: 2026-10-27T09:03:00Z
updated: 2026-10-27T09:03:00Z
---

# Logarithmic mass requires growing normalized lag-collision energy — proof

This proves [[theory/g2_divergence/L4804_graph_lag_collision_energy/_index|L4804]]. All circle measures are normalized.

## Fourth moment and the necessary bound

The Fourier coefficient of |F_N|^2 at time frequency d>0 and
spatial frequency b is r_d(b); the coefficient at d=0 is N.
The negative frequencies are the conjugate ones. Parseval gives

$$
E_4=N^2+2\sum_{d=1}^{N-1}\sum_b r_d(b)^2.
\tag{1}
$$

Since sum_b r_d(b)=N-d, expanding r^2=r+2 binomial(r,2)
gives the second formula. Also integral |F_N|^2=N. On the set
S where |F_N|^2>=N/2, the integral of |F_N|^2 is at least N/2.
Cauchy-Schwarz implies measure(S)>=N^2/(4E4). Hence

$$
M_N\geq\frac{N^2}{4E_4}\log(1+N/2).
\tag{2}
$$

The stated consequence follows by rearrangement. It is necessary,
not sufficient: a lower bound on E4 gives no upper bound on M_N.

## What same-word injectivity does and does not say

A length-d parity word w gives 2^d x_(t+d)=3^o x_t+B_w.
Two equal differences with this same word therefore satisfy
(3^o-2^d)(x_t-x_u)=0. The coefficient cannot vanish, so
x_t=x_u. For a divergent deterministic integer orbit this implies
t=u. For two different words the exact equation is instead

$$
(3^o-2^d)x_t-(3^{o'}-2^d)x_u=B_{w'}-B_w.
\tag{3}
$$

It need not be impossible. The actual source 27 gives the stated
indices, differences, and words 10 and 00. The relation is
61=3*20+1. Its full orbit enters a period-two cycle at time 69.
The retained exact computation checks the entire finite prefix
and its periodic tail, certifying pd at times 56 and 64 with
depths 1 and 0. To make the infinite check finite, if D is the
maximum depth of the completed orbit, every h with floor(2h/3)>=D
is automatic; all smaller h are tested against the exact periodic
extension. No finite pd-window extrapolation is used.

For any fixed d there are at most 2^d words. On a divergent orbit
each r_d(b)<=2^d by same-word injectivity. Thus all lags d<=D_0
contribute only O_(D_0)(N) to the collision excess. Any
superquadratic collision energy needed by (2) must involve
unbounded lags. No asymptotic supply of such relations is proved.

Finally, a growing deficit log N-M_N alone does not give the
conclusion of (2). As a moment-only inference it fails on the
random variable Y=N/c on a set of probability c and zero elsewhere:
E Y=N, E Y^2=N^2/c, and E log(1+Y)=c log(1+N/c), for fixed
0<c<1. This is not asserted to be a graph polynomial. It isolates
the missing small-value information in that stronger inference.
