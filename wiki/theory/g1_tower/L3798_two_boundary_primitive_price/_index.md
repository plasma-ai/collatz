---
name: theory/g1_tower/L3798_two_boundary_primitive_price
desc: Exact two-boundary primitive prices retain terminal ternary content and both denominator heights.
tags: []
sources: []
id: L3798
statement: |
  For positive integers M,m,N,S and reduced rational centers q0,q
  with A=M+q0>0 and B=m+q>0, let b=den(q0), d=den(q), L=lcm(b,d),
  alpha=bA, beta=dB, U=LA, V=LB, R=2^N V-3^S U !=0,
  g=gcd(3^S U,R), Q=R/g, H(u/v)=max(abs(u),v), and
  W=(M+1)H(q0)H(q)out(Q), where out removes factors two and three.
  Then gcd(U,V)=gcd(alpha,beta), out(g)=gcd(out(alpha),out(beta)), and,
  with delta=abs(B-3^S A/2^N),
  W>=min(2^N,3^S(M+1)/(m+1),2^N delta/(m+1)).
  Writing b'=b/gcd(b,d), d'=d/gcd(b,d), in the main valuation case
  v2(U)<N+v2(V) and v3(V)<S+v3(U), the sharper bound is
  W>=2^N delta b H(q)(d'/2^v2(d'))
     *3^(v3(alpha)-v3(b')-v3(beta)).
  The purported bound W>=min(2^(N-1),3^S,2^(N-1)delta) is false,
  even on the normalized complete integer word starting at 255;
  M=1,m=13,N=9,S=8,q0=0,q=1/2 gives W=52 and delta=351/512.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-28T11:07:20Z
updated: 2026-12-04T02:12:50Z
---

# theory/g1_tower/L3798_two_boundary_primitive_price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3798_two_boundary_primitive_price/_proof|_proof]]: Exact two-boundary primitive prices retain terminal ternary content and both denominator heights.

***

The [proof](_proof.md) gives the exact finite algebra and the stated
scope. This is an author-recorded result, tier 0; no independent review,
formal verification, or solution of L527 is claimed.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/_index|endpoint-direction approach]] explains its role in
the open cofinal upper-charge construction. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/evidence/_index|portable finite evidence]] checks the displayed
identities and controls; its finite domains do not prove an infinite-path
exclusion.

## Roadmap

The stated result is closed at author standing. The cofinal supplier and the arbitrary-length fixed-bank cycle obligation remain open; neither follows by passing to a growing dimension in a fixed-dimensional constant.
