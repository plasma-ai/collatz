---
name: theory/models_computation/non_well_founded_loop_exclusion/L5378_bounded_remainder_zero_phase_obstruction
desc: "A bounded remainder cannot fund a vanishing observed ternary phase row: long odd segments start in the bounded residue class."
tags: []
sources: []
id: L5378
statement: |
  In the nonnegative comparison system of L5368, suppose
  F=((P,p0),(0,U0)), T=((Q,p1),(0,U1)), where P,Q are
  row-stochastic. Suppose the canonical remainder states Z(n)
  are bounded above. Write r=(s,t) with s nonzero. There is no
  weak certificate for which C_OI=0 and s C_II=0. Neither phase
  irreducibility nor a spectral assumption on the remainder is needed.
status: proved
tier: 0
depends_on:
  - L5368
created: 2026-10-27T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5378_bounded_remainder_zero_phase_obstruction

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5378_bounded_remainder_zero_phase_obstruction/_proof|_proof]]: Normalization bounds the output on integers congruent to two modulo three, which contain arbitrarily long all-odd segments.

***

The [proof](_proof.md) uses only the weak coefficient system, bounded
remainder states, and explicit integer segments. It excludes using a
bounded critical clock to fund the zero observed C row that defeats
an unqualified ternary-rate bound.

## Standing and scope

Author-recorded, tier 0. There is no computational premise, independent
review, or Lean proof. No simultaneous-base or arctic theorem is used.
An unbounded remainder or a nonzero observed C phase row is outside
the statement; this obstruction is not a Collatz cycle theorem.

## Roadmap

The stated bounded-remainder zero-phase-row obstruction is closed at author standing (tier 0; no independent review or Lean formalization). Resolving unbounded remainders and nonzero observed $C$ phase rows remains open.
