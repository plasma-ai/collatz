---
name: theory/models_computation/source_elimination/L10020_long_block_exclusion
desc: "The open positive aperiodic exclusion for the 2187/2048 native two-block recurrence."
tags: []
sources: []
id: "L10020"
statement: "No integer h>=139 divisible by 139 remains forever in the partial recurrence 2048h_next=2187h+139epsilon, where epsilon is 0 or 1 and h=-epsilon modulo 2048. Equivalently, no positive integer has native shortcut itinerary in {11110111000,11110110100}^omega."
status: "open"
depends_on: ["L10018"]
created: "2026-10-28T20:15:00Z"
updated: 2026-10-28T20:22:49Z
---

# theory/models_computation/source_elimination/L10020_long_block_exclusion

[[theory/models_computation/source_elimination/_index|..]]

***

No integer h>=139 divisible by 139 remains forever in the partial recurrence 2048h_next=2187h+139epsilon, where epsilon is 0 or 1 and h=-epsilon modulo 2048. Equivalently, no positive integer has native shortcut itinerary in {11110111000,11110110100}^omega.

This is an open positive-integer exclusion; no proof or counterexample is supplied.

[[theory/models_computation/source_elimination/L10018_additional_block_reductions/_index|L10018 proves the conjugacy and the least-lift criterion]]. This additional obligation of a full Collatz sketch is separate from payment on the L5511 progression.

**Research role.** [[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/_index|The fixed-original payment analysis]] states the remaining pointwise obligations and the controls. [[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/evidence/_index|The common evidence]] checks the finite clauses; it is not an independent examination of an infinite theorem.

## Roadmap

Prove or refute the exclusion for a single prescribed positive integer; finite lifts and exclusion of periodic words do not settle the aperiodic case.
