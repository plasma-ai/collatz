---
name: theory/g1_tower/L12553_normal_head_boundary_reduction
title: Exact boundary reduction for a selected quadratic head
desc: |
  The selected head dual reduces to a tail torus with only the complete coefficient-mass loss; full integer periods give explicit selected projector rows.
tags: []
sources: []
id: L12553
statement: |
  For m>=3 and an integer formal series F with nonnegative coefficients, let Lambda_m
  be the integral normal quadratic contact lattice with deg P0<=m-1,
  deg P1,P2<=m-2 and contact 2m-2. Assume h(A)=-[z^(m-1)]P0 is nontrivial
  modulo 3. Put f_j(k)=[z^k]F^j, U=2m-2, N=2m-2, b_(j,a)=f_j(m-1-a)/3
  and T_((j,a),ell)=f_j(ell-a), with j=1,2, 0<=a<=m-2, m<=ell<N.
  If delta_h is the distance of the specified head-character coset in the
  Euclidean dual of the rho-weighted lattice, rho=2/3, and
  eta=min_(u in Z^U,s in R^(m-2)) ||diag(rho^(-a))(b+u+Ts)||_2,
  then delta_h<=eta<=sqrt(1+B1^2+B2^2)delta_h, where
  Bj=sum_(k<N)f_j(k)rho^k. If H is an integer row basis of T, write
  T=BH with B integral and choose an integer left inverse L of B.
  The full periods of s are exactly those with Hs integral, including
  ker H. For P=I-BL, eta>=1/(3 max_i||row_i(P)diag(rho^a)||_2), and
  some row of P completes integrally to a normal form with nonzero head
  modulo 3. These statements allow rank-deficient T and assert no
  cofinal price bound for the completed selected row.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T15:00:44Z
---

# Exact boundary reduction for a selected quadratic head

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12553_normal_head_boundary_reduction/_proof|_proof]]: Freezing the complete low head costs only the coefficient mass; a saturated tail image supplies exact periods and paid integer projectors.

***

The [proof](_proof.md) states the complete conventions and limitations.
This result supplies the corresponding held link in
[[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/_index|the selected-quadratic L527 sketch]].

**Standing.** Author-recorded proof, tier 0. No independent examination or
formal verification is claimed. L527 and its cofinal selected-price
supplier remain open.

**How to verify.** Read the exact statement and [proof](_proof.md).
The finite illustrations are checked by
[[theory/g1_tower/L12557_selected_quadratic_certificates/_index|L12557's full replay]];
those finite checks do not establish the general theorem or its open cofinal extension.

## Roadmap

The exact reduction is closed at author standing. A cofinal bound for one selected completed row or its specified dual distance remains open.
