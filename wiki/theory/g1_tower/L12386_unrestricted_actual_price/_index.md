---
name: theory/g1_tower/L12386_unrestricted_actual_price
desc: Unrestricted primitive actual image price forgets every finite lattice index and has a sharp positive-integer ceiling.
tags: []
sources: []
id: L12386
statement: |
  For xi in Z_2 and a nonzero pair (a,b) in Z^2 with a xi+b!=0, set
  g=gcd(a,b), H=(|a|+|b|)/g and m_xi(a,b)=v2(a xi+b)-v2(g)-bit_length(H).
  Every rank-two sublattice L of Z^2 has exactly the same attainable
  primitive directions and actual margins as Z^2. For a positive integer
  C their maximum is ceil(log2 C)-1. For xi=p/q in lowest terms with
  q>0 odd, every such margin is strictly below log2 max(|p|,q).
  For irrational xi in Z_2 the margins are unbounded even in any one
  fixed rank-two L. These assertions put no bound on a polynomial
  coefficient lift, image height or prescribed common-floor price.
status: proved
tier: 0
depends_on: []
created: '2026-10-29T19:50:00Z'
updated: 2026-10-29T19:56:01Z
---

# theory/g1_tower/L12386_unrestricted_actual_price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12386_unrestricted_actual_price/_proof|_proof]]: Scalar invariance, a division algorithm and a finite pigeonhole argument give the price classification.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is elementary.
No conclusion about rationality of an H1 source or affordable contact lifts
is asserted.

**How to verify.** Read the proof and run the
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/_index|complete evidence entry point]].
The price-control checks construct sharp finite witnesses and distinguish
actual valuation from a prescribed lower bound on valuation.

**Research role.** [[research/spine_potential/g1_tower_kill_l527/direct_confluence/price_controls|The price analysis]]
uses the ceiling as the fixed-integer consumer. Any useful quantitative
selection theorem must also price its full coefficient lift.

## Roadmap

The stated price classification is proved at author scope. The source-conditioned
coefficient and image estimate remains open.
