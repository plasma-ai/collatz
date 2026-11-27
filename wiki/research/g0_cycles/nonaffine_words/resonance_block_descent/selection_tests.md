---
name: research/g0_cycles/nonaffine_words/resonance_block_descent/selection_tests
desc: "Exact half-channel, spectral, reset and pair tests, including unequal-block failures and their source-dependent repairs."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/g0_cycles/nonaffine_words/resonance_block_descent/selection_tests

***

These tests attack the supplier link of the
[[research/g0_cycles/nonaffine_words/resonance_block_descent/_index|whole-source sketch]].
They use native integer sources unless expressly stated otherwise. The
[[research/g0_cycles/nonaffine_words/resonance_block_descent/evidence/_index|replay]]
regenerates the finite domains and checks the retained witnesses exactly.

## Both half cancellations remain an ordinary input

Five retained inner native controls, reanchored at actual equal halves, give:

| Forcing | Minus factor | Plus factor | Half carries | Eligible lags |
| --- | --- | --- | --- | --- |
| 11 | 47 | 209 | 103,179 | 0 |
| 59 | 5 | 59 | 29,31 | 0 |
| 59 | 5 | 59 | 23,37 | 0 |
| 209 | 47 | 209 | 125,157 | 0 |
| 149 | 502829 | 3691475 | 8049805,12063355 | 0 |

Every minus factor cancels; the plus factor does not. No eligible lag exists,
so these examples cannot compare competing lag residues. The unit-rational
source also has no residue at a prime left in its denominator. The complete
primitive-necklace test with even K<=14, 3^K<2^A<4^K and an actual equal
half has 303110 words, 14 full plus-factor cancellations and no eligible lag
among those 14. This finite empty intersection proves no global exclusion.

A nonvacuous local test is

    w=(1,5,1,1,1;1,1,1,1,5), K=10,A=18,
    D_h=269, E=755, D=203095,
    C(u)=1351, C(v)=211, C(w)=436325.

The entire source 5-part cancels: v5(D)=v5(C)=1 and 5 divides E. Native
forcing is 40619. The adjacent interpolation with r=1 has word
(4,2,4,1,1,1,1,1,1,2), starts at 2373043/5 and has denominator 5 at every
phase. Four neighboring placements of the two 5s give two admissions and
two rejections. This refutes local upper-factor integrality as a sufficient
lag condition. It does not cancel all of E or D_h and leaves simultaneous
use of both ordinary half cancellations open.

## Spectral and reset diagnostics

For all primitive necklaces with 2<=K<=12 and 3^K<2^A<4^K, there are
151814 words and 11312 incidences of a full source prime-power cancellation.
Of these, 2546 have prefix-matrix corank at least two; 449 have p>K, and
402 of those have coprime original counts. This is a finite census, not a
distribution statement about ordinary sources. The
[[theory/g0_cycles/L11655_corank_one_admission_image/_index|corank-one theorem]]
and [[theory/g0_cycles/L11661_twisted_roots_do_not_force_fold/_index|explicit fold failure]]
explain why additional roots do not themselves supply target words.

On the deterministic sampled positive word with (K,A)=(1636,2593), the tap
sets (0,1), (0,1,2), (0,7,17), (0,1,2,3), (0,17,97,307) have respectively
7,28,158,82,1235 normalized prefix patterns. This gives no tap-count lower
bound and makes no assumption that an ordinary word is random. A cited
unit-equation estimate is not used as a premise: an unspecified bound with
tap count growing with K would not resolve this question, and signed
coefficients require control of vanishing subsums.

Three deterministic sampled (40,64) words have 44,50,50 two-label relations
with nonzero coefficients in [-3,3] and right side -1,0,1; all are literal
source edges. No three-label affine reset with coefficient sum zero and
the same bound occurs. There are 315,342,339 equal-exponent four-label
identities, respectively:

    2^e(X_(i+1)-X_(j+1))=3(X_i-X_j), e_i=e_j=e.

Thus numerical resets exist. Their absence with only three labels does not
classify more general resets. The complete interior value graphs from the
[[theory/g0_cycles/L11660_dyadic_convex_reset_values/_index|dyadic convex criterion]]
are acyclic in these controls:

