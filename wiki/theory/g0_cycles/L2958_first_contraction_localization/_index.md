---
name: theory/g0_cycles/L2958_first_contraction_localization
desc: "A cycle minimum is its least ordinary prefix lift by first contraction, with an explicitly qualified prefix height bound."
tags: []
sources: []
id: L2958
statement: >-
  Using the explicit logarithm lower bound in the first assertion of L2921, let m be the minimum of a positive ordinary cycle of 3x+1 on odd integers. At its first coefficient-contracting prefix of length j, weight B, translation S and D1=2^B-3^j>0, one has x_j-m=2*kappa, 0<=kappa<j/6, D1*m=S-2^(B+1)*kappa, 6*D1>j, and m<2^(B+1). Consequently m is the least positive ordinary starting lift of that prefix and all later prefix wraps vanish. If the cycle is nontrivial, every contracting prefix of length t gives m<(2^18433/3)*t^(17/3). No period bound or general cycle exclusion is asserted.
status: proved
tier: 0
depends_on: [L2921]
created: 2026-10-27T19:34:40Z
updated: 2026-10-27T19:45:02Z
---

# theory/g0_cycles/L2958_first_contraction_localization

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2958_first_contraction_localization/_proof|_proof]]: A cycle minimum is its least ordinary prefix lift by first contraction, with an explicitly qualified prefix height bound.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and
the declared exact evidence support the stated scope. No independent
verification, formalization, or solution of L526 is claimed.

**Dependency role.** [[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921]] supplies only its stated all-height logarithm lower bound. The prefix argument and the finite small-minimum descents are included here. The result inherits that premise's author standing.

## How to verify

Read the proof and run the [[research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/evidence/_index|shared exact evidence]]
from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/evidence/main.py
```

The evidence checks the declared finite domains and retained witnesses;
the general deductions use the written proof. Cached output is not a premise.

## Roadmap

The scoped proposition is complete at author standing. The
[[research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/_index|uniform closed-source context and nonvanishing supplier]]
remains open.
