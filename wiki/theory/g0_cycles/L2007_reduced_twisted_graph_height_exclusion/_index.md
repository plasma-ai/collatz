---
name: theory/g0_cycles/L2007_reduced_twisted_graph_height_exclusion
desc: "Difference-conductor order buckets and complete integer graph certificates exclude heights 35, 39, and 43 for every period."
tags: []
sources: []
id: L2007
statement: |
  Let w be a positive integer exponent word of length 2t and total 2a,
  let D=2^a-3^t>0 and M=2^a+3^t, and suppose the half-window heights
  h_i=sum_(j<t)w_(i+j)-a all have the same absolute value H.
  If H is 35, 39, or 43, then M does not divide rho(w), where
  rho(w)=sum_(j<2t)3^(2t-1-j)2^(sum_(k<j)w_k).
  In particular no ordinary positive integer forcing-one source exists
  at these heights, without any period bound or sum-conductor gcd guard.
status: proved
tier: 0
depends_on: [L1069]
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T07:35:09Z
---

# theory/g0_cycles/L2007_reduced_twisted_graph_height_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2007_reduced_twisted_graph_height_exclusion/_proof|_proof]]: M-divisibility reduces the forcing to one multiplicative-order bucket, whose reachable graph has no height reversal.

***

**Dependency role.**
[[theory/g0_cycles/L1069_half_arc_conductor_split/_index|L1069 identifies difference-coordinate integrality with M-divisibility]].
The [proof](_proof.md) adds the order-bucket reduction and a complete
seed-reachable graph certificate at each stated height.

**Standing.** Author-recorded, tier 0. The computational clauses use Python
arbitrary-precision integers. The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/evidence/_index|full evidence command]]
rebuilds every graph, checks closure and checks that it has no reversal
edge. No cached output or fixed-width exploratory program is a premise.

## Roadmap

The three stated heights are excluded at author standing. There is no
asserted extension to all heights. The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/_index|remaining full-source sketch]]
needs an argument at unbounded height and reversal count.
