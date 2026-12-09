---
name: theory/g0_cycles/L2912_fixed_division_path_bound
desc: "Uniform dwell of ordinary constant-division return paths and the physical cost of changing the division exponent."
tags: []
sources: []
id: L2912
statement: |
  Put b=2^H, H>=1, and J_H={h in Z:b<=h<2b, h=3 mod4,
  3h+1>=4b}. A literal return under S(x)=oddpart(3x+1) goes
  from one hole to its first subsequent hole, with all intermediate
  states below 4b. Conditional on the qualified inequality L328,
  an ordinary path of N such returns, all having words (1,k,1^r)
  for one fixed k>=2 and varying r>=0, satisfies
  N<=2 ceil(2H/(3(k-1))) and has at most 5H physical odd steps.
  Consequently an ordinary cycle entirely of these word forms,
  with possibly varying k, physical period K and d cyclic changes
  in k, has d>=3 and K<=5Hd<d(70+115 log_2 K).
  In particular K<512d log_2(4d). There is no such cycle with
  only two cyclic changes in k, at any height or period.
status: proved
tier: 0
depends_on: [L328, L2911]
created: 2026-10-26T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2912_fixed_division_path_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2912_fixed_division_path_bound/_proof|_proof]]: A separated rotation bounds complete fixed-division contexts, and integer endpoint spacing bounds their dwell.

[[theory/g0_cycles/L2912_fixed_division_path_bound/evidence/_index|evidence/]]: Exact separation comparisons, complete small-height paths, infinite-tail inputs and cycle controls for the dwell bound.

***

**Standing.** Author-recorded, tier 0. The argument consumes
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's
published-source, proof-unverified inequality]] and
[[theory/g0_cycles/L2911_fixed_division_return_exclusion/_index|L2911]]
with that same qualification. No independent tier is claimed.

The [proof](_proof.md) bounds complete physical contexts of a path,
not just a short-return alphabet. Its [exact evidence](evidence/_index.md)
checks the finite logarithmic comparisons, the complete small-height
graphs and the infinite-tail constants.

The d=2 exclusion uses a complete finite period and minimum remainder.
The number d remains unrestricted above that range. Old suffixes
containing additional divisions above one are outside the hypothesis.
Neither this result nor its fixed-division premise proves L526 or
has a claimed strictly weaker keystone classification.

## Roadmap

The stated constant-division path dwell bound and exponent-change cost are closed at author standing (tier 0, inheriting L328's published-source qualification; no independent review or Lean formalization). Covering arbitrary $d > 2$ and general old suffixes containing divisions above one remains open.
