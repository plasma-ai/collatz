---
name: theory/g2_divergence/L4410_three_row_positive_schur_defect/_proof
title: The branch term in the normalized time factor
desc: The exact factor for u^3+s*u^5+s^2*u^8 has a time-one coefficient with an interior square-root branch that no nonzero analytic factor can remove.
tags: []
sources: []
created: 2026-10-26T22:20:00Z
updated: 2026-10-26T22:20:00Z
---

# The branch term in the normalized time factor

We prove [[theory/g2_divergence/L4410_three_row_positive_schur_defect/_index|the
three-row strict-defect claim]]. On the spatial circle put

$$
R_1=u^2+u^3,\quad R_2=u^5,\quad C=2+u+u^{-1},
\quad t=1+\sqrt{9-C},\quad
z=\frac{t+\sqrt{t^2-4}}2,\quad W=\sqrt z.
$$

The positive square roots give t>2 and z>1. The time spectral
factor of w=1+|u^3+su^5+s^2u^8|^2 is

$$
Q(s,u)=W+\frac{R_1}{W+1/W}s+\frac{R_2}{W}s^2.
\tag{1}
$$

The s^2 coefficient of |Q|^2 is R_2. The s coefficient is
R_1 because R_2 bar(R_1)=R_1. Its constant coefficient is

$$
z+z^{-1}+\frac{Cz}{(z+1)^2}=t+\frac{C}{t+2}=4.
$$

To check that this factor is outer, write u=exp(i theta) and
rotate the time variable by u^(5/2). The polynomial becomes
W+aZ+Z^2/W, with real a=2 cos(theta/2)/(W+1/W) and |a|<2.
The roots of 1+ay+y^2 have modulus one, so the two time zeros
of Q have modulus W>1. Hence the normalized time-outer
minimizer is W/Q. Its time-one coefficient is

$$
r_1(u)=-\frac{u^2+u^3}{z(u)+1}.
\tag{2}
$$

Continue this expression inward along the real interval
beta<u<1, beta=3-2sqrt(2). At beta, u+u^(-1)=6, t=2, z=1,
and dt/du=(-1+u^(-2))/(2sqrt(7-u-u^(-1))) is nonzero.
Thus z-1 has a nonzero square-root term in u-beta. So does
r_1, since beta^2+beta^3 is nonzero and the derivative of
1/(z+1) at z=1 is nonzero.

If <v,Delta v>=0, the attained minimum in
[[theory/g2_divergence/L4408_phase_corrected_graph_projection/_index|L4408's
weighted orthogonality formula]] forces the minimizing analytic
function to equal vW/Q. In particular v r_1 must be holomorphic
in the disk. A nonzero analytic v has only a finite-order zero
at beta. Multiplying (2) by such a v leaves a nonzero
half-integer-power term, which cannot extend holomorphically
through beta. This contradiction proves the claim.

The prefix 3,5,8 is the beginning of the complete orbit
3,5,8,4,2,1,2,1,... . Multiplying F by u^2 gives the first
three rows of the signed cycle 5,7,10; boundary weights,
energies, and the defect are unchanged by that common shift.
