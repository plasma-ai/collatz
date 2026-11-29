---
name: theory/g0_cycles/L2602_initial_mixed_residual_area
desc: The literal positive unit and actual shared ranks force strict mixed binary/ternary residual area at the initial modulus-12 scale.
tags: []
sources: []
id: L2602
statement: |
  Let K>=2 distinct positive rational values y_i>1 form one connected cycle
  2^e_i*y_(i+1)=3*y_i+1, with e_i>=1 and cyclic indices. Each value has
  odd reduced numerator and denominator, and their common reduced denominator
  q is prime to six. Let sigma give their increasing order, put
  h0_sigma(j)=3+2j, a0=(y_sigma(0)-3)/2 and
  aj=(y_sigma(j)-y_sigma(j-1))/2-1 for j>=1, and define
  (Pv)_sigma(j)=sum_(k<=j)v_k, (Av)_i=2^e_i*v_(i+1)-3*v_i and B=AP.
  For d prime to q let rho_d be the least nonnegative integer residue of a
  rational modulo d, applied coordinatewise. If a>=rho_6(a)
  coordinatewise, then F2=B*(a-rho_2(a))/2 and
  F3=B*(a-rho_3(a))/3 are linearly independent over the reals.
  Consequently their Gram determinant
  J=||F2||^2*||F3||^2-<F2,F3>^2 is a strictly positive integer.
status: proved
tier: 0
lean: Collatz.L2602.claim
depends_on: []
created: 2026-10-27T20:20:00Z
updated: 2026-11-24T18:27:42Z
---

# theory/g0_cycles/L2602_initial_mixed_residual_area

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2602_initial_mixed_residual_area/_proof|_proof]]: Dependence forces a six-residue gap alphabet; the actual minimum and its neighboring ranks contradict every positive-unit case.

***

The [proof](_proof.md) is an initial-scale statement. It includes a
hypothetical ordinary integer source; no hypothesis q>1 is imposed. Rational
congruences use denominators coprime to the modulus. Oddness of every source
value makes each indicated exponent the exact outgoing 2-adic valuation.

The inequality a>=rho_6(a) is precisely survival of all modulus-12 rank
floors, by the coordinate description in
[[theory/g0_cycles/L2601_rank_gap_radix_terminal/_index|L2601]]. That
description explains the application; the present proof uses the displayed
coordinate inequality directly and is self-contained.

**Standing.** Complete author-recorded proof, tier 0. The declaration named
in the `lean:` field, `Collatz.L2602.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, and no independent review is
recorded, so the tier stays at 0. No external theorem is consumed.
The actual minimum, its outgoing unit row, the incoming unit row at every
intermediate rank, and the physical gaps are essential. The offset-five
cycle (19,31,49) has initial area zero and shows why positive forcing alone
cannot replace the literal unit.

The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/_index|mixed-residual construction]]
uses this result as its initial strict value. Its evidence reconstructs the
controls and exact counterexamples to proposed propagation estimates; finite
tests do not prove this universal initial lemma or the later propagation.

## Roadmap

The stated initial-scale conclusion is proved at author standing. To exclude
an ordinary nontrivial cycle, the construction still needs to prevent its
first loss of strict area under refinement. Applying this proof directly to a
refined gap vector would replace the literal unit by nonconstant forcing;
that induction is not justified.
