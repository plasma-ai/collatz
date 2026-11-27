---
name: theory/g0_cycles/L2959_context_quotient_target_bound
desc: "Bounded translations of moving-context quotient coordinates cannot produce a nontrivial ordinary unit target."
tags: []
sources: []
id: L2959
statement: >-
  Let x_i be a positive ordinary odd 3x+1 cycle with exact exponents e_i. Fix h>=0 and l>=1; let r_i be the least positive ordinary representative of its h-past, l-future context modulo Delta_i=3^h*2^(F_i+1), and t_i=(x_i-r_i)/Delta_i. For integers b_i with |b_i|<=L, L>=0 integral, set z_i=2*(t_i+b_i)+1. If all z_i are positive and cyclically satisfy 3*z_i+1=2^(a_i)*z_(i+1) for some integers a_i>=1, then their minimum is at most 7*L+2. Consequently no L<=4 construction produces a nontrivial positive unit cycle, even if its exponents differ from the shifted source word. No exclusion of the original source or of arbitrary unbounded translations is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T19:34:40Z
updated: 2026-10-27T19:45:02Z
---

# theory/g0_cycles/L2959_context_quotient_target_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2959_context_quotient_target_bound/_proof|_proof]]: Bounded translations of moving-context quotient coordinates cannot produce a nontrivial ordinary unit target.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and
the declared exact evidence support the stated scope. No independent
verification, formalization, or solution of L526 is claimed.

**Dependency scope.** The CRT, overlap recurrence, target-row comparison and finite small-minimum descents are proved or replayed here. The [[theory/g0_cycles/L2955_affine_context_lattice/_index|affine context lattice]] is contextual: its height ceiling motivates the construction but is not a premise of this proof.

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
