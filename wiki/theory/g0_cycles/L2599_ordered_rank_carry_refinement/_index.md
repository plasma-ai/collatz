---
name: theory/g0_cycles/L2599_ordered_rank_carry_refinement
desc: 'L2599: minimal integer lifts in the actual value order admit commuting binary and multiplier refinements with bounded nonnegative threshold increments.'
tags: []
sources: []
id: L2599
statement: >-
  Let m>=3 be odd, c and L integers, e_i positive integers, and
  (A v)_i=2^e_i*v_(i+1)-m*v_i on K cyclic indices. Let y be the
  rational solution of A y=c*1, with distinct coordinates, common
  reduced denominator q, and increasing order sigma. For M>=2
  coprime to q, let h be the coordinatewise least integer vector
  in that strict order, with h_sigma(0)>=L and h_i congruent to
  y_i modulo M. Put k=(A h-c*1)/M. It is integral. For p=2 or p=m,
  solve A b=-k modulo p using digits 0<=b_i<p, and define
  t_sigma(0)=b_sigma(0) and adjacent differences of t to be the
  least nonnegative residues of the corresponding differences of b.
  Then h'=h+M*t is the minimal lift at pM and k'=(k+A*t)/p is its
  integral row residual. The two refinements commute, including
  their selected lifts. All single and ordered-pair residue lower
  bounds at M hold exactly when y-h is nonnegative at its least
  rank and nondecreasing in rank. For an integer y with minimum
  at least L these bounds always hold, and h=y, k=0 once M exceeds
  every adjacent gap and y_sigma(0)-L. Conversely k=0 implies h=y
  and integrality. No exclusion of the zero state is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T18:40:00Z
updated: 2026-10-27T18:45:46Z
---

# theory/g0_cycles/L2599_ordered_rank_carry_refinement

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2599_ordered_rank_carry_refinement/_proof|_proof]]: Actual rank order determines a minimal residue lift, bounded threshold increments and commuting exact row updates, with integrality as the zero boundary.

***

The [proof](_proof.md) gives an explicit nonlinear threshold selection
using the actual rank order and both incident rows of each vertex.
It works for every positive exponent word; it does not require an
exponent-two row or preserve a previously selected cut value.

**Verification record.** Complete author-recorded proof, tier 0.
The [[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/evidence/_index|exact
evidence]] checks direct reconstruction, every row, rank-floor
equivalence and both orders of refinement on eight nonintegral
sources and eight integer controls. No independent review is claimed.

## Roadmap

For ordinary unit rows, the initial lift at M=2 and L=3 is
h_sigma(j)=3+2*j. Excluding zero absorption for the actual order of
every nontrivial positive source would exclude a nontrivial integer
cycle. This remains the target-level open link in the
[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/_index|rank-lift
construction]]. Integer multiplier-five, negative-unit and positive-offset
controls do reach zero, so the identities alone cannot supply exclusion.
