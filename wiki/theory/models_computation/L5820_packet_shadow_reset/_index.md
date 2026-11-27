---
name: theory/models_computation/L5820_packet_shadow_reset
desc: A guarded affine reset converts a packet's ternary reserve into an unbounded inverse tail and captures infinitely many expanding packets below their original indices.
tags: []
sources: []
id: L5820
statement: |
  Let S(n)=(3n+1)/2 for odd n, 3n/4 for n=0 mod 4, and
  (n-2)/4 for n=2 mod 4, on nonnegative integers. Its inverse
  branches are P(y)=4y+2, U(y)=4y/3 for 3|y, and
  V(y)=(2y-1)/3 for y=2 mod 3. For every x=953 mod 1024,
  x>=0, six forward steps followed in chronological order by
  P,V,P,V,U end at H(x)=(3x+5)/4, so S^6(x)=S^5(H(x)).
  For r>=1, k>=0 and positive odd u prime to 3, put
  q=4*3^k*u, n=q*8^r-3, and X=q*9^r-3. If X=953 mod 1024,
  then K=2r+k+1 and m=2^K*u-1 satisfy 0<=m<n and
  S^(2r+6)(n)=S^(K+5)(m). The certificate's inverse suffix
  is P,V,P,V,U followed by K copies of V. In particular,
  every r=20 mod 32 gives this capture for n=60*8^r-3 at
  m=20*4^r-1. If additionally q*8^r=210 mod 243, then
  a=(64*q*8^r-237)/81 is a positive integer with
  (v2(a+1),v3(a),v2(a+3))=(2,0,1), S^4(a)=n, and m<a.
  Thus S^(2r+10)(a)=S^(K+5)(m). For every r>=1 the two
  displayed congruences on q have positive simultaneous solutions.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T08:00:00Z
updated: 2026-10-27T08:08:01Z
---

# theory/models_computation/L5820_packet_shadow_reset

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5820_packet_shadow_reset/_proof|_proof]]: Exact affine guards and a decreasing inverse-tail counter give packet and delayed-stem certificates with one unchanged original threshold.

[[theory/models_computation/L5820_packet_shadow_reset/evidence/_index|evidence/]]: Exact replay of the reset cylinder, parameterized inverse tails, delayed stems and native control basins.

***

The [proof](_proof.md) supplies every forward guard, inverse guard and
smaller-endpoint comparison. The inverse tail grows with the packet
exponent. A fixed post-packet word followed by a fixed inverse word
cannot cover an infinite progression of expanding packets; that
observation does not exclude the present recursive production.

The [[research/basin_section_rigidity/stateful_descent/capture|complete
smaller-orbit formulation]] explains the consumer: a certified smaller
endpoint terminates under strong induction on the unchanged original
index. The present guards cover a proper part of the packet family.
They do not prove a selector for every original integer, or convergence
of the whole family.

## Standing and evidence

Author-recorded proof, tier 0. Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L5820_packet_shadow_reset/evidence/main.py
```

The checks replay the affine production, its exact residue class,
packet certificates, and delayed stems, using integer and rational
arithmetic. The infinite parameter statements are proved algebraically.

## Roadmap

The stated production has no remaining author proof gap. Coverage of
the complementary guards and a terminating global selector remain open.
