---
name: theory/g0_cycles/L7915_forcing_general_source_box_completeness
desc: "An ordinary changing-height forcing source with an inhabited half cell need not have any target below its source sum."
tags: []
sources: []
id: L7915
statement: |
  For every positive odd forcing d and every primitive positive ordinary
  3x+d cycle of odd-value period 2t, t odd, exponent total 2a, a<2t, and
  nonconstant absolute half-height, form its coupled alpha and S.
  If some positive t-word of total a gives an ordinary forcing-d target,
  then some such word, canonically lifted by min q=0 and
  v_i=alpha_i+q_(i+1)-q_i, has R_i=2^q_i*y_i<S_i at every phase.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T18:45:00Z
updated: 2026-10-27T18:54:03Z
---

# theory/g0_cycles/L7915_forcing_general_source_box_completeness

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7915_forcing_general_source_box_completeness/_proof|_proof]]: An ordinary changing-height forcing source with an inhabited half cell need not have any target below its source sum.

***

The counterexample has (t,a)=(9,17), d=4371895=29*150755.
All 12870 target words are checked, exactly nine are ordinary, and
min_target max_i R_i/S_i=122/105>1. This refutes the forcing-general
statement only. The literal-unit source specialization and L7902 remain open.

[[theory/g0_cycles/L7914_complete_canonical_target_envelope/_index|L7914 supplies a complete larger search range]] without requiring this statement.

**Standing.** Author-recorded refutation, tier 0;
no independent verification is claimed. See the [argument](_proof.md).

**How to verify.** Read the argument and run the [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence/_index|exact executable evidence]].

## Roadmap

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/complete_bounds|complete-bound formulation]] explains the
remaining ordinary unit target-existence obligation. This result does not
discharge it.
