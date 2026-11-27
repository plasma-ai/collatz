---
name: theory/models_computation/burst_compression/L9957_projected_spans_and_boundary_failures/_proof
title: "Proof: Paid projected spans and intrinsic boundary failures"
desc: "The exact argument, its arithmetic costs and its stated scope."
tags: []
sources: []
created: 2026-10-28T20:00:00Z
updated: 2026-10-28T20:00:00Z
---

# Proof: Paid projected spans and intrinsic boundary failures

***

## Conventions and original-chart witnesses

Every local word lists its 3n-1 bits starting at absolute index 6n+1.
TM means epsilon_j=popcount(j) mod2, one fixed infinite word. The center
word is 0^(2n-1)1 0^(n-1), a family of stress tests, not a fixed infinite
source. The original chart is the shifted origin chart of L9955.

| n | Word | Free D | Full coefficient rank | Index in S6 | Certified surplus s |
| --- | --- | --- | --- | --- | --- |
| 4 | TM | 2 | 8 | 1 | 131 |
| 8 | TM | 9 | 15 | 1 | 457 |
| 8 | center | 9 | 9 | greater than 2^503 | 384 |
| 8 | center | 10 | 18 | 1 | 440 |
| 10 | TM | 15 | 18 | 1 | 682 |
| 10 | center | 15 | 15 | 1 | 673 |

Each surplus is the exact integer inequality 5H 3^E 2^s<2^V,
E=68n^2+46n,V=120n^2+75n+7, for the actual lifted integer span.
The center degree-nine index is

```text
34712932747575263777795476051709119942645368389386798953391201850912746212484704258432662415305068538095739216790932661084602553665998342769701161163940
```

It contains 2^2 and no factor three, so discarding primary factors
would not erase the large odd index. The degree-nine image was already
paid; unit image is not an acceptance condition for the consumer.
The stored evaluated basis need not use the same integer combinations
as the stored coefficient basis; its height is checked directly.

## Separated witnesses and the degree-surplus repair

The separated chart is J={0,2,...,2n-2} of L9956.

| n | Word | D | B | Full coefficient rank | Free height | Surplus s | Index in S6 | Surplus at D=n^2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | TM | 5 | 17 | 9 | 9 | 106 | 2^9 | 59 |
| 8 | TM | 24 | 77 | 17 | 3107638644 | 336 | 2^138 | 171 |
| 8 | center | 25 | 85 | 14 | 3590061868 | 299 | 2^171 | 138 |
| 4 | 00000001110 | 16 | 20 | 60 | 2 | 49 | 2^15 | 49 |

Here H in the integer price comparison is the analytic upper bound
17^(D+B)(n+1)n!(D+1) times the displayed free height. All rows have
independent common-top free coefficient span modulo three. Multiplying
them by Y^(n^2-D) preserves that rank, their coefficient heights and
membership, and gives the last column's exact prices at the quadratic
cutoff. The entire integral lift is homogenized; none of the displayed
indices is divided out for free.

## Why these certify complete lattices

The assets contain integral coefficient rows P. Exact polynomial
division checks delta|NP for every row. Their Smith invariant factors
are all one, proving that their span is primitive in the coefficient
ambient group. A modular rank lower bound for the full remainder
constraint matrix, together with these independent exact null vectors,
proves the rational kernel dimension. Primitivity and equal rational
span then prove that P is the entire integral coefficient kernel.
Modular rank here is a certificate for exact rank, not a heuristic
replacement for it.

Evaluation of this complete lattice and row HNF give its exact image.
An independently constructed unimodular integer-kernel transformation
of A gives its full free lattice S; adjoining mZ^r constructs S6
exactly. Integral membership and determinant ratios give the indices.
For the original chart, multiplying free image rows by the actual
maximum ternary denominator power and applying -G gives the original
integer rows. For the separated chart, exact polynomial division and
full homogenization give them. Every original equation, rank and
integer price is then checked without a floating-point comparison.

## Degree and boundary counterexamples

| n | Word | Cutoffs checked | Coefficient dimensions | Evaluated ranks |
| --- | --- | --- | --- | --- |
| 2 | 01011 | 0,1,2 | 1,3,6 | 1,2,3 |
| 3 | 10010110 | 2,3,4 | 5,8,12 | 2,3,4 |

These exact entire bodies refute transfer of the origin candidate
d_max<=n(n-1)/2 to the even chart. They do not refute the relaxed
candidate floor(n^2/2), which remains open.

The entire integral body at n=3,word00010001,D=2 has rational top
rank four but top rank three modulo three. At D=3 the latter rank is
four. At n=4,word00000001110,D=5 the rational top rank is five but
both mod-two and mod-three ranks are four; at D=6 both are five.
These are complete integer kernels, reconstructed using an exact
unimodular transformation and an independent rank certificate. They
are intrinsic boundary failures, not failures of a guessed basis.

## Cancellation and scalar denominator failures

At n=3,word00001001 the origin determinant is (1-Y)^2,
e_max=14,b=32,c_J=4. Thus 3^b<=H_A is false; the cancellation
term in L9955 cannot be omitted. At n=6,word00000000110000110,
the origin determinant's tropical degree is35, its degree31 and
its leading coefficient -3. Here c_J=9, not just twice the degree
deficit. A unit leading-coefficient repair is false as well.

The scalar Gaussian product product_(j=1)^(n-1)(1-Y^j) does not
clear all origin Cramer denominators. For n=2,word00001 the reduced
common denominator is 1+Y; for the n=3 center it is (1+Y)^2.
The n=4 TM and center common denominators have degrees seven and nine,
whereas that Gaussian product has degree six. Exact gcd and division
reconstruct these counterexamples. Vector-valued degree selection is
not refuted by this scalar failure.
