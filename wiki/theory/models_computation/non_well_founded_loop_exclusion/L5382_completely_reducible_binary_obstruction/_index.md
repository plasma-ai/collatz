---
name: theory/models_computation/non_well_founded_loop_exclusion/L5382_completely_reducible_binary_obstruction
desc: "Completely reducible binary aggregates cannot support strictness, even with arbitrary weak ternary coupling between their components."
tags: []
sources: []
id: L5382
statement: |
  Under the nonnegative carry, positive-state boundary, and weak
  dynamic assumptions of L5381, suppose F+T is permutation similar
  to a block diagonal matrix of irreducible blocks. Then rF-r=0
  and rT-rC=0. Ternary letters may couple distinct binary blocks,
  and weak carry slack between unequal binary rates is allowed.
status: proved
tier: 0
depends_on:
  - L5379
  - L5380
  - L5381
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T10:50:33Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5382_completely_reducible_binary_obstruction

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5382_completely_reducible_binary_obstruction/_proof|_proof]]: Rate ordering, finite ergodic mixtures, and induction on ternary components eliminate every observable strict row.

***

The [proof](_proof.md) orders equal-rate ternary components and
eliminates observable incoming terms one component at a time.

**Dependency roles.**
[[theory/models_computation/non_well_founded_loop_exclusion/L5379_exact_carry_measure_rigidity/_index|L5379 supplies the commuting subdivision construction]],
extended in the proof to a finite mixture of binary ergodic components.
[[theory/models_computation/non_well_founded_loop_exclusion/L5380_bounded_martingale_reset/_index|L5380 supplies a uniform finite reset for each processed group]].
[[theory/models_computation/non_well_founded_loop_exclusion/L5381_irreducible_binary_union_obstruction/_index|L5381 supplies the integer growth and repeated-parity contradiction once those bounds hold]].

## Standing and scope

Author-recorded, tier 0. The measure and reset inputs retain their
focused-review requirements; the finite ergodic-decomposition and
component-induction steps also need scrutiny before substantial
reliance. There is no independent verdict, computational premise,
or Lean proof. The published Rudolph theorem is consumed through
the measure construction, with the fixed pair of multipliers 2,3.

## Roadmap

The author argument closes this class. Genuine binary coupling
between components is outside the statement and remains part of
the [[research/models_computation/non_well_founded_loop_exclusion/reducible_couplings|open strict-certificate construction]].
