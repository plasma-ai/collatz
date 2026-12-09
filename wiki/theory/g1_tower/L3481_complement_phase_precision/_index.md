---
name: theory/g1_tower/L3481_complement_phase_precision
title: Precision lost by a shared complementary-phase approximation
desc: |
  The min-plus order equals the even count on a nondecreasing gap ramp.
  A shared approximation to the sum and product of the two Thue-Morse
  phases loses its advertised order to coefficient content after the
  quadratic coefficient is eliminated at 2/3.
tags: []
sources: []
id: L3481
statement: |
  Let S_0=0 and S_(j+1)-S_j be positive nondecreasing integers, and put
  E_n=#{j:S_j<=n}, E_-1=0. For every D>=1 and m>=0, the minimum
  sigma_D(m) of E_n0+sum_(i=1)^(r-1)E_(ni-1), over 1<=r<=D and
  nonnegative parts summing to m, equals E_m. Specialize to d_0=2,
  d_(j+1)=d_j+1+tau(j), with tau the binary digit parity, and let S'_j
  be the complementary ramp with d'_0=2 and increment 2-tau(j). Set
  f=sum 2^j*q^S_j, g=sum 2^j*q^S'_j, U=f+g, V=f*g. For integers
  0<=L<M, if A in Z[q]
  has degree at most L, A(2/3)=0, and both AU and AV have zero
  coefficients for L<n<=M, let B_U,B_V be their degree-L truncations.
  Put a=-3^L*B_U(2/3), b=-3^L*B_V(2/3), T=M+1+E_(M-L).
  Then a and b are divisible by 2^(T-1). If (a,b) is nonzero and
  G=gcd(a,b), then 2^T*(G/2^v2(G))/(abs(a)+abs(b)) <= 2.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# Precision lost by a shared complementary-phase approximation

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3481_complement_phase_precision/_proof|_proof]]: An exact min-plus identity on nondecreasing gaps and a uniform bound
for the primitive statistic of a shared complementary-phase auxiliary.

***

The [proof](_proof.md) is elementary and self-contained. Standing is
author-recorded, tier 0; no independent review is claimed.

Since f^2-Uf+V=0, the two shared approximations give the quadratic
auxiliary A*f^2-B_U*f+B_V. Its coefficient of f^2 vanishes at 2/3.
The theorem bounds the resulting primitive statistic in the
[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/_index|same-sign certificate argument]].
Consequently this construction cannot make that statistic tend to infinity
using the advertised order T. It does not bound an additional divisibility
gain obtained from a separate arithmetic argument, or other nonlinear
constructions.

The min-plus identity also applies to constant gaps. It asserts no nonzero
certificate for cyclic integer banks. The coefficient-content argument works
at 2/p for any odd p; its obstruction is not specific to multiplier three.

The
[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/phase_auxiliaries|phase auxiliary note]]
records the finite tests and the repaired construction.

## How to verify

Read the exposed proof. The finite research fixtures have a separate checker
linked from the phase auxiliary note; they illustrate the construction and
are not a finite reduction of this all-order theorem.

## Roadmap

The stated min-plus order identity and shared-approximation content loss are closed at author standing (tier 0; no independent review or Lean formalization). Obtaining additional divisibility gain or an alternative nonlinear construction in [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/phase_auxiliaries|the phase-auxiliary analysis]] remains open.
