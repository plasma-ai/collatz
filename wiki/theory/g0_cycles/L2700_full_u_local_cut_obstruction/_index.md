---
name: theory/g0_cycles/L2700_full_u_local_cut_obstruction
desc: "A positive full-U source of minimum above one has no unit-sized U phase and no strict antipodal smooth-core cut, while an unrelated cut succeeds."
tags: []
sources: []
id: L2700
statement: |
  The primitive positive rational unit source with exponent word
  (1,1,1,1,1,2,1,1,1,3,2,1,2,4,1,3) has half totals (8,13),
  changing absolute half-height, reduced denominator 233, minimum
  physical phase 727/233, and entire integer unoriented U with
  minimum absolute value three. For every antipodal pair i,i+8,
  neither division of its absolute unit phase difference by its exact
  power of two nor further division by its exact power of three gives
  a number below one. The unrelated pair 0,1 has dyadic quotient
  15/233<1. At forcing 233 a legal periodic half-height word is
  (0,0,1,0,0,0,0,0), giving a shorter nonfixed ordinary cycle.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T21:55:03Z
updated: 2026-10-27T21:55:03Z
---

# theory/g0_cycles/L2700_full_u_local_cut_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2700_full_u_local_cut_obstruction/_proof|_proof]]: All physical phases, signed coordinates, antipodal cores and a shorter changed-forcing target for the denominator-233 witness.

***

The [explicit witness](_proof.md) refutes two relaxed suppliers: forcing a
phase with |U|=1, and forcing a useful cut among the antipodal pairs.
**Standing:** author-recorded, tier 0. It lacks ordinary unit S and is not
globally least at its own forcing, so it does not refute the
ordinary-source implication.

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/_index|shared evidence]]
replays every source and target phase and all eight antipodal quotients.

## Roadmap

The finite assertion is closed. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/ordered_cuts|arbitrary-cut repair]]
retains the same source while removing the refuted pairing restriction;
its universal source-conditioned supplier remains open.
