---
name: research/models_computation/source_arithmetic_tools/mahler/even_blocks
title: "Uniform even-block lifting and useful tail acquisition"
desc: "The full source has a uniform conditional polynomial lift, while complete finite free modules and bivariate repairs isolate the remaining useful-height supplier."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T08:08:45Z
---

# Uniform even-block lifting and useful tail acquisition

[[research/models_computation/source_arithmetic_tools/mahler/_index|Quadratic source arithmetic]].

The target is a uniformly priced nonzero form at one unchanged positive
ordinary source. The
[[theory/models_computation/L13106_even_block_polynomial_lifting/_index|even-block lifting lemma]]
controls supplied polynomial lifts through the complete actual Thue
source. It is author-recorded and does not assert useful-tail existence.
The statement retains both exponential components, every free column and
the entire denominator and primitive pair content.

## The complete conditional argument

1. Use the exact source and original pair defined in the
   [[theory/models_computation/L13106_even_block_polynomial_lifting/_proof|lifting proof]].
   At n rows cancel sum_j Q^(tj)w_(J+t+j)P_j for 0<=t<n.
2. For cofinal even n, odd J=9n/4+O(1), d=3n/2+O(1) and
   D=21n^2/25+O(1), acquire integral free tails whose Cramer lifts
   are polynomials of whole degree at most D. **[GAP 1]** Supply
   these divisibility and degree conditions at coefficient exponent
   eta_tail<35129/16400, including a useful specialized class.
3. L13106 clears all heads with
   L=2^n*3^(3d+floor(d/2)+n), and bounds their rational norm by
   64(D+1)n!3^n*2^D times the free norm. Since log2 L=O(n),
   a strict tail exponent below35129/16400 gives a whole integer
   coefficient exponent below9781/3280, after O(n log n) terms.
4. A Newton minimum attained an odd number of times gives nonzero
   infinite source value by L11212. Alternatively, for exclusion only
   of positive ordinary xi, the full primitive pair may satisfy
   |a|>1 or ab>=0, with the zero pair explicitly excluded. The
   [[research/models_computation/source_arithmetic_tools/mahler/integer_fibers|positive-original consumer]]
   proves that alternative; no height-preserving implication between
   the two existential suppliers is claimed.
5. L11209 and L11213 pay both original coefficients, the full least
   denominator and the entire common content. The resulting conductor
   surplus tends to infinity. If xi=p/s, nonzero ap+bs would satisfy
   2^K<=|ap+bs|<=(|p|+|s|)max(|a|,|b|), a contradiction.
   The positive-original alternative uses s=1 and p>0.
6. **[GAP 2]** Encode the native interfaces without replacing the
   original or suppressing endpoints. All seven rows of the
   [[research/models_computation/source_arithmetic_tools/mahler/applications|application table]]
   remain separate open consumers. This restricted source supplier is
   not a proved keystone of the full arithmetic target.

## What the uniform lift removes

An even-block normalized determinant has integer content dividing
2^n3^n. Its reversing coefficient is a power of one actual numerator;
an adjacent perfect matching supplies a coefficient prime to every
prime at least five dividing that numerator. Cramer numerators therefore
have a uniform denominator. An elementary Mahler-measure quotient
estimate gives the head coefficient bound without a root-location
hypothesis. This replaces two unavailable shortcuts: retaining the
one-block root argument unchanged, and ignoring a shift-dependent
polynomial denominator.

Twenty exact tests use n=2,4,6,8 and J=1,3,5,9,13. They reconstruct
the determinant content, selected full Cramer denominators and all tall
maximal minors. Those tall gcds are Q^binom(n,3) in these cases only;
no uniform polynomial-existence theorem is inferred.

For two successive Schur blocks at (n,d)=(5,8), the retained shifts
J=1,3,5,9,13 use first rows/columns0,2 and then1,3. The second local
gcd contains the earlier factor, while the complete five-by-four
minor gcd is Q^4. At J=13 the full pivot after removing Q^4 has degree10
and opposite signs at31/100 and32/100. It has a root strictly inside
the unit disk. This kills the unchanged recursive outside-unit argument;
it does not obstruct L13106's norm bound.

## Complete finite free spaces and useful binary flags

