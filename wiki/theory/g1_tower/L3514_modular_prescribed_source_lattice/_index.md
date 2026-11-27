---
name: theory/g1_tower/L3514_modular_prescribed_source_lattice
title: Evaluated-contact lattices with a prescribed coefficient
desc: A single certified dyadic congruence defines an exact source lattice whose prescribed-coordinate projection is surjective under a simple coefficient condition.
tags: []
sources: []
id: L3514
statement: |
  Let p>=3 be odd, q=2/p, and f be an integer-coefficient formal
  power series with f_0=1. Let D,J,L,nu be integers with D>=1,
  1<=J<=L, and nu>=L+1. Set P_0=z-[f]_(<=L) and
  P_(k,j)=x^j z^k-[x^j f^k]_(<=L) for 1<=k<=D, J<=j<=L.
  Let r_i be p^L P_i(q,f(q)) modulo 2^nu, computed from the
  coefficients of f of indices less than nu. The integer lattice
  Lambda={a: sum_i a_i r_i=0 modulo 2^nu} has index
  2^nu/gcd(2^nu,r_0,...,r_m). Every corresponding literal source
  P=sum_i a_i P_i has formal contact at least L+1 and its
  integral image p^L P(q,z) has certified dyadic order at least nu
  at f(q). If f_d is odd for some 1<=d<=L-J, then
  gcd(2^nu,r_1,...,r_m)=2^(L+1), the index is 2^(nu-L-1),
  and projection of Lambda onto a_0 is all Z. In particular a
  source with a_0=1 exists at every such precision. No bound on
  its coefficient height, norm, or nonvanishing at an integer bank
  is included in this conclusion.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T13:47:48Z
updated: 2026-10-27T13:47:48Z
---

# Evaluated-contact lattices with a prescribed coefficient

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3514_modular_prescribed_source_lattice/_proof|_proof]]: A homomorphism to a cyclic dyadic group and an adjacent-column identity give the exact lattice index and prescribed-coordinate projection.

***

The [proof](_proof.md) is author-recorded at tier 0, without independent
review or Lean proof. These sources retain the entire numerator
truncation. Their higher precision is certified after evaluation, not
by imposing zero formal coefficients above degree $L$.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/_index|modular-contact construction]] uses this lattice with a separate sign guard and full primitive cost.
The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/evidence/_index|retained literal witnesses]] check finite instances. Surjectivity of the prescribed coordinate
does not bound the price of its integer lift.

## Roadmap

The lattice and projection assertions are proved at the recorded standing.
An H1-specific cost bound on a prescribed sign-guarded lift is open.
