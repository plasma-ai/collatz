---
name: theory/g2_divergence/L4800_cycle_tangent_budget_failure/_proof
title: "A first-order logarithmic window budget diverges on a fixed cycle \u2014 proof"
desc: "The omitted nonlinear curvature has a positive cost at every period window, even though the logarithmic masses stay bounded."
tags: []
sources: []
created: 2026-10-27T09:03:00Z
updated: 2026-10-27T09:03:00Z
---

# A first-order logarithmic window budget diverges on a fixed cycle — proof

This proves [[theory/g2_divergence/L4800_cycle_tangent_budget_failure/_index|L4800]]. All circle measures are normalized.

## Exact window identity

For any two finite graph polynomials A and A+G, put

$$
\rho=\frac{|G|^2+2\operatorname{Re}(A\overline G)}{1+|A|^2}.
$$

Then 1+rho=(1+|A+G|^2)/(1+|A|^2)>0. Consequently

$$
M(A+G)-M(A)=W+X-Y,\qquad
Y=\int[\rho-\log(1+\rho)]\geq0,
\tag{1}
$$

where W and X integrate the two terms in the numerator separately.
The inequality follows from log(1+r)<=r for r>-1. It does not
license discarding Y in a uniform sum of windows.

## A lower bound for every period window

For the cycle 1,2 write z=s^2, v=su,
A_0=u+s u^2 and D_m(z)=sum_(j<m) z^j. Then
F_(2m)=A_0 D_m(z), G_m=A_0 z^m. The map (s,u) -> (s^2,su)
is a surjective torus homomorphism, so z and v have independent
Haar distributions. With a=|1+v|^2 and Q_m=|D_m|^2,

$$
Q_{m+1}-Q_m=\frac{\sin((m+1/2)\theta)}{\sin(\theta/2)},\qquad
\rho_m=\frac{a(Q_{m+1}-Q_m)}{1+aQ_m},\quad z=e^{i\theta}.
\tag{2}
$$

On I=[pi/2,3pi/2], Q_m<=2. On the independent set a>=1,
which has measure 2/3, the denominator is at most 9. Thus

$$
\rho_m^2\geq\frac{\sin^2((m+1/2)\theta)}{81},\qquad
-1<\rho_m\leq4\sqrt2<6.
$$

For -1<r<=6 the second derivative of r-log(1+r) is at least
1/49 on the segment from 0 to r. Its value and first derivative
vanish at zero, so it is at least r^2/98. Also, for m>=1,

$$
\int_I\sin^2((m+1/2)\theta)\frac{d\theta}{2\pi}
\geq\frac14-\frac1{2\pi(2m+1)}\geq\frac16.
$$

Combining the independent measures proves

$$
Y_m\geq\frac{2}{3}\frac{1}{6}\frac{1}{81\cdot98}
=\frac1{71442}.
\tag{3}
$$

Summing (1) gives sum_(m=1)^J T_m=M_(2J+2)-M_2+sum Y_m,
which is at least J/71442-M_2 because every logarithmic mass
is nonnegative.

## Bounded mass and full pd certification

For N>=2, multiplication by h=1-s^2 cancels every interior row
of hF_N, leaving two initial and two terminal unit monomials.
Hence ||h||_2^2+||hF_N||_2^2=6. For N=1 that sum is 4.
Jensen gives integral log|h|=0 and
M_N<=log integral |h|^2(1+|F_N|^2)<=log 6.
No endpoint is omitted.

The depths d_t=v2(x_t+1) are 1 at even t and 0 at odd t.
Every even cut k satisfies d_(k+h)<=1+floor(2h/3) for all h.
An odd cut fails at h=1. Thus the even cuts are consecutive full
pd cuts, and the whole orbit has H2(1).

For a separate local failure, source 16 has the complete orbit
16,8,4,2,1,2,... . Cuts 1 and 2 are full pd of depth zero.
There A=u^16, G=s u^8, W=1/2 and X=0. Direct circle integration
gives M_1=log 2 and M_2=log((3+sqrt(5))/2), so the exact mass
increment is positive as well.

## Periodic extension and scope

For any nonzero eventually periodic graph, let K,p be a preperiod
and period and use cuts K+mp. Write
F_(K+mp)=A+B D_m(z)=C-D z^m, z=s^p, D=B/(1-z), C=A+D.
The numerators B and (1-z)A+B are nonzero polynomials. Away
from z=1 choose a compact set of positive measure where C,D and
z-1 are nonzero, their product has modulus bounded below, and
all denominators and amplitudes are bounded.

The squared-modulus increment is
-2 Re(conjugate(C)D(z-1)z^m). The geometric-sum formula shows
that the Cesaro average of its square tends in integral to twice
|conjugate(C)D(z-1)|^2: the exceptional roots z^2=1 have zero
measure. The uniform curvature bound on this compact set therefore
gives liminf J^-1 sum_(m<=J) Y_m>0. A period denominator bounds
the logarithmic masses. Thus the tangent sums diverge on these
period-aligned windows too. Grouping pd windows changes their
functionals; this extension does not identify a grouped tangent
with a sum of finer tangents.

The result refutes an all-H2 tangent supplier. It does not refute
a theorem explicitly restricted to divergent orbits, nor the full
nonlinear sum W+X-Y. Signed positive cycles remain allowed.
