---
name: research/g0_cycles/cyclic_lag_minors/finite_tests
desc: >-
  Declared finite row windows, exact census counts and coverage boundaries.
tags: []
sources: []
created: 2026-10-27T13:24:38Z
updated: 2026-10-27T13:24:38Z
---

# research/g0_cycles/cyclic_lag_minors/finite_tests

***


The common input is the literal 306-state rational cycle specified in
[[theory/g0_cycles/L2952_two_sided_context_certificates/_proof|the finite
certificate proof]]. Every numerical verdict below uses exact integer or
fraction arithmetic. Decimal values are only displays. These are finite
author computations, not uniform selection laws. The shared
[[research/g0_cycles/cyclic_lag_minors/evidence/_index|entry point]] recomputes
the enumerations and compares their stated counts.

## Initial monomial families and windows

A column is a tuple of lags; its entry is the product of the corresponding
shifted labels, with the empty tuple giving one. The families are:

| Family | Columns | Total homogeneous degree |
| --- | --- | --- |
| T1, T2, T3 | 1, x_0, x_l for l=1,2,3 | 2 |
| Q12, Q13, Q23 | 1, x_0, x_l, x_k | 3 |
| P123 | 1, x_0, x_1, x_2, x_3 | 4 |
| B1, B2, B3 | 1, x_0, x_l, x_0 x_l | 4 |
| V1 | 1, x_0, x_1, x_0^2 | 4 |
| C1, C2, C3 | 1, x_0, x_l, x_0^2, x_0 x_l, x_l^2 | 8 |

For a family with n columns, `cyc` takes n consecutive phase positions;
`val` takes n consecutive positions in increasing label order, wrapping
that order; `ctx` takes a phase and its n-1 partners with the largest
\(3^L2^B\) common-context divisor, breaking ties by decreasing phase number.
Repeated row sets within a family/window are removed. No raw family in
these windows has a nonzero norm below one.

For T, B, V and C, the same windows with open-cut and canonical all-cut
fixed-divisor normalizations also have no strict certificate. The canonical
version makes 8,951 tests, of which 5,896 are nonzero and 1,574 improve on the
open-cut divisor. All cuts after used phases are included by L2951; this is
complete cut coverage for these declared row windows only.

## Exhaustive short-lag triangles

Every row triple is tested at each of lags one, two and three. There are
\(\binom{306}{3}=4,728,720\) triples at each lag.

| Lag | Nonzero raw triangles | Minimum raw norm | One-cut divisors exceeding one | Maximum one-cut divisor |
| --- | --- | --- | --- | --- |
| 1 | 3,464,669 | 2126.528813470... | 583,116 | 49,170,061 |
| 2 | 4,413,354 | 1.4781863119... | 457,670 | 16,347,695 |
| 3 | 4,646,623 | 1.4781863119... | 356,360 | 5,428,069 |

The one-cut construction starts at the least numbered selected row and
unfolds every lag forward, including repetitions beyond one period. Its
normalized minima equal the raw minima above; none is below one. The
minimizing raw row sets are (251,258,266), (5,262,270) and (4,261,269).
This exhaustive verdict does not cover all canonical cuts at every triple.

The broader canonical-cut test uses every triple among the sixty smallest
labels, together with those three minimizing sets and (256,262,266), giving
34,222 row sets at each lag:

| Lag | Nonzero | All-cut divisor exceeding one | Norm below one | Minimum normalized norm |
| --- | --- | --- | --- | --- |
| 1 | 24,111 | 9,149 | 0 | 136.758216091... |
| 2 | 30,084 | 8,192 | 0 | 1.4781863119... |
| 3 | 32,150 | 8,207 | 0 | 1.4781863119... |
| 5 | 33,784 | 8,738 | 1 | 0.7820550003... |

The lag-one minimum has rows (253,262,270) and divisor 35. The lag-five
witness has rows (256,262,266) and divisor one.

## Context cofactors and repairs

For equal weights, past and future lengths range independently from one to
twelve. Rows are grouped by their two total weights. A group of at most
twelve rows contributes every quadruple. Larger groups contribute consecutive
cyclic quadruples in phase order, value order, (B,C) order and (C,B) order,
plus 128 pseudorandom quadruples using seed 1000h+l; duplicates are removed.
The checker fixes this deterministic rule.

There are 300,108 tests: 124,956 deficient context ranks, 15,138 zero values
at full context rank, and 160,014 nonzero values. Sixteen have norm below one.
None passes the row-span estimate with structural digits alone; eleven pass
when the actually observed valuations are substituted. The best structural
bound is 1.4781863119..., and the best norm is 0.3768365086.... The latter's
extra valuations are proved from finite prefixes in L2952, rather than left
as observed numerator factors.

The unequal-weight search uses all quadruples of the twenty smallest labels,
plus (25,259,265,271) and (26,260,266,272), with past lengths
3,6,9,12,15,17,20,24 and future lengths 3,6,9,12,16,20. Among 232,656 tests
there are 2,821 deficient ranks, 3,593 zeros and 226,242 nonzero values.
There are 166 subunit norms, no structural row-span success, and six strict
bounds after retaining exact affine real cancellation. The best row-span
bound is 1.6165137572.... The minimum affine-height certificate is the
specified L2952 example with cap 5000. Repeated shifted descriptions are
counted as tests, not as independent mathematical instances.

For the complete seed-cancellation repair, every five-set among the twelve
smallest labels is tested at (h,l)=(3,8),(9,9),(17,9),(3,16). Of 3,168 tests,
two have deficient rank, 378 give zero, and 2,788 give nonzero constants.
Every nonzero norm is at least one, with minimum one. L2953 proves why.

## Additional first tests and controls

All equal-weight, distinct-block triples at lags 3 through 8 give respectively
51,678; 76,562; 83,857; 85,739; 67,927; 60,781 tests. Their zero counts are
20,54,81,107,126,150, and raw subunit counts are 0,0,1,2,2,2. Primitive
coefficient normalization adds no successful triangle in this census.
All repeated-block triangle selections at lags 1 through 32 have no residual
norm below one on this particular control. For each repeated block the
smallest pair norm is selected, then every third row is tested; multiplicativity
makes this sufficient for minimizing that block's triangle norm. This finite
failure does not contradict the different 21-state multiple-switch witness.

Every prescribed small native cycle retains its multiplier and sign, including
positive 3x-1, negative 3x+1, 5x+1, and offset clearings. All distinct phase
pairs are tested, and both directional affine identities are checked through
length 24. The ten longer controls (forcing, minimum, period) are
(61,235,41), (29,7055,41), (29,3811,41), (23,41,26), (49,25,22),
(17,23,18), (53,103,17), (5,347,17), (5,187,17), (55,41,16).
Reconstructing these cycles and testing equal-weight cofactor lengths one
through eight gives 5,618 tests and 151 nonzero values, all with norm at
least one. The smaller native equal-weight windows have no nonzero cofactor;
they are not counted as substantive nonzero-floor examples.

The finite-difference divisor algorithm is cross-checked with quadratic
coefficient content on 840 open-path and 240 canonical-cut cases. A further
72 row instances compare the reduced cut set with every cut and evaluate
each sampled cut polynomial at its cyclic seed. These comparisons test the
implementation, not an independent review of the general proof.
