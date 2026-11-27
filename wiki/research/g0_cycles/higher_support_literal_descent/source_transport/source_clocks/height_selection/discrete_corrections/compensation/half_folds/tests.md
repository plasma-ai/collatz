---
name: research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/compensation/half_folds/tests
desc: "Exact finite scopes, native fold repairs, half-block joins, generalized controls and their limits."
tags: []
sources: []
created: 2026-10-29T03:34:08Z
updated: 2026-10-29T03:34:08Z
---

# research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/compensation/half_folds/tests

***

## Native reduced-class and actual-factor tests

For reduced coprime counts(k,a), D0=2^a-3^k>0, a positive b-cycle
of slope a/k has minimum z with (3z+b)^k>=2^a z^k. This gives
an exact finite census by minima. It detects first return and records
primitive counts; complete absence checks also iterate every possible
odd minimum for exactly k steps without early pruning.

The initial fold test ranges over 2<=k<=12, k<a<2k, D0>0 and
proper divisors b of D0 whose exact minimum bound is at most 100000.
It tests primitive source periods up to 4k and retains gcd(b,E)=1.
There are 45 parameter cases and three omitted by the bound. Native191
is the single tested reduced-class failure; its exact counterexample
and all 463 unsuccessful eligible factors are separately replayed.

Two above-forcing minimum populations use odd 3<=b<=301,
b<minimum<=50b, period<=120, and odd 3<=b<=1001,
b<minimum<=30b, period<=200. They examine 558525 and 3639250
candidate minima and find 94 and 200 primitive native cycles,
respectively. Native means gcd(b,minimum)=1. Both have the following
five qualifying sources; none has an omitted reduced-class check.

| b | minimum | original counts | reduced counts | literal alternative |
| --- | --- | --- | --- | --- |
| 13 | 131 | (15,24) | (5,8) | 7 reduced cycle classes |
| 125 | 899 | (74,118) | (37,59) | no fold; 16 admitted marked factors |
| 233 | 647 | (16,26) | (8,13) | 15 reduced cycle classes |
| 233 | 727 | (16,26) | (8,13) | 15 reduced cycle classes |
| 233 | 1015 | (16,26) | (8,13) | 15 reduced cycle classes |

The targeted empty-class test uses all coprime 12<=k<=50,
k<a<2k, D0>0 and odd proper divisors 3<=b<=20001 of D0.
Its exact minimum cap is 250000. There are 612 tested cases, 344
empty reduced classes and seven omitted cases. Only over an empty
class does it search above-forcing native sources of counts(gk,ga),
2<=g<=8, with gcd(b,E)=1, then test all proper source factors.
The sole qualifying higher-period source found is native125 through
899, repaired by its 16 factors. These finite scopes do not prove H.

## Full half-block joins

For K=2k,A=2a, write e=UV, sum U=a+d and sum V=a-d.
Set X=2^a, Y=3^k, E=X+Y. The exact carry equation is

    C(e)=Y C(U)+2^(a+d) C(V),
    E|C(e) iff C(U)=2^d C(V) modulo E.

Negative d uses the inverse of 2. This supplies a source-dependent
join, rather than an independent candidate reduced word. For coprime
k,a with 3<=k<=12 and a the least integer such that 2^a>3^k,
alphabet {1,2,3}, the complete join finds 45 primitive sources,
44 above their native forcing. All 44 admit a reduced-class word.
There is no bound on native forcing in this particular finite word test.

For alphabet {1,2} and the corresponding coprime least-positive
classes with 2<=k<=18, no off-diagonal half pair occurs: all
E-admitted words repeat. This is a finite finding, not binary
repetition rigidity. The proposed carry-width proof is false:
at(k,a)=(18,29), the range of binary half carries of that total
has width greater than 17E, so congruence cannot be replaced by
equality through a width<E bound.

## Reflected and normalized folds

Source-only reflected searches use every integer seed in the proved
finite interval, actual valuations, full two-half height caps and the
reflected seam. Class counts at caps1,2,3,4 are (0,0,9,15),
(0,0,0,15) and (0,0,14,15) for native233 through647,727,1015.
Each cap-four set equals its complete reduced-cycle census. Native125
has counts(0,0,0,0), consistent with its all-cap proportional absence.
The exact signed successful trace is retained and separately replayed.

The constant-height normalizer test constructs sources with multiplier
3 or5, 2<=k<=4, k<=a<=3k, H in{1,2,3}, every positive base
composition f, and every sign sequence sigma_0=1,sigma_k=-1.
Use e_i=f_i-H(sigma_(i+1)-sigma_i)/2 on the first half and the
opposite adjustment on the second. Discard nonpositive letters and
nonprimitive words. The native forcing is D/gcd(abs(D),C), which
may be negative; the phases are positive integers.

All 7234 resulting primitive constructed sources satisfy every target
row, the seam and the denominator bound. There are 5155 coprime
normalizers, all integral, and 1459 nonintegral targets outside the
guard. The domain has 3617 multiplier-three,3617 multiplier-five
and622 negative-forcing cases. These are checks of the stated
theorem, not a reduction of arbitrary source shapes to its hypotheses.

## Coprime controls and transfer

The class identity is compared against literal seed search at caps
0,1,2 for 3x-1 through5 and17, 5x+1 through13 and17, offset59
through181 and217, offset281 through19, and the ordinary fixed point.
Negative ordinary cycles are also checked by exact conjugacy. Coprime
or odd original totals remain relevant controls; they do not pass an
even-period hypothesis by being omitted from it.

Polynomial checks use m in{3,5}, 2<=K<=7, K<=A<=2K+1,
gcd(K,A)=1 and abs(D)>1, and every cyclic word representative.
They cover 1893 representatives and2310 nonidentity dividing ordered
pairs, including994 negative-D and947 multiplier-five words. They
check the evaluation formula, Phi divisibility, unit status and the
full forcing transfer. The ordinary multiplier-five pair with maxima
43 and83 disproves any automatic rank conclusion. A count of useful
multiples, let alone an ordinary existence theorem, is not obtained.
