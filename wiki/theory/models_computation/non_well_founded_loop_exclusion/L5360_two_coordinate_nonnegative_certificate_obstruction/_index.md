---
name: theory/models_computation/non_well_founded_loop_exclusion/L5360_two_coordinate_nonnegative_certificate_obstruction
desc: "Nonnegative real matrix loop certificates with a positive initial vector and either dynamic output row strict require at least three coordinates."
tags: []
sources: []
id: L5360
statement: |
  For d in {1,2}, there are no five nonnegative real d by d matrices
  F,T,A,B,C, positive column a, and nonnegative nonzero row r satisfying
  AF>=FA, BF>=TA, CF>=FB, AT>=TB, BT>=FC, CT>=TC,
  Aa>=Ta, Ba>=F^2a, Ca>=TFa, e=rF-r>=0, o=rT-rC>=0, and e+o nonzero,
  where all comparisons are entrywise and every row of F,T has positive sum.
  No coefficient bound, invertibility assumption, uniform strict margin,
  or common triangular form is imposed.
status: proved
tier: 0
lean: Collatz.L5360.claim
depends_on: [L5358]
created: 2026-10-26T00:00:00Z
updated: 2026-11-06T20:43:05Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5360_two_coordinate_nonnegative_certificate_obstruction

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5360_two_coordinate_nonnegative_certificate_obstruction/_proof|_proof]]: Support reduction, rank-one classification, and the triangular mantissa argument for the two-coordinate certificate obstruction.

[[theory/models_computation/non_well_founded_loop_exclusion/L5360_two_coordinate_nonnegative_certificate_obstruction/evidence/_index|evidence/]]: Exact bounded singular-carry classification and rational boundary examples.

***

The [proof](_proof.md) closes the two-coordinate general-output
coefficient class in the
[[research/models_computation/non_well_founded_loop_exclusion/_index|rewrite-loop construction]].
Its support reduction separates simultaneous triangularity from exact
carries. Rank-one arguments settle the singular exact-carry cases; a
short two-dimensional algebra argument settles the invertible case.
No general invertible-representation asymptotic theorem is needed.

The initial-state positivity and entrywise dynamic-output conditions are
substantive hypotheses. Sparse initial states, strictness established
only on a smaller invariant domain, nonlinear interpretations, and
higher dimensions remain outside this result. It proves no exclusion
of nonterminal integer Collatz cycles.

## Evidence and standing

Author-recorded, tier 0. The proof uses the finite prefix obstruction
[[theory/models_computation/non_well_founded_loop_exclusion/L5358_prefix_monotone_potential_obstruction/_index|L5358]]
in one triangular subcase. Its other reductions are included in full.
The local evidence exhausts exact singular carry systems with entries
in {0,1,2} and positive row sums, and checks explicit rational and
invertible examples. It tests the classification, not the infinite
coefficient obstruction. No independent review is claimed. The
declaration named in the `lean:` field, `Collatz.L5360.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). It follows the support
reduction and the exact-carry classification, proves the L5358 segment
inside its own module, and replaces the mantissa limit and its Fourier
step in the triangular case with finite chains of odd steps. No
`Fidelity.lean` pins and no independent whole-statement fidelity audit
of that declaration are retained, so the tier stays as recorded.

Run `uv run --no-sync python wiki/theory/models_computation/non_well_founded_loop_exclusion/L5360_two_coordinate_nonnegative_certificate_obstruction/evidence/main.py`
from the repository root.

## Roadmap

This sufficient class has no remaining gap in dimensions one and two.
A construction in it must have at least three coordinates; feasibility
in higher dimension remains open.
