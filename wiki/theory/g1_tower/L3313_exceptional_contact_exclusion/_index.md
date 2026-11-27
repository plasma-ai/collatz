---
name: theory/g1_tower/L3313_exceptional_contact_exclusion
desc: |
  Cofinal quadratic-size contacts exclude a positive integer bank for
  nonnegative integral series of radius at least one, without a periodic
  description of the exceptional approximants.
tags: []
sources: []
id: L3313
statement: |
  Let f(Z)=sum_(k>=0)c_k Z^k be nonrational over Q, with nonnegative
  integer coefficients and complex radius of convergence at least one.
  Put xi=2/3, C_D=max(1,c_0,...,c_(2D)) and
  H_D=(D+1)(1+(D+1)C_D) D! C_D^D for D>=1.
  A coprime rational approximant A/B of maximum degree D and finite
  contact N=ord_Z(Bf-A)>2D has an integral primitive representative
  with ||A||_1+||B||_1<=H_D. For any fixed 2/3<r<1, put
  K_r=max(1,f(r)). If a positive integer Y satisfies f_2(xi)=-Y,
  this approximant cannot satisfy both
  (r/xi)^N > 3^D K_r H_D and 2^N > Y 3^D H_D.
  Consequently, if there are such approximants with D tending to
  infinity and limsup N/D^2>0, no positive integer Y has f_2(xi)=-Y.
  In particular, if f_2(xi) is a negative integer, the consecutive
  formal continued-fraction normal degrees satisfy
  d_(i+1)=o(d_i^2). This is an exceptional-contact exclusion,
  not a cofinal metric estimate or a result for all H1 sources.
status: proved
tier: 0
depends_on: [L3309]
created: 2026-10-27T23:27:05Z
updated: 2026-10-27T23:27:05Z
---

# theory/g1_tower/L3313_exceptional_contact_exclusion

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3313_exceptional_contact_exclusion/_proof|_proof]]: Cofactor bounds price a minimal rational approximant; real positivity
excludes its integer root before dyadic divisibility closes the argument.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is
self-contained except for the formal continued-fraction contact formula
used only in the last consequence. No independent review or Lean
verification is recorded.

**Dependency role.**
[[theory/g1_tower/L3309_endpoint_pade_rank/_index|L3309 supplies the consecutive-convergent contact formula]]
N=d_i+d_(i+1). The coefficient, nonvanishing and size arguments do
not use the metric criterion or a periodic description of the word.

The [full-source sketch](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/_index.md)
uses this as a repair for very large exceptional contacts. For literal
coefficients c[p_j]=(2^g_j-1)2^G_j, the condition
G_(j+1)=o(p_j) implies the required coefficient growth bound and
radius at least one. That condition holds for the specified unit-gap
profiles whose average reset depth tends to infinity; it is not
inferred from H1 at present-dominated times alone. One can apply the
theorem to the entire original source, including every fixed prefix.

The proof first excludes a zero value at the same Y, then compares a
nonzero integer with its dyadic divisor. It never replaces the dyadic
value of the series with its positive real value. The positive cyclic
source f(Z)=Z/(1-2Z) has dyadic value -2, but radius 1/2, so its
positive real series does not converge at xi. The minus-sign control
f(Z)=-Z^2/(1-2Z^2) has dyadic value -4 and fails coefficient
positivity. Both are rational with exact pairs of fixed degree.
The seed-seven source is also rational after its finite prefix;
its original root Y=8 is retained. Replacing three by five changes
the clearing price and evaluation point; it gives no assertion
about arbitrary 5x+1 orbits.

**How to verify.** Read the coefficient-kernel rank argument, the
coprimality case in the root test, and both strict inequalities in the
proof. The result is noncomputational; no finite table is used to
establish its asymptotic conclusion.

## Roadmap

The stated exclusion is proved at author standing. The range
N=o(D^2), and sources without the required real radius, still need a
paid nonroot row or a cofinal second-minimum bound.
