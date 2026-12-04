---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/arithmetic_limits
title: "Arithmetic limits of averaging"
desc: "A complete midpoint factor failure, higher-mean tests, binary-gap rigidity and the discrete interval obstruction."
tags: []
sources: []
created: 2026-10-29T04:57:34Z
updated: 2026-10-29T04:57:34Z
---

# Arithmetic limits of averaging

***

The [[theory/models_computation/L9612_geometric_gap_contraction/_index|geometric height theorem]] gives strict rational
contraction whenever integer averaged gaps exist. It does not preserve
ordinary integrality, and its proof works for both signs of the offset and
multiplier5. The distinction required for the unit problem is arithmetic.

[[theory/models_computation/L9615_midpoint_paid_factor_selector/_index|L9615 refutes paid-factor midpoint selection]] using the
single native gap vector(1^11,3,3,1,3,1,5) at d71515. Its signature is
(27,17), paid factor71, normalized minimum2054309/71515>28 and normalized
maximum275746364/71515<2^27. Every nonzero shift contracts rationally, but
the modular autocorrelations are all nonzero. Source divisibility at shift0
does not force another zero correlation.

The exact fixed-signature test explains the trap in restricting shapes.
Among the364 necklaces with gaps in{1,3}, 49 pay a nontrivial factor and
all49 admit a successful shift. Allowing every odd gap shape at the SAME
(27,17) gives1197 necklaces, all with normalized minimum above3;59 pay a
nontrivial factor and ten admit no successful shift. This is a declared
finite domain, not a probabilistic or unit-source conclusion.

On the explicit failed source, three-way means over all969 multisets of
rotations yield only the original necklace. Four-way means over all4845
multisets yield nine necklaces, eight changed, none native at the same
conductor. This does not exclude all higher arities. A separate exact
obstruction covers every arity for binary gaps: the integer points of the
convex hull of source rotations are just the rotations themselves. The
example(1^7,2^10) has normalized minimum3496357/71515>48, so size bounds
alone do not eliminate that case.

## Rounding needs both arithmetic and heights

Rounding cumulative midpoint positions can violate the complete maximum.
From the offset233 source through1663, shift2 allows gaps
(1,1,3,1,2,2,1,2), with maximum59092/7>7228. A rational average bound
cannot be carried across rounding without checking the full phase rows.

At shift3, the binary numerator formula has base12613 and weights
1296,864,2304,1536,1024. All integer choices give5 modulo16. The two
source rotation numerators11641 and21581 have arithmetic mean16611, which
lies strictly inside the real numerator interval but gives3 modulo16.
Thus a real intermediate-value argument cannot force that integer value.
Another numerator can succeed, as the native witness does; this failure
does not exclude the entire rounding family.

## Controls

The terminal unit source has no changed gap rotation. For the rational unit
source19/5, all words of signature(5,3) are nonintegral. For5/7, the only
integral word of signature(4,2) has gaps(2,2) and is terminal.

The entire weighted parameter family has no accepted smaller output from
the native3x-1 cycles through5 and17. The native5x+1 source through13
can descend to the cycle through17, maxima208 to108; the latter has no
accepted smaller output. Its exact-mean integer hull has only necklaces
(1,3,3) and(2,2,3), the second with numerator61 over divisor3.

These tests preserve full divisors and native parities. The original all-r
single-seam exclusions remain at their separate scope. No inequality or
decoder shared with the controls is presented as the missing unit forcing
law.
