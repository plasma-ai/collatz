---
name: theory/g1_tower/L3304_two_phase_prefix_transition
desc: |
  Exact phase-window image transitions and a uniform two-coordinate
  norm comparison retain the complete original-prefix price.
tags: []
sources: []
id: L3304
statement: |
  In the h=4,d=1 ramp, take L3299's full integer source U_m,V_m
  at anchor 4(m-2), m>=2, D=4m,L=8m. Put k=2m(m-1)-3,
  e=4m-8,R=k-1,T=e+k+8m+5, z=2/3 and t=z^m. For the literal
  complete prefix F_pre put f_m=F_pre(z), gamma_m=2^e z^k,
  a_i=3^D A_i(z), b_i=3^D B_i(z), and let E_m have rows
  3(b_i,f_m b_i+gamma_m a_i). Its integral coordinate domain
  Lambda_m is the filter v_U p+v_V q=0 mod 3^R on the undivided
  original numerators. Then H_m E_m=E_(m+1), where
  B(t)=81+36t+48t^2+40t^3+256t^4 and
  H_m=((24t^3,-8t^3),(512t-3B(t),B(t))). Its determinant is
  4096t^4, its maximum absolute row sum is at most 324, and the
  maximum absolute row sum of its inverse lies between
  81/(4096t^4) and 243/(4096t^4). For any integer row bases W_m
  of Lambda_m, W_(m+1) H_m W_m^(-1) is integral with Smith
  factors 1,2^(4m+12). This transition preserves evaluated images;
  it does not identify the two polynomial sources.
  For (A,B)=pU_m+qV_m, C(Z)=B(Z)F_pre(Z)+2^e Z^k A(Z), and
  Cfull=N_(D+k)(B)+N_(D+k)(C), where
  N_j(P)=sum_l |P_l|2^l 3^(j-l), put nu_m(p,q)=t^3|p|+|q|.
  For every integral p,q,
  (601/729)3^(D+1)nu_m <= Cfull/3^R <=172*3^(D+1)nu_m.
  The cost comparison does not assert a short escaping class.
status: proved
tier: 0
depends_on: [L3299]
created: 2026-10-27T16:00:00Z
updated: 2026-10-27T16:12:58Z
---

# theory/g1_tower/L3304_two_phase_prefix_transition

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3304_two_phase_prefix_transition/_proof|_proof]]: Four-reset prefix composition gives the exact transition; two
literal coefficients and weighted products give both price bounds.

[[theory/g1_tower/L3304_two_phase_prefix_transition/evidence/_index|evidence/]]: Exact source, prefix, image, inverse and coefficient-norm checks
for adjacent four-phase cuts and compatible integer realizers.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is not
independently reviewed. The [evidence](evidence/_index.md) reconstructs
the actual sources, complete prefixes, filters, coefficient prices,
both transition maps and finite compatible integer evaluations.

The cost comparison is two-sided and uniform in m. It sharpens the
sufficient coordinate estimate in the
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/phase_windows|paid phase-window construction]].
The transition's Smith factors permit an entire new congruence to
concentrate in one direction. Neither those factors nor the bounded
forward operator prove a bound on the escaping minimum.

The cofinal escape estimate and arbitrary-H1 selection remain open.
This is not a proof of L3002, L1467 or L527, or a certified keystone.
Both signs retain the same transition after changing the sign of the
constant image column; no cyclic or seed-seven root is removed.

## Roadmap

The source price and image transition are closed at author standing.
The linked construction states the remaining weighted congruence
problem and a sufficient balance estimate.
