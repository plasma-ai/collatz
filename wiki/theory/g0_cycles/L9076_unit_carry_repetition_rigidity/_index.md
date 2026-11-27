---
name: theory/g0_cycles/L9076_unit_carry_repetition_rigidity
desc: "At unit forcing, level-one and level-two carries cannot first close only after several repetitions of a source word."
tags: []
sources: []
id: L9076
statement: |
  For a fixed exponent word w and actual forcing delta=1, the deterministic
  closed-carry maps of L9073 at levels L=1 and L=2 have no periodic orbit
  of length greater than one on their legal integer domains. Consequently
  every carry accepted over w^s already closes over w, and its target word
  is the corresponding repetition. This includes free initial heights.
  The argument is an order obstruction for this repetition repair, not a
  nonexistence theorem for carries. Its local order estimate fails at L=3:
  on an exponent-two row the legal inputs15<16 map to13>12, with positive
  target exponents2 and1. No complete higher-period unit carry is asserted.
status: proved
tier: 0
depends_on: [L9073]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T05:57:06Z
---

# theory/g0_cycles/L9076_unit_carry_repetition_rigidity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9076_unit_carry_repetition_rigidity/_proof|_proof]]: At unit forcing, level-one and level-two carries cannot first close only after several repetitions of a source word.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
gives the argument. No independent review or ordinary-source existence theorem
is asserted.

**Role.** [[research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/_index|The complete-source carry sketch]]
places this result against the binary and nonbinary ordinary selection gaps.

**Verification.** [[research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/evidence/_index|The exact evidence account]]
states the input domains, arithmetic, full command, and finite limitations.
The uniform conclusions depend on the displayed mathematical arguments.

**Dependency roles.** [[theory/g0_cycles/L9073_variable_height_divisor_transport/_index|L9073 supplies full-divisor transport and the closed-carry converse]].

## Roadmap

The stated result is complete at author standing.
Ordinary binary and nonbinary selection remain open in the linked sketch.
