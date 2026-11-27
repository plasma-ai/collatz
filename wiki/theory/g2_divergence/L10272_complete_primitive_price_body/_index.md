---
name: theory/g2_divergence/L10272_complete_primitive_price_body
title: Complete primitive price body and nonmonotone full-pd renewal
desc: |
  Exact finite optimization over all eligible odd-leading original rays, including earlier anchors, and a full-pd price increase with a fixed-quality repair.
tags: []
sources: []
id: L10272
statement: |
  Fix one positive ordinary shifted three-map source z>=2, an early
  positive-depth anchor T0 and M0=T0+v2(z_T0). For integer q>=2 let
  Gamma consist of all primitive original pairs (A,B), A positive odd,
  V=Az+B nonzero, nu=v2(V)>=M0 and Q=2^nu/(A+abs(B))>=1/q.
  At any positive-depth cut t>=T0, write Y=z_t and a_t=3^k.
  The minimum B_q(t) of the larger intrinsic local price of two distinct
  rays in Gamma exists, is at most Y, and is found by the following
  finite search. It suffices to use positive V=2^nu d, odd 1<=d<=qz,
  max(M0,t-floor(log2 Y))<=nu<=t+floor(log2(Y(Y+1)/d)), and 0<=r<=k.
  Set A=3^r h, with h positive odd, gcd(h,d)=1, r=0 if 3 divides d,
  and 3 not dividing h if r<k. Retain exactly the h satisfying
  max(0,2^nu(d-q)/(z-1))<=A<=2^nu(d+q)/(z+1).
  The primitive local pair is
  (2^max(t-nu,0)h,2^max(nu-t,0)3^(k-r)d-2^max(t-nu,0)hY).
  In each (nu,d,r) slice the nearest two permitted h on each side of
  its real cost minimizer suffice; the two least-price distinct rays
  over all slices give B_q(t). Every selected original has a complete
  odd-scalar representation in the original bank of T0, with its row
  and endpoint prices separate from this intrinsic price.
  For z=28, T0=0, q=2, the actual full-pd first return 23 to 26 has
  B_2(23)=2 and B_2(26)=3 although z_s>=28 through s=27.
  At q=8 these prices are 2 and 2. Thus monotone renewal from full pd
  and the finite original floor is false at q=2, while this witness
  does not refute a lower fixed-quality repair or a cofinal DIV law.
status: proved
tier: 0
depends_on: [L10268, L10270]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T05:12:08Z
---

# Complete primitive price body and nonmonotone full-pd renewal

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10272_complete_primitive_price_body/_proof|_proof]]: Complete search bounds, convex slice optimization, original-bank payment and a transparent nonmonotone full-pd witness.

***

**Standing.** Complete author argument, tier 0; no independent examination
or formal verification. The claim gives an exact optimizer and a finite
counterexample to one proposed transition inequality. L528 remains open.

The [_proof.md](_proof.md) gives the finite reduction, complete normalization,
actual counterexample and successful fixed-quality repair.

**Dependency roles.** [[theory/g2_divergence/L10268_earliest_odd_root_image/_index|L10268 supplies the complete old-bank odd-scalar representation]];
[[theory/g2_divergence/L10270_complete_local_signed_price/_index|L10270 supplies both full coefficient contents and the intrinsic local coordinates]].

**Role in the whole-target sketch.** The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/primitive_tail_body/_index|primitive-tail-body argument retains the open cofinal acquisition step and its tested repairs]].
Its [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/primitive_tail_body/evidence/_index|executable evidence reconstructs every selected original and its complete paid row]].

## Roadmap

A source-dependent fixed q and an amortized estimate for this complete body
could replace the false monotone inequality. Neither such an estimate nor
the sufficient cofinal rate is a conclusion of this claim.
