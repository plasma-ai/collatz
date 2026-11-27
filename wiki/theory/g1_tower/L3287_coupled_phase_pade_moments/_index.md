---
name: theory/g1_tower/L3287_coupled_phase_pade_moments
desc: |
  A Vandermonde parametrization gives cofinal rank and sign of coupled
  three-phase Pade forms, with primitive height left explicit.
tags: []
sources: []
id: L3287
statement: |
  Fix an odd integer a>=3, q=a/2, z=4/a, w0=z^3, and
  g_r(w)=sum_(u>=0) q^(-ru-3u(u+1)/2) w^u for r=0,1,2.
  Let D>=1 and 0<=delta<=3D be integers. For P_r in Q[w] of
  degree at most D, there exists P_const in Q[w] of degree
  at most D-1 such that R=P_const+sum_r P_r*g_r has order at
  least 4D-delta at zero if and only if there is h in Q[Y]
  of degree at most delta+2 such that, for e=3d-r and x_e=q^e,
  the coefficient of w^d in P_r is
  h(x_e)/(W_e*q^(rd-3d(d-1)/2)*x_e^D), where
  W_e=product_(f=-2,...,3D;f!=e)(x_e-q^f).
  The correspondence with h is linear and bijective, and P_const
  is uniquely determined. Write c_r=(z/q)^r and, for integers k>=0,
  w_k=w0*q^(-3k), b_(r,k)=q^(-rk)*w0^k*q^(-3k(k+1)/2),
  a_(r,k)=sum_(j=0)^(k-1) q^(-rj)*w0^j*q^(-3j(j+1)/2).
  In the case delta=0, for all sufficiently large D+k the point
  alignment P_r(w_k)=theta*c_r*b_(r,k), r=0,1,2, imposes two
  independent conditions on h. Its solution space is one-dimensional,
  with theta nonzero on every
  nonzero solution. Normalize its h to be monic. Uniformly as
  D+k tends to infinity, h(Y) tends coefficientwise to
  (Y-q^(-1))*(Y-q^(-2)); its roots eventually lie one in each
  of (q^(-2),q^(-1)) and (q^(-1),1). After clearing rational
  denominators and full content, the linear polynomial
  P_const(w_k)-theta*sum_r c_r*a_(r,k)-a*theta*X
  has, up to a common sign, strictly positive integer coefficients.
  Their constant-to-slope ratio tends in the real completion to
  (sum_r c_r*g_r(w0))/a. No primitive coefficient-height bound
  or cofinal 2-adic valuation-height surplus is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T18:50:12Z
updated: 2026-10-26T18:50:12Z
---

# theory/g1_tower/L3287_coupled_phase_pade_moments

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3287_coupled_phase_pade_moments/_proof|_proof]]: Consecutive geometric nodes parametrize cancellation; uniform real
estimates prove eventual point-alignment rank and positive coefficients.

[[theory/g1_tower/L3287_coupled_phase_pade_moments/evidence/_index|evidence/]]: Exact cancellation, moment parametrization, primitive values, and
finite mixed-shift cone witnesses, with all arithmetic normalizations.

***

**Standing.** Author-recorded, tier 0; no independent review or formal
verification. The [proof](_proof.md) gives the infinite assertions.
The [exact evidence](evidence/_index.md) checks the parametrization,
point alignment, complete primitive normalization, and finite combinations
of shifts. Finite reductions do not establish an infinite supplier.

The three-phase formal seed is

    rho=-(1/a)*sum_r (z/q)^r*g_r(w0) in Z_2.

The displayed integer linear form is evaluated at this same rho.
Its positive real coefficient ratio is not an identification of the
real series value with its 2-adic value. The sign-minus transport
replaces rho by -rho and reverses the slope sign, preserving the
possible positive-bank roots of that control. Multiplier five is
also included in the exact tests, without an integer-realization claim.

This lemma supplies symbolic coefficients and eventual sign for the
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/coupled_phase_escape|coupled-phase escape sketch]].
It does not prove full rank of the original L3000 Hankel coefficient
matrix, membership in the L3002 lattice, or L527.

## Roadmap

The stated parametrization, rank, root location and coefficient sign
are closed at author standing. The associated escape sketch still
needs a cofinal estimate on the size and full common content of the
integer coefficients, especially after combining shifts. The tested
single forms have negative valuation-height margins, while mixed
families have positive finite witnesses; neither supplies that estimate.
