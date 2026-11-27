---
name: theory/g0_cycles/L7905_exchanged_seam_cylinder/_proof
desc: "The two affine word equations reduce ordinary paired paths to one residue class and reversal to an explicit interval."
tags: []
sources: []
created: 2026-10-27T12:05:14Z
updated: 2026-10-27T12:05:14Z
---

# theory/g0_cycles/L7905_exchanged_seam_cylinder/_proof

***

Write R_u=rho(u), R_v=rho(v). Unrolling the odd paths gives
$$2^{a+H}x_t=cx+R_u,\qquad 2^{a-H}y_t=cy+R_v.$$
If the normalized sum returns, multiplication by 2^a gives
D(x+Ly)=R_u+LR_v. Hence the sum is S. Since both numerators
R_u,R_v and D are odd, an integral S is odd.

A positive odd starting value realizes a positive word w of total E
with exact valuations precisely when
$$3^t z+\rho(w)\equiv 2^E\pmod{2^{E+1}}.$$
For a one-letter word this is exactly its valuation condition.
For a longer word, writing w' for the tail gives
$$3^t z+\rho(w)=3^{t-1}(3z+1)+2^{w_0}\rho(w').$$
The tail numerator is odd. Reduction modulo 2^(w_0+1)
therefore gives the first exact valuation w_0. Dividing by
2^w_0 leaves the same condition for the remaining word from
z_1=(3z+1)/2^w_0. Induction proves sufficiency and necessity.
Positivity persists under 3z+1.
For u this condition is exactly x=r modulo B.

Assume now S integral and 0<x<S in that residue class. First reduce
DS=R_u+LR_v and cx+R_u=2^(a+H) modulo 2L. Since a-H>=t>=1,
this gives S-x=L modulo 2L. Thus y=(S-x)/L is positive and odd.
The exact identity
$$c(S-x)=2^aS-R_u-LR_v-cx$$
and the stronger residue for x give, after division by L and
reduction modulo 2^(a-H+1),
$$cy\equiv 2^{a-H}-R_v\pmod{2^{a-H+1}}.$$
Here S is odd and H>=1. This is the full word condition for v.
The affine equations then imply the returned sum, proving both
directions of the criterion.

Put U_0=x-Ly=2x-S and U_t=Lx_t-y_t. The difference of the two
affine equations is
$$2^a U_t=c U_0-g.$$
The product U_0 U_t is negative exactly when x lies strictly
between S/2 and S/2+g/(2c). Restricting to 0<x<S gives J.
Equality at an endpoint is not a reversal.

For any positive t-word w with total E, its jth prefix is at most
E-t+j. Summing the geometric bound term by term proves
$$\rho(w)\le 2^{E-t}(3^t-2^t).$$
Both R_u and LR_v are positive and at most
2^(a+H-t)(c-2^t). Therefore
$$|J|\le\frac{|g|}{2c}
 <2^{a+H-t-1}=\frac{B}{2^{t+2}}<B.$$
Two points of the same residue class modulo B are at least B apart,
so at most one lies in J. This gives no information about whether
that one point exists. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/exchanged_seam|changed-forcing width control]]
shows why the numerical width inequality alone cannot give exclusion.
