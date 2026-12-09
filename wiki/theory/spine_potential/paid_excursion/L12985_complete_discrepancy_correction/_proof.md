---
name: theory/spine_potential/paid_excursion/L12985_complete_discrepancy_correction/_proof
title: "L12985: Complete discrepancy correction and the missing direction"
desc: "Author argument for the stated scope of L12985."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# L12985: Complete discrepancy correction and the missing direction

***

## Complete row cost

The inner product associated with N makes u orthogonal to W: the derivative
of N(u+s b) at s=0 vanishes for every b in W. A next-bank source-one
vector is exactly u+b with b in W and r_h.b=-delta. If delta=0, u is
already the next minimizer. If delta is nonzero, next-bank feasibility
makes the row functional nonzero on W. Its Riesz vector gives minimum
squared norm delta^2/||r_h restricted to W||_*^2. Orthogonality proves
the formula for L. This handles redundant rows without an undefined
zero-times-infinity expression.

## The entire shift-difference subspace

For any p whose degree is at most K-1, S((z-1)p)=delta_0(p), and
r_i.((z-1)p)=delta_(i+1)(p)-delta_i(p). If p annihilates rows0 through h,
these equations give (z-1)p in D. Conversely, b in D has b(1)=0, so
polynomial division gives b=(z-1)p. Its zero source gives delta_0(p)=0;
its h row equations propagate this zero through delta_h(p). Hence
D=(z-1)V_(h+1,K-1).

For p in V_(h+k,K-k), shifting shows that (z^k-1)p annihilates the old
rows, has source equal to the sum of p's first k discrepancies, and has
coefficient sum zero. It therefore lies in D. Larger k and combinations
of shifts cannot leave D. No generic rank assumption is used.

## Restoring the complementary direction

When ell is nonzero on W, its minimum-norm vector q of value one is
orthogonal to D. Thus W=D orthogonal-direct-sum span(q). The squared
dual norm of r_h on span(q) is gamma^2/tau, so the squared dual norms
add and give the stated full correction. The vector
v=u-(delta/gamma)q has source one and zero new discrepancy when gamma
is nonzero. Orthogonality gives its displayed norm.

Write g=P Gamma, d=||g||_w^2 and b=<alpha,g>_w. The coefficient vector
u is w*g/d. The residual alpha-(b/d)g represents ell restricted to W.
It follows by substitution that the single-direction correction is

    v=w*(zeta*g-<z,g>_w*alpha)/(d*zeta-b*<z,g>_w)
     =w*(zeta*f-t*alpha)/S(w*(zeta*f-t*alpha)).

The denominator is nonzero under gamma!=0. Every source is the actual
functional S, not a generator of an integer image.

For a useful scalar form set a=||alpha||_w^2,
r=-<alpha,f>_w/a, f_perp=f+r alpha, e=||f_perp||_w^2,
and omega=<z,f_perp>_w. The nondegenerate construction gives

    N(v)=(e*zeta^2+a*omega^2)/(e*zeta-a*omega*(m-r))^2.

Indeed the unnormalized coefficient vector is
w*(zeta*f_perp-omega*alpha), with the two terms orthogonal; its actual
source is the denominator before squaring. The formula is a price
identity and supplies no uniform upper bound.

## Complete finite native words

On one fixed shortcut word, lambda_j and Gamma_j-m depend only on the
word. All quantities in the unnormalized source-plane vector are therefore
fixed. Its source is A m+B and its norm is fixed. If A!=0, its normalized
price has the form C/(m-r_CM)^2, with C>0 and r_CM=-B/A.

Each length-N parity word specifies one residue R modulo2^N. One can
prove this inductively: after n prescribed branches the state is an
integer affine expression with odd leading coefficient divided by2^n;
the next parity selects exactly one of the two lifts modulo2^(n+1).
(This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)
The positive realizers are m=R+t2^N>0. If none is r_CM, minimizing
|m-r_CM| over this progression is achieved at a lattice index adjacent
to (r_CM-first)/2^N, clipped at the first positive representative.
This maximizes the price. If an admitted zero exists, the source-plane
construction is infeasible there. If A=0, its source and price are
constant or the construction is everywhere infeasible.

Coefficient liveness depends only on the finite word. This reduces a
finite-word family to one or two integer checks. It does not replace one
fixed original by different sources at increasing horizons.
