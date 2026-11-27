---
name: theory/g0_cycles/L2539_four_phase_cyclotomic_return
desc: "Four actual source phases with integer coefficients cancel 186793 and produce a literal period-five return below the original period-fifteen source."
tags: []
sources: []
id: L2539
statement: |
  For the positive rational 3x+1 cycle x_0,...,x_14 of the primitive
  word a=(1^12,2,3,7), the four-phase integer relation
  y_0=3466x_0-2268x_1+8x_5+x_10 equals 797/13. Its primitive literal
  target has phases (797,601,227,347,527)/13 and exponent word
  (2,3,1,1,1). The reduced conductor decreases from 13*186793 to 13
  and the original rank (primitive odd period, maximum) strictly
  decreases. This target is the first accepted return in the finite
  search y=(64x_0+8x_5+x_10-c)/2^t, with t=0,...,4 in that order,
  integral c increasing through the strict interval 0<y<max x_i,
  odd numerator and denominator, and all fifteen literal odd steps
  of total exponent 24 required to close below the source maximum.
  It occurs at t=0,c=1134, after 420 eligible candidates. The same
  source also gives the primitive period-fifteen literal target
  (1,1,1,3,1,1,1,1,1,2,1,2,1,2,5), root 131/13 and maximum 1853/13,
  via (3529x_0-2310x_1+8x_5+x_10)/4. Both operations use only dyadic
  source coefficients, so an ordinary source together with literal
  closure would give ordinary target values. No uniform return
  supplier on ordinary source words is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:52:42Z
---

# theory/g0_cycles/L2539_four_phase_cyclotomic_return

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2539_four_phase_cyclotomic_return/_proof|_proof]]: An actual run identity cancels the named prime; a unit source row supplies four-phase corrections whose full literal returns are checked exactly.

***

**Standing.** Author-recorded exact construction, tier 0. The
[_proof.md](_proof.md) proves the source cancellation and both
literal closed targets. The first-candidate search count is a finite
calculation with retained exact code.

The three-phase cyclotomic seed alone is too large and is not the
desired return. An actual source row supplies the integer correction;
decoding then selects a closed target without consulting a target
list. This addresses cancellation and closure together on the named
first-test source. The source itself remains rational.

**Verification.** From the repository root run
`uv run --no-sync python wiki/research/g0_cycles/higher_support_literal_descent/source_filters/evidence/main.py --only cyclotomic`.
The [[research/g0_cycles/higher_support_literal_descent/source_filters/evidence/_index|exact evidence]]
checks all source and target valuations, full closure, primitive
periods, maxima, both coefficient relations, the first accepted
search return and native signed, multiplier-five and offset controls.

## Roadmap

The finite construction is complete at author standing. The
[[research/g0_cycles/higher_support_literal_descent/source_filters/_index|source-filter selector]]
still needs a source-conditioned filter and return theorem covering
arbitrary least ordinary sources, including coprime totals. The
cyclotomic cancellation identity is not such a coverage theorem.
