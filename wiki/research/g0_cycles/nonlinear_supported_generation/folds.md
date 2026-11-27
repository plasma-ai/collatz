---
name: research/g0_cycles/nonlinear_supported_generation/folds
desc: "Mixed 5/7 block folds, exact seven normalization, nonlocal donor payment and the remaining ordinary cyclic cover."
tags: []
sources: []
created: 2026-10-28T05:20:00Z
updated: 2026-10-28T05:20:00Z
---

# research/g0_cycles/nonlinear_supported_generation/folds

***

The block families

$$
A_b:(2,b)\longmapsto(1,b+1)\quad(b\ge1),\qquad
B_b:(3,1,1,2,b)\longmapsto(1,1,2,4,b-1)\quad(b\ge2)
$$

have carry ratios $5/7$ and $475/665=5/7$. The five-row family escapes
the complete pair-tiling restriction. The
[[theory/g0_cycles/nonlinear_supported_generation/L9093_mixed_fold_minimum_descent/_index|conditional minimum-descent theorem]]
establishes exactly what a whole cyclic cover would supply.

## Arithmetic and occupation

At a source boundary $n=7z$, the target boundary is $5z$. For a full
word of length $K$, exponent sum $A$, carry $C$ and conductor
$D=2^A-3^K$, the exact condition is

$$
v_7(C)\ge v_7(D)+1.
$$

Every tiled carry is divisible by 7. If $7\nmid D$, source integrality
therefore pays the condition. In particular an odd number of $B$ tiles
gives odd $K$ and makes this automatic. When $K$ is even, sharing 7
occurs exactly at $A\equiv K/2\pmod3$. Regrouping the same word
does not change these clock data.

Once the boundary gate holds, the common scale matches every boundary.
Forward and backward recurrences prove every intermediate an odd positive
integer. Every target row has one occurrence in the presented cyclic word;
combining repetitions gives positive integer occupation. Both cyclic
products are $2^A/3^K$, so count, dyadic charge and full prime balance agree.
The source and target may have different primitive periods. Their shared
mean below 2 excludes primitive fixed 1.

The minimum comparison is strict tile by tile, while the maximum increases.
Consequently this construction belongs to the least-minimum proof sketch.
It cannot close a proof that had fixed maximum and period as its rank.

For the supported version, the
[[theory/g0_cycles/nonlinear_supported_generation/L9094_mixed_tiles_force_five/_index|cyclic modulo-5 potential]]
forces 5 in the actual source support. The proof obtains $9A\ge16K$
under avoidance of 5, contradicting
$2^A\le(10/3)^K$ for ordinary unit-source states at least 3.
This pays transformed boundaries, not their intermediate states.

## Nonlocal primes can be paid simultaneously

Let $n_h$ be source prefix states from $7z$ and $y_j$ target prefix
states from $5z$. Their exact carries yield

$$
5\,3^j2^{A_h}n_h-7\,3^h2^{B_j}y_j
=R_{jh}=5\,3^jC_h-7\,3^hC'_j.
$$

For $\gcd(y_j,15)=1$,
[[theory/g0_cycles/nonlinear_supported_generation/L9095_nonlocal_donor_resultant/_index|L9095]]
identifies the donor test as $\gcd(y_j,n_h)=\gcd(y_j,R_{jh})$.
A paired middle $(15z+1)/2$ necessarily has a prime absent from its
three local source states. Support therefore requires another source
position; it does not require a finite supply of prime powers at that donor.

The ordinary source path

$$
1673\to1255\to1883\to2825\to2119\to3179
$$

has word $(2,1,1,2,1)$. The fold of its first pair is
$1195\to1793\to1345$, with $1793=11\cdot163$. The distant
source states $3179=11\cdot17^2$ and $2119=13\cdot163$ pay its
middle. On the fixed support of this six-state source,

$$
\rho(5019)\rho(3765)=\rho(3585)\rho(5379).
$$

Both new classes escape the five-row source span and the rational
dictionary rank rises from 5 to 6. Its next target state is 1009,
an unpaid prime, so this is an accepted path and not a supported cycle.

The stronger
[[theory/g0_cycles/nonlinear_supported_generation/L9096_simultaneous_supported_folds/_index|fixed 42-row construction]]
pays two consecutive folds on one source support. All four new classes
escape the entire source span, and the dictionary rank rises from 42 to 44.
Its local minimum decreases from 117595 to 111995, but the donor context
has minimum 91. Its successor needs prime 15187, absent even from the
complete original path to 1. Simultaneous literal support is possible;
global minimum descent and closure are distinct remaining obligations.

## Finite carry-language test

For every phased word with $2\le K\le10$ and
$3^K<2^A<4^K$, form $5C/7$ when it is integral and decode it as a
same-clock word. The carry decoder repeatedly subtracts $3^{k-1}$,
reads the exact 2-adic valuation, and removes that power of 2. The
last carry must be 1 and the final exponent positive. The executable
evidence recomputes the complete finite domain:

| Property | Number of phased words |
| --- | ---: |
| In the stated positive-mean domain | 119518 |
| Carry divisible by 7 | 17136 |
| Actual decoded target word | 1516 |
| Decoded and not an aligned paired source | 1346 |
| Nonpaired with no proper common-clock prefix already folded | 543 |
| Decoded without a smaller minimum | 601 |
| Integral after clearing at the source's primitive offset | 1417 |
| Failing that seven denominator test | 99 |
| Integral and supported after that offset clearing | 2 |

These are phased words, including imprimitive presentations. The tile $B_2$
is an atomic nonpaired example; neither decoding nor the counts
prove coverage of ordinary positive unit cycles.

Both supported offset successes are rotations of the offset-11 cycle

$$
49\to79\to31\to13\to25\to43\to35\to29\to49.
$$

Its fold at 49 begins at 35 and returns the same state set. Its minimum
stays 13. This is an exact counterexample to deducing proper descent from
a smaller selected boundary. These offset objects are not unit sources.

## Exact open links and next test

Unrestricted $A/B$ coverage is false: the rational unit cycle with word
$(1,1,3)$ has states $(19,31,49)/5$, no exponent 2 and no $A/B$ tiling
even after repetition. Coverage of a least positive ordinary unit
countercycle remains unknown. At shared even conductors the seven gate
also remains unknown; primitivity or a new grouping alone does not pay it.

The credible extension is the larger literal carry language already exposed
by the finite decoding test. For each candidate block, prove a statewise
minimum comparison and its exact boundary congruence, then test whether its
source words cover previously uncovered patterns. For a supported target,
the nonlocal resultants must be solved on the **same** source cover. A
larger collection of rational targets without a forcing argument does not
advance this link.

Finally, two cycles of a deterministic map that share a state are the same
primitive cycle: the common state determines every successor and the first
return. A distinct smaller target cannot be completed by attaching an old
cyclic source arc through a shared state. It may reuse primes without
reusing states. Native M5 and the offset-11 control illustrate the former
failure; the M17-to-M5 construction in L9087 has disjoint state sets.
