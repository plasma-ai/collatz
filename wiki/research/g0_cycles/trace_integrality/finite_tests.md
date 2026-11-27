---
name: research/g0_cycles/trace_integrality/finite_tests
desc: "Exact signed-target, conditional-residue, equal-half and literal-window tests, with their finite domains."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# research/g0_cycles/trace_integrality/finite_tests

***

The [[research/g0_cycles/trace_integrality/evidence/_index|evidence entry point]]
recomputes the following exact finite tests. They do not prove either
ordinary-source supplier.

## Signed amplitudes and scalar cancellation

The sources are e9=(2,2,2,1,2,1,2,2,1) and
e18=(3,2,1,1,1,2,2,2,2,1,1,3,1,1,2,2,1,2), with reduced
unit-forcing denominators 2617 and 137264267. The targets are all primitive
(3,5) and (6,10) words, respectively. Every full mass row and every separate
signed shift orbit is checked.

| Source counts | Targets | Coefficients integral at all odd primes | At five | Ordinary integral targets |
|---|---:|---:|---:|---:|
| (9,15) | 6 | 0 | 0 | 0 |
| (18,30) | 120 | 0 | 6 | 0 |

For e18 every coefficient vector has minimum 17-adic valuation -1.
There are 35 orbit-sign patterns, none everywhere positive. Thirty-six
target carries are divisible by five, but only six coefficient vectors are
five-integral. These are the rotations of (1,1,4,1,2,1), with rational
target values (397,625,967,185,307,245)/59. They satisfy literal rational
force-one rows and fail integer closure at 59.

Scaling e18 by b=137264267 produces an actual integer 3x+b source.
Scalar cancellation admits all 36 of those targets: gcd(b,295)=59, so
the exact target condition is 5 dividing rho_V(3). Every target phase is
evaluated from the signed amplitudes and its literal rows are checked.
This is a larger certificate class, not an ordinary target supplier.

## Conditional residues and full complementary cancellation

The complete domains are p=2,t<=8 and p=3,t<=6, with t<=a<=2t,
2^a>3^t; for p=3 retain only cells with binomial(pa-1,pt-1)<=60000000.
There are 28 cells and 490983735 positive source words; 167556989 lie
in the strict strip a<2t. Exactly 5870 primitive words cancel the entire
complementary factor, 2520 in the strict strip. Each of these has a target
of the quotient counts with compatible denominator. This finite observation
does not extend to a uniform theorem, as the
[[theory/g0_cycles/L2633_complementary_denominator_descent/_index|least-rank counterexamples]]
show.

For each row below, condition on the displayed prime q dividing rho_e(3).
The numerators count words also divisible by Delta_(t,a).

| (p,t,a) | q | Unconditional zero trace residue | Conditional zero trace residue |
|---|---:|---:|---:|
| (2,3,5) | 59 | 36/126 | 0/6 |
| (3,3,5) | 2617 | 504/3003 | 0/6 |
| (3,5,8) | 186793 | 62775/817190 | 0/50 |
| (3,6,10) | 7 | 179424/51895935 | 26082/7414713 |

In the last cell, cancellation of the entire complementary factor admits
144 words and no zero trace residue. The conditional distributions are not
independent, and conditioning on one prime is not full complementary
cancellation. No literature equidistribution statement is used as a premise.

## Order and unmodified arcs

All equal-mass two-block pairs with t<=8, t<=a<=2t and 2^a>3^t are
tested by grouping individual carries modulo 2^a+3^t. Nonzero differences
can cancel that full factor, as the
[[theory/g0_cycles/L2635_single_word_twisted_exclusion/_proof|explicit 1319 example]]
shows. None of these distinct pairs also has trace divisibility. The finite
range does not prove a general exclusion of coupled block differences.

An unmodified arc/subsequence test enumerates every positive word with
K<=8 and A<=2K+4, retains reduced denominators <=200, and considers
every odd forcing multiple <=200. The domain has 167500 words and
367 primitive cycle/map entries. Among 86 sources with an enumerated
shorter nonfixed cycle of different density, 22 admit one as a cyclic
substring and 39 as an unmodified cyclic subsequence. The source at 3x+11
misses its smaller word (1,5), whose exponent five is absent from the source.
These are complete statements about this word domain, not all cycles of
the maps. Free closing changes the last exponent and lies outside this
failed construction.
