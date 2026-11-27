---
name: research/g0_cycles/trace_integrality/source_transport/tests
desc: "Complete finite domains, source counts, literal controls and precise limits of signed transport evidence."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# research/g0_cycles/trace_integrality/source_transport/tests

***

All computations use exact integers or fractions. A source word
is represented up to cyclic rotation, with minimal positive forcing
b=D/gcd(D,rho_e). Thus the small source collections below consist
of changed-forcing cycles; neither collection contains a nontrivial
ordinary source. Positive word decoding includes the closing exponent.
Integral hits check every row, exact odd parity, full residual, primitive
period and maximum. The full-D unit result is distinguished from the
weaker source-residual unit result.

## Arithmetic domains

Shared count pairs use 2<=t<=40, t<n<2t, Delta=2^n-3^t>1,
t<K<=80, K<A<2K, D>0 and gcd(K,A)=1. Exactly 196 pairs have
Delta|D. Source-word block tests instead use all 2941 primitive
coprime-count necklaces with 2<=K<=9, K<A<2K and D>0, then every
proper cell in this range whose determinant divides E. There are 21
source-cell cases and 105 admissible phases, with no vanishing block
or literal closure. No periodic-block repair applies. L2644's three
retained unbounded-family instances use r=5,145,285 and reconstruct
every positive odd integer source row.

The fixed-331 test uses n=1,2,3 high rows and every cyclic low-run
composition with 29n<sum a_i<52n, D>0, gcd(K,A)=1 and 11|K.
Its 0,38,5717 run words have no integer anchor. The latter 5755
are units at 331 and satisfy both valuation laws and the exact run
product, but all have high minimum below the ordinary bound. These
finite domains are not claimed to cover arbitrary ordinary run counts.
The independent integer inequalities and rational interval certificate
in L2645 are recomputed without an external irrationality measure.

## Coprime dyadic multipliers

For the 2941 coprime sources, the polynomial family consists of
pi^j+1, pi^j-1, (pi-1)^(-1), and their unordered products of two,
with 1<=j<K, reduced modulo pi^K-2 and deduplicated. Monomials
are omitted. Its 440818 operations yield 87 positive power images,
51 positive words and one lower-rank image, the latter at E=1.

The rational family instead uses pi^j+/-1 and their exact inverses,
and every unordered product of at most two factors, deduplicated after
reducing scalar denominator. Its 1346150 operations give 525 power
images, 290 words and 282 integral targets; eight words fail
integrality. There are 138 decreasing integral operations, of which
136 have a denominator unit at E and 134 at D. Five of the full-D
unit decreasing operations have E>1. Exact amplitudes check all
mass and trace rows on those 138 operations; 43 have no alignment
inside the bounded-height box. General rational-factor control tests
are limited to coprime control counts with K<=18; the full family
tests below include every retained control.

The special Q=P cyclotomic test covers 2366 odd-K sources in this
coprime domain, with 27 power images and 25 positive words, all
decreasing. A separate rank test exhausts 174760 binary-coordinate
vectors at odd K=3,5,...,17, trying every coprime positive-D A<2K.
It also samples 5000 multilevel vectors at each of
K=11,13,17,19,23,29,31,41,61 with fixed pseudorandom seed 20261027.
The total 20800 word operations include 20151 decreases and 649
increases. All 581 satisfying the count hypothesis decrease. The
45000 multilevel samples are reproducible sampling, not an exhaustive
enumeration of that larger class.

## Full-dimensional families

All 3506 primitive necklaces with 2<=K<=9, K<A<2K and D>0
are included, without a gcd restriction. Testing Gamma=Phi(P)^(-1)
at every j with Aj-hK=d and gcd(j,K)=1 gives 4384 basis tests,
77 power images, 49 positive words, 47 integral targets and 46
full-D-unit images. All 49 rational maxima decrease. Fifteen word
images have noncoprime counts, all full-D-unit and decreasing.

For the following families choose the least such j. For each
1<=r<K put t=floor((dr-1)/K), Q=2^(-t)*P^r, so 1<=dr-tK<=K.
Every family uses these K-1 monomials.

| Family | Operations | Positive words | Integral words | Full-D-unit decreases |
|---|---|---|---|---|
| Phi(Q)^(-1) | 26605 | 164 | 159 | 142 |
| (I+Q)^s, 1<=s<=12 | 319260 | 92 | 92 | 91 |
| Two distinct positive factors | 88657 | 18 | 18 | 16 |
| Two signed inverses, repetition allowed | 115262 | 45 | 45 | 44 |

The single signed family has 214 power images, 25 noncoprime word
images, 155 residual-unit decreasing operations at 147 sources, and
two rank increases. The positive powers admit 66 sources, every one
already at s=1. The mixed positive family admits seven sources, none
outside single positive averaging. The double signed family has 64
power images and admits 34 sources; nine are outside the single
signed family, but none is outside the union with positive averaging.
Its 21 additional target operations do not add a source to that union.
No theorem about arbitrary products follows from these bounded tests.

The tied-layer test exhausts binary g at (K,A)=(10,16) and every
allowed basis. Nine word pairs pass, including one with two minimum
coordinates. That pair has primitive periods five, not ten.

## Mandatory controls and retained large words

The 13 literal inputs in evidence/assets/controls.json include 3x-1
through 5 and 17, 5x+1 through 13 and 17, two multiplier-181 cycles,
and changed forcings 233,499,191,251,277,2617,137264267. Negative
ordinary mirrors of both 3x-1 controls are checked explicitly. The
global versus minimum-restricted leastness of the 251 control remains
as specified in the parent trace-integrality control table.

Under the monomial cyclotomic and positive families, the 5x+1 cycle
through 13 admits a decrease 83 to 43 with amplitudes (4,0,1)/5.
The cycle through 17 has a rational image with maximum 97/3 and bad
denominator three at residual three; it is rejected. The 233 control
has a rational image (2,2,1,2,1,2,2,1) of maximum 26815/7 with
bad denominator seven at residual seven; it is rejected. The 499,
191,251,277 and two retained trace-experiment words have no admitted
image in these families. Changed forcing is preserved throughout.

The three extra near-count words at K=17,41,306 are stored exactly
in evidence/assets/near_sources.json. Their single signed tests number
16,40,305; positive-power tests 192,480,3660; mixed positive tests
120,780,46360. Each count is complete for its declared family and
each has no image. Periods 17 and 41 also have no two-inverse image
in 136 and 820 tests respectively. No exhaustive two-inverse result
is asserted at period 306. Counts, primitive periods, exact extrema,
residuals, count inequalities and the period-306 size bound are freshly
checked from the words.

## Evidence standing

[[research/g0_cycles/trace_integrality/source_transport/evidence/_index|The executable evidence]] is author evidence only.
Written proofs carry the universal arithmetic, transport and rank
statements. These finite tests decide the stated repairs and retain
counterexamples; they do not infer ordinary-source admission from
absence of a small ordinary countercycle.