| Source word, multiplier and forcing | Interior vertices | Internal edges |
| --- | --- | --- |
| (1,1,2,2,1,1,3,3), 3, 11 | 32 | 18 |
| (1,2,1,2,1,2,2,2), 3, 233 | 1146 | 419 |
| (1,2), 3, -1 | 0 | 0 |
| (1,3,3), 5, 1 | 12 | 2 |

Changing a representation does not establish recurrence of its value. A
restricted reset grammar could add information but needs its own ordinary
totality argument.

## Pair returns beyond the failed lag family

For each resonant source with (h,B)=(3,5),(11,17),(121,191), choose the ten
original phases ah and ah+h-1 for 0<=a<5, all distinct ordered pairs,
r=0,...,4 and either sign. Odd-part normalization yields 810 distinct seeds.
Exact trajectories are followed with a 12000-step search cap and a cache of
already proved closed trajectories. A cap is never treated as closure.

| Source counts | Proved closed seeds | Nonconstant lower-rank seeds | Unclassified |
| --- | --- | --- | --- |
| (15,29) | 810 | 124 | 0 |
| (55,89) | 436 | 277 | 374 |
| (605,959) | 0 | 0 | 810 |

For the first source, d=104504401 and
oddpart(abs(4X_0-X_2))=105087153 reaches the least target phase after 38
steps. The target word is (2,1,1,4,1,3,1,1,2,1,2,1,2,2,5); its period is
15 and its maximum 538202513 is below the source maximum 587936357.
For the second, oddpart(4X_0+X_10) reaches a period-55 target after 217
steps to its least phase, reducing maximum from
70413765712072679080528574597 to 37860446136727370794780671857.
The complete target word and exact seed are retained as replay inputs.
The third source has min(X)>31d; its finite search leaves all returns open.

The explicit five-block target is a different question. For all three
sources, no original phase pair with either sign and any relative exponent
enters the target with offsets (0,0,2,1,1) directly. This is exhaustive for
that target: at r>=1 the seed is odd and 2^r X_i<=M+z; at r=0 any
normalizing power satisfies 2^s z<=2M. The same test on one-step target
preimages with incoming exponent 1,...,8 adds 44,166,1820 values and still
finds no pair entry. It does not bound all preimages, long transients or
entry into other cycles. The useful pair witnesses above remain valid.

## Equal counts do not replace equal words

The [[theory/g0_cycles/L11657_five_block_conductor_descent/_index|five-block theorem]]
uses five copies of one base word. If only the counts agree, the same fixed
offset change can fail admission. Take blocks
(1,4),(1,4),(1,4),(2,3),(4,1). Source offsets (0,0,0,0,4) give D=536811863,
C=22551493 and native forcing 11421529. Target offsets (0,0,2,1,1) give
C=168205253 and denominator 47 at that forcing.

Rank can fail independently. For blocks (1,2),(1,2),(1,2),(2,1),(2,1) at
forcing 465239, both source and target admit with period 10, but the same
offset change increases maximum from 1754599 to 2006707.

Adaptive choice among all 70 offset vectors repairs these two examples.
The first has three admissions and one useful target, offsets (1,0,1,0,2),
reducing maximum 9197501 to 8876525. The second has 70 admissions and 35
useful targets; offsets (0,0,0,1,3) reduce maximum to 1496407.

A complete test with each block independently chosen from
(1^(h-1),E), (2,1^(h-2),E-1), (1^(h-2),2,E-1), E=B-h+1,
has 243 sources in each of the cells (h,B)=(3,4),(15,23),(121,191).
All 729 have min(X)>3d and an admitted lower-rank offset target.
The [[theory/g0_cycles/L11658_guarded_offset_failure_and_repair/_index|full modulus-83 counterexample]]
refutes universal native coverage of this adaptive selector despite those
successes. Its internal-word repair uses an actual new carry residue and
preserves the complete conductor. At the displayed alignment its changed positions do not fit in a cyclic
interval of half the original period.

## Exact remaining link

The live repair is to choose actual positive internal block words from the
complete source and full determinant congruence, with a rank guard fixed in
advance. A residue vector alone does not realize a word, and native
cancellation of one prime does not establish ordinary cancellation of every
prime power. The executed modulus-83 repair is a first test beyond fixed
offsets, not a supplier theorem. Both ordinary branches and the unbounded
pair-return selector remain open. No target refutation follows from these
restricted failures.
