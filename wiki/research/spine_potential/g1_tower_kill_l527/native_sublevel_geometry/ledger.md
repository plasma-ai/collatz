---
name: research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/ledger
desc: "Complete native residuals, affine sublevels, Jensen mass and tail accounting."
tags: []
sources: []
created: 2026-10-29T13:30:00Z
updated: 2026-10-29T13:30:00Z
---

# research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/ledger

***

All statements on this page are author-recorded.

Write v_t=x_t+1, chi(q)=product_p z_p^{v_p(q)}, and integrate with normalized
product Haar measure in time s and the prime circles. Put

    Z_N=sum_(t<N) s^t chi(v_t),  w=s chi(3/2),  R_N=(1-w)Z_N,
    M(P)=integral log(1+|P|^2),
    m(P)=integral log|P|,  d(P)=integral log^-|P|.

A head is time zero or the time after an even step. At head tau_b write
v_(tau_b)=2^(d_b)m_b, m_b odd, L_b=d_b+1. A complete head cut h_J has

    R_(h_J)=sum_(b<J) c_b(1-w^L_b), c_b=s^tau_b chi(v_(tau_b)).       (1)

This is a complete residual, not an odd-only selection. Its 2J characters
are distinct. At a shared time the actual new head and the virtual old
endpoint are (X+1)/2 and 3X/2 with X an odd positive integer; equality
would require X=1/2. Thus ||R||_2^2=2J and M(R)<=log(1+2J).

The change (s,z_2,z_3,...) -> (w,z_2,z_3,...) is unimodular and preserves
Haar measure. In these coordinates c_b=w^tau_b chi(Q_b),
Q_b=v_(tau_b)(2/3)^tau_b. A prime at least five affects a block's two
endpoints by the same exponent v_p(m_b).

For every nonzero integer Laurent polynomial P, m(P)>=0. In one variable,
factorization and the circular mean of log|z-alpha| give Jensen's formula.
In several variables apply that inequality to the leading coefficient,
then induct. The positive logarithm is bounded on the torus; the finite
lower mean supplied inductively proves integrability of its negative part
as well. Monomial factors have modulus one and do not affect the argument.

Pointwise, with L=log|P|,

    log(1+exp(2L))=2L+2max(-L,0)+log(1+exp(-2|L|)),
    M(P)=2m(P)+2d(P)+epsilon(P), 0<=epsilon(P)<=log 2.              (2)

Also d(P)=integral_(u>=0) mu{|P|<exp(-u)} du. No tail is omitted.
Since m(1-w)=0, m(R_N)=m(Z_N). Moreover

    |M(R_N)-M(Z_N)|<=log 4.                                      (3)

For one direction use |1-w|^2<=4. For the other, first write
M(Z)=integral log(|1-w|^2+|R|^2); the possible logarithmic ratio is bounded
by log^-|1-w|^2, whose mean equals the mean of log^+|1-w|^2<=log4.

For an affine slice A+Bz, put a=|A|^2, b=|B|^2,

    alpha=1+a+b, D=(alpha+sqrt(alpha^2-4ab))/2.

Factoring alpha+2|AB|cos(theta) as D times a unit-disk binomial modulus
square gives integral_z log(1+|A+Bz|^2)=log D. Jensen similarly gives
integral_z log|A+Bz|=log max(|A|,|B|). The exact sublevel measure is

    0,                         epsilon<||A|-|B||,
    arccos((a+b-epsilon^2)/(2|AB|))/pi,  between the two thresholds,
    1,                         epsilon>|A|+|B|,                  (4)

with the constant case handled separately when AB=0. Endpoint equalities
have the usual zero-measure interpretation. These formulas retain A,
the complete old coefficient polynomial.

Since log^+|A+Bz|<=log2+log^+max(|A|,|B|),

    integral_z log^-|A+Bz|<=log2+log^-max(|A|,|B|).                (5)

Let c0=integral log^-|1-w|=(1/pi)integral_0^(pi/3)
-log(2sin(theta/2)) dtheta, approximately 0.323066. A private-prime
block gives B=unit*(1-w^L), hence d(R)<=log2+c0. This is a valid tail
bound, not a bound for m(R).
