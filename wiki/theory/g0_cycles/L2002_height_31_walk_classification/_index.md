---
name: theory/g0_cycles/L2002_height_31_walk_classification
desc: "Every M-integral constant-height-31 odd-reversal word is a seed-one pass family and has coprime sum conductor."
tags: []
sources: []
id: L2002
statement: |
  Let w be a positive exponent word of length 2t and total 2a with
  D=2^a-3^t>0 and constant absolute half-height 31. If M=2^a+3^t
  divides rho(w), its closed oriented difference walk is a concatenation
  of m passes from 1 to -715827883 followed by reversal back to 1,
  with K intervening windings around that vertex's normal cycle.
  Here m is positive odd, K>=0, t=11545611 m+23091222 K and
  a=23091106 m+46185374 K. Consequently gcd(2^31+1,D)=1.
  The oriented difference is W_i=sign(h_i)2^(-min(h_i,0))
  (x_i-2^h_i x_(i+t)), with x_i=rho(rotation_i(w))/(DM).
  Here rho(w)=sum_(j<2t)3^(2t-1-j)2^(sum_(k<j)w_k).
status: proved
tier: 0
depends_on: [L2001]
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T07:51:32Z
---

# theory/g0_cycles/L2002_height_31_walk_classification

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2002_height_31_walk_classification/_proof|_proof]]: The complete height-31 reversal graph, normal windings, and the parity obstruction to the sum-conductor gcd.

***

**Dependency role.**
[[theory/g0_cycles/L2001_constant_height_residual_census/_index|L2001's proof supplies the general bounded-arithmetic exploration method and its graph reduction]].
The [proof](_proof.md) consumes that method, adds the complete height-31
graph data, and proves the parity obstruction for every possible winding
count. It does not infer the height-31 graph from the other heights.

**Standing.** Author-recorded, tier 0. The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/evidence/_index|manual census entry point]]
checks the complete graph and modular arithmetic. Its arbitrary-precision
leg separately checks the full 23,091,222-step normal cycle and exponent
total. These are exact computations with a separately stated mathematical
consumer, not independent verification.

## Roadmap

The classification and coprimality conclusion are complete at author
standing. The known height-31 word is therefore a coprime control for the
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/_index|noncoprime sum-fold target]],
not a witness in that target's residual class.
