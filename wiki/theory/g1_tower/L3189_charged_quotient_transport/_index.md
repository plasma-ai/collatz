---
name: theory/g1_tower/L3189_charged_quotient_transport
desc: One degree-and-order shift preserves image and norm, while an extra cancellation condition has an explicit zero-image correction cost.
tags: []
sources: []
id: L3189
statement: |
  For a formal power series f over Q and integers 0<=n<N, let E(n,N) consist of pairs (P,B) of degrees
  at most n with Pf-B=0 modulo q^N. Put theta=2/3,
  pi_n=3^n(P(theta),B(theta)), D_n(P)=sum_i |p_i|2^i3^(n-i), and let
  h_(n,N) be the quotient norm on the image. The map J(P,B)=q(P,B)/2
  takes E(n,N) to E(n+1,N+1), preserving pi and D. On E0=E(n+1,N+1)
  put delta(P,B)=[Pf-B]_(N+1), and E1=ker(delta) in E0. If there is
  u in ker(pi_(n+1)|E0) with delta(u)=1, define R as the minimum D_(n+1)
  of such u and W=max_{D_n(r)<=1}|delta(Jr)| over E(n,N). Then for every
  old image z, h_(n+1,N+2)(z)<=(1+WR)h_(n,N)(z). If delta vanishes
  on J(E(n,N)), transport is free. If E0 and E1 both have image rank two
  and delta is nonzero on E0, the required u exists.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T18:10:00Z
updated: 2026-10-26T18:12:18Z
---

# theory/g1_tower/L3189_charged_quotient_transport

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3189_charged_quotient_transport/_proof|_proof]]: A norm-preserving shift followed by a zero-image discrepancy correction proves the charged bound.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md) constructs
the correction explicitly. At a rank drop its existence is not asserted.
There is no uniform bound here on the accumulated product of charges.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/prefix_selection/transport_geometry|complete polygon comparison]]
gives a finite counterexample to free transport along an arbitrary cutoff
step and explains the remaining height estimate.

## How to verify

Check the shift identity and triangle inequality in the proof. The linked
evidence certifies whole quotient polygons and their global dilation.

## Roadmap

The stated conditional cost bound is complete. Controlling successive costs
using the arithmetic of one integer H1 orbit remains open.
