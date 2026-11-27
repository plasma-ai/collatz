---
name: theory/g0_cycles/unit_support/L7851_adjacent_completion_classification
desc: |
  Integral completion of adjacent ordinary states occurs only on three edges that already reach one.
tags: []
sources: []
id: L7851
statement: |
  Let n,y be distinct positive odd integers, neither divisible by 3, and let e>=1
  satisfy 3n+1=2^e y. Integral completion of the two parameters 3n and 3y occurs
  if and only if (n,e,y) is (17,2,13), (13,3,5), or (5,4,1).
  Consequently no nontrivial positive ordinary odd cycle has an integral completion
  formed from two adjacent source states. Moreover, any integral completion of
  3x,3y with distinct positive x,y prime to 3 is congruent to 1 modulo 3.
status: proved
tier: 0
depends_on: [L7850]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T10:01:49Z
---

# theory/g0_cycles/unit_support/L7851_adjacent_completion_classification

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7851_adjacent_completion_classification/_proof|_proof]]: Self-contained author proof with its exact scope and limitations.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is not independently reviewed.

Here completion is the operation in
[[theory/g0_cycles/unit_support/L7850_integral_completion/_index|L7850, which supplies the integral output and its support]].
The classification concerns adjacent states. It does not prohibit nonadjacent
inputs or intermediate completed pairs: iteration on the orbit of $7$ gives
new literal ordinary equations.

## Roadmap

The stated result is proved at author standing. [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/_index|The support-generation sketch]] retains the separate ordered-source growth gap; this result does not settle the positive periodic-point target.