At (n,d,J)=(5,8,13), retain all free columns4,...,8. The table uses
coefficient bit heights and the full primitive original source price.
The selected rows in each basis are not asserted to minimize that price.
The grading uses the integer coordinates
Y_m=6561^21 P_m(q)2^(E_(13+m)-E_18), m=5,...,8.
At grade s intersect the entire integral free module with all Y_m divisible
by2^s. A useful class there has sum_m(Y_m/2^s) odd. This is exactly an
odd count of minimum-valuation free terms; its numerical grade depends
on the displayed normalization. The table's binary index is the index
of that complete intersection in the saturated free module, not an
index obtained by discarding zero directions.

| Imposed module | Rank | First useful binary grade | Binary index | Maximum whole degree | Selected useful rows | Best margin, all rows | Best margin, useful rows |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Free degree at most21 | 52 | 2 | 4 | 36 | 0 | -349 | none |
| Its complete first useful-grade sublattice | 52 | 2 | 4 | 36 | 3 | -350 | -415 |
| Whole degree at most21, first useful-grade sublattice | 28 | 3 | 32 | 21 | 12 | -379 | -379 |

All 132 basis rows retain the free coefficients and reconstruct every
rational head, exact denominator and whole polynomial content. The first
basis has minimum selected free/full bit heights403/437. Those minima
are also403/437 over the entire second basis, but457/491 among its three
useful rows. The third basis has585/614 over both its full and useful
selected rows. The rank28 space is the final-degree
intersection of the full residual equations. Saturation, exact rational
nullity and complete binary indices are checked, with specialization-zero
and source-pair-zero directions retained. The
[[research/models_computation/source_arithmetic_tools/mahler/integer_fibers|full metric test]]
then treats the integral whole module itself, rather than interpreting
these selected-vector prices as minimum bounds.

## A bivariate parameter repair

Write the complete normalized source matrix as

```text
Q^(tj) r^(E_(J+t+j)-E_J) (rho^(t+j)-U),
U=u_J=-c0/(c1*rho^J).
```

This retains both components before specialization. Twelve formal boxes
use (n,d,J,D)=(4,6,9,14),(5,8,13,21),(6,9,15,31), and U degree0,1,2,3.
Each coefficient matrix has full column rank modulo1000000007; therefore
its rational polynomial kernel is zero. Larger Q degrees18,27,38 with
U degrees1,2,4,8 yield twelve further modular ranks. Their positive
modular nullities are only upper bounds for rational nullity.

At (4,6,9,18,2), a retained saturated integral basis proves the rational
kernel has rank3. Its evaluation rank is3 and its full source-pair rank2.
Formal coefficient bit height643 becomes789--790 after the complete
specialization denominator and polynomial content. Its margins are
-613,-615,-613. For the binary flag, first specialize using the common
integer clearing den(u_J)^2, then take
Y_m=6561^18 P_m(q)2^(E_(9+m)-E_13), m=4,5,6.
Intersecting the entire resulting binary flag gives first useful
grade37 and index2^61. The three selected flagged rows have formal
heights661--664 and specialized heights807--811; two are useful, and
their full margins are-635,-636,-638. All zero directions remain.

The repair is algebraically live, but neither the joint Q/U degree nor
its useful coefficient price is acquired uniformly. The small zero
boxes reject precisely those boxes; the larger repair prevents treating
them as a universal impossibility.

## Repairs and next link

The [[research/models_computation/source_arithmetic_tools/mahler/confluent_contacts|Euler-derivative repair]]
produces distinct image directions and buys an extra5n^2+O(n) of binary
precision. Its generic degree floor alone does not kill its paid budget.
The actual narrow cofactor tests instead have large exact minimum degrees
and negative full margins; a lower-degree source construction is missing.

The next direct link is a metric estimate on the complete integral tail
coset after imposing polynomial divisibility and final degree, or an
estimate on the fully refunded useful original image. A tiny real
quotient norm does not pay its integral fiber. Neither this failure nor
the selected finite negative margins refutes a stronger source-sensitive
integer estimate. The three positive zero fixtures and four native cycle
controls retain their exact failed nonvanishing hypotheses.

## Evidence

The `even_blocks`, `even_modules` and `even_parameter` parts of
[[research/models_computation/source_arithmetic_tools/mahler/evidence/_index|the exact evidence]]
rebuild the stated finite domains and whole prices. They retain no
private discovery inputs and rerun no lattice reduction. They check
finite identities and the complete specified modules, not uniform
useful acquisition or a native-source representation.
