---
name: theory/g0_cycles/L2178_full_collision_recurrence_control
desc: >-
  L2178: Maximal balanced collision rank coexists with only source recurrence even on the whole integer interval.
tags: []
sources: []
id: L2178
statement: >-
  The positive integer 3x+5 cycle Y=(187,283,427,643,967,1453, 1091,1639,2461,1847,2773,2081,781,587,883,1327,1993), with word (1,1,1,1,1,2,1,1,2,1,2,3,2,1,1,1,5), has balanced equal-eight-subset difference span of rational dimension 15, the largest possible. Its source cycle is the only odd-integer cycle contained in [187,2773]. Consequently no periodic corrected population of any fixed mass 3^h, even with signed counts and arbitrary coefficient magnitudes, has a different recurrent mean cycle in that interval.
status: proved
tier: 0
depends_on: [L2175]
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T22:12:40Z
---

# theory/g0_cycles/L2178_full_collision_recurrence_control

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2178_full_collision_recurrence_control/_proof|_proof]]: Complete author-recorded proof, with exact hypotheses, controls and limitations.

[[theory/g0_cycles/L2178_full_collision_recurrence_control/evidence/_index|evidence/]]: Literal maximal collision bases and complete bounded integer recurrence graphs for L2178.

***

The [proof](_proof.md) gives the exact argument and its scope. This is an
author-recorded result, tier 0; it has no independent review or Lean warrant.
It supplies no whole-target solution of L526.

The [[research/g0_cycles/shared_integer_values/moment_closure/_index|moment-closure sketch]] states how this result changes
the attempted integer cycle replacement and what remains unproved.

**Dependency roles.** [[theory/g0_cycles/L2175_population_integer_closure/_index|L2175 forces recurrent population means to be ordinary odd integers]].

**Evidence.** From the repository root, run
`uv run --no-sync python wiki/theory/g0_cycles/L2178_full_collision_recurrence_control/evidence/main.py`.
The entry point checks the literal certificate using exact arithmetic.
The proof explains the finite-to-all-period or finite-to-all-mass deduction.

## Roadmap

The stated result is complete at author standing. The linked research sketch
retains the separate unit-specific recurrence or closed-return obligation.
