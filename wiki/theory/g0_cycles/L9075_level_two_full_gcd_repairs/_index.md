---
name: theory/g0_cycles/L9075_level_two_full_gcd_repairs
desc: "Level-two carries repair the fixed level-one rational failure and all eight additional retained calibration words."
tags: []
sources: []
id: L9075
statement: |
  For the primitive source w=112111121212222222222, with
  (K,A,D,G,delta,X_min)=(21,34,6719515981,200063,33587,151685),
  the complete level-two carry test with h_0=2 and a smaller positive odd
  initial target has exactly two targets:111111112221132141232 and
  111111212111314113322. Their initial carries are177888 and151776,
  their minima107213 and113741, and their block counts9 and8.
  Both have full gcd200063, strictly lowering original b=13.
  Each of the eight other explicitly retained calibration sources in
  variable_height_carries/evidence/assets/carry_inputs.json also has a
  level-two exact-G target lowering original blocks; all legal h_0=2
  height patterns are checked. One exact-G target for each of the nine
  sources preserves the entire enlarged gcd in its2,3,5-fold presentations,
  with rank charged after primitive reduction. These are rational finite
  constructions; no ordinary-source or uniform rational supplier is asserted.
status: proved
tier: 0
depends_on: [L9073, L9074]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T05:57:06Z
---

# theory/g0_cycles/L9075_level_two_full_gcd_repairs

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9075_level_two_full_gcd_repairs/_proof|_proof]]: Level-two carries repair the fixed level-one rational failure and all eight additional retained calibration words.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
gives the argument. No independent review or ordinary-source existence theorem
is asserted.

**Role.** [[research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/_index|The complete-source carry sketch]]
places this result against the binary and nonbinary ordinary selection gaps.

**Verification.** [[research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/evidence/_index|The exact evidence account]]
states the input domains, arithmetic, full command, and finite limitations.
The uniform conclusions depend on the displayed mathematical arguments.

**Dependency roles.** [[theory/g0_cycles/L9073_variable_height_divisor_transport/_index|L9073 supplies full-divisor transport and the closed-carry converse]]; [[theory/g0_cycles/L9074_complete_height_target_language/_index|L9074 identifies the complete target language and its rank obligations]].

## Roadmap

The stated result is complete at author standing.
Ordinary binary and nonbinary selection remain open in the linked sketch.
