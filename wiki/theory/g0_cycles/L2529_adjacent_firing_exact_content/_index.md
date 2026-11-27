---
name: theory/g0_cycles/L2529_adjacent_firing_exact_content
desc: >-
  L2529: Two adjacent legal firing observations and consecutive anchor
  degrees recover the full true divisor without alias surplus.
tags: []
sources: []
id: L2529
statement: >-
  Let K>=2, E>=1, Q=2^E, D=Q-3^K nonzero, c=2^t for an integer
  t>=0, and H in Z[X] of degree less than K. For n=K,K+1 put
  F_n=X^n-3^(n-K)Q and R_n(Z)=Res_X(F_n,H+Zc(X-3)). If c_n is
  the content of R_n with all factors two and three removed, then
  each c_n is a positive divisor of abs(D) and
  gcd(c_K,c_(K+1))=gcd(abs(D),H(3)), with full prime powers.
  For a normalized literal unit source whose balanced labels epsilon_i
  lie in {1,2}, this pair of contents is available from h=4f and the single legal
  firing h'=h-M e_(K-1), with H=P_h and c=2^T_(K-1).
status: proved
tier: 0
depends_on: [L2494]
created: 2026-10-27T23:05:00Z
updated: 2026-10-27T23:07:57Z
---

# theory/g0_cycles/L2529_adjacent_firing_exact_content

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2529_adjacent_firing_exact_content/_proof|_proof]]: Leading and subleading resultant coefficients prove exact adjacent-firing content, including prime powers and legal access.

***

The [proof](_proof.md) uses the leading and subleading coefficients
of two resultant pencils. Consecutive anchor degrees remove the
ramification surplus that either anchor alone can retain.

**Dependency role.**
[[theory/g0_cycles/L2494_balanced_closure_stabilization/_index|L2494]]
supplies the balanced source and integral legal-firing interpretation.
The coefficient identity itself holds for arbitrary H as stated.

**Standing.** Author-recorded, tier 0. The identity is not a strict
divisor estimate and does not settle the positive cycle target.

## How to verify

Read the
[[research/g0_cycles/shared_integer_values/coupled_pencils/adjacent_firing|coefficient proof and legal access argument]],
then run the
[[research/g0_cycles/shared_integer_values/coupled_pencils/evidence/_index|exact evidence entry point]].
Default and quick modes check all 215 retained small sources, both ramification
directions, all nine physical controls, and the compact critical source.

## Roadmap

No gap is asserted in the identity. A literal-unit estimate forcing its
content below D remains open. These observations differ from the
stabilized observations in L2526; that supplier is neither proved nor
refuted by this identity.
