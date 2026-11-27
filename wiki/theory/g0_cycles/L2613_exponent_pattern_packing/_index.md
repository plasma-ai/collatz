---
name: theory/g0_cycles/L2613_exponent_pattern_packing
desc: Exact exponent words occupy one odd residue class and bound the size of a bounded invariant integer set.
tags: []
sources: []
id: L2613
statement: |
  For T(y)=(3y+1)/2^v2(3y+1) on positive odd integers, every positive
  n-letter exponent word p is one odd residue class modulo 2^(sum(p)+1).
  If a finite T-invariant set has K distinct integers in an interval of width W,
  and every exponent is at most r, then for every n>=1,
  K <= (W/2)*(1-2^(-r))^n + r^n.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:23:43Z
updated: 2026-10-28T02:23:43Z
---

# theory/g0_cycles/L2613_exponent_pattern_packing

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2613_exponent_pattern_packing/_proof|_proof]]: Exact exponent words occupy one odd residue class and bound the size of a bounded invariant integer set.

***

**Standing.** Author-recorded proof, tier 0. No independent review or formal verification is claimed.

The [argument](_proof.md) gives the exact statement, evidence and limitations.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/unit_cuts/evidence/_index|Executable evidence]] reconstructs the relevant witnesses using exact arithmetic. It awards no independent tier.

## Roadmap

No mathematical obligation remains for the stated packing inequality. Its use in a cycle exclusion needs additional width and density bounds; it is not itself such an exclusion.
