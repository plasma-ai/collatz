---
name: research/models_computation/source_arithmetic_tools/mahler/refunded_images
title: "Refunded images and the remaining source arithmetic"
desc: "Odd saturation removes an auxiliary image price, leaving a precise source-dependent minimum; finite right images distinguish index from contact."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Refunded images and the remaining source arithmetic

***

The complete left correction has an exact projective reduction:
[[theory/models_computation/L11201_left_image_odd_saturation/_index|its odd saturation]]
is the binary congruence lattice of the unchanged source. The remaining
arithmetic is not a denominator-clearing problem. A sufficient input is
unbounded growth of this lattice's first minimum, which is exactly
irrationality of the source. That input remains open.

## The complete construction

Use the [[research/models_computation/source_arithmetic_tools/mahler/paired_corrections|full paired source and correction]].
For an integral even-kernel basis v_i, let C_i be the complete rational
original pairs of Pi_left(v_i). Clear their common denominator D and
divide their entire global coordinate gcd g. Their normalized integer
image Lambda may have a large odd index.

For an integer x in Lambda^(odd), the HNF supplies a positive odd d
with dx in Lambda and an explicit expression in its generators. Lift
that expression through the original correction, clear the full vector
denominator and divide its vector content. The final complete primitive
source pair is exactly prim(x), up to sign. The multiplier d is paid
and refunded by the individual pair gcd. No weighted coefficient norm
is being controlled, and the corrected global integral image is not
identified with the full integral kernel image.

For every n>=1,d>=n+1,J>=0,

```text
Lambda^(odd)=L_kappa(xi),
L_kappa(xi)={(a,b) in Z^2:a*xi+b=0 mod 2^kappa},
kappa=40[binom(d,2)+Jd]+nu'+11.
```

The conductor nu' is exactly that of L11198.
The formula includes J=0 and the rank-two boundary d=n+1. It follows
from equality of the two local Cramer kernels, preservation of free
coordinates and the exact two-coordinate binary index. It removes shifts
and growing kernel rank from this consumer without proving a weighted
odd-coset bound or a bound for a higher successive minimum.

## The useful direction and its exact gap

Let ell=lambda_1(L_kappa(xi)) in Euclidean norm. The
[[theory/models_computation/L11202_binary_image_useful_consumer/_index|Gauss consumer]]
constructs a primitive pair with 3|a, 3 not dividing b and

```text
v2(a*xi+b)>=K,
K-log2 max(|a|,|b|)>=log2 ell-log2(4/sqrt(3)).
```

It is nonzero at every integer original. If ell is unbounded cofinally,
then for each one fixed positive M it eventually pays log2(M+1), giving
a contradiction under xi=M. No quantitative rate is necessary. But

```text
ell tends to infinity iff xi is irrational over Q.
```

Thus this is a fully explicit sufficient irrationality input, not an
irrationality proof. It is not claimed necessary for positive-integer
exclusion, strictly weaker than a broader win, or equivalent to the
[[theory/models_computation/L11182_quadratic_odd_coset_height/_index|weighted odd-coset estimate]].
Those distinctions matter: a finite first-minimum upper bound cannot
supply this lower-growth assertion.

Writing rho_k=-xi mod 2^k, rho_(k+h)=rho_k+2^k t gives the complete
integral transition

```text
((1,rho_(k+h)),(0,2^(k+h)))
 =((1,t),(0,2^h))*((1,rho_k),(0,2^k)).
```

The determinant price is 2^h and there is no lost odd denominator.
Nested lattices make ell nondecreasing. They do not make it unbounded:
for xi=1895, once 2^k>1895 the new blocks have t=2^h-1 and the
primitive line (1,-1895) persists forever. This is the precise failure
of an induction using transition size or local valuation profiles alone.
For the actual source, exclusion of a bounded persistent rational line
is open. Functional nonperiodicity is not value irrationality.

## Finite fully lifted prices

[[theory/models_computation/L11203_finite_odd_saturation_lifts/_index|The compact replay inputs]]
retain both exact Gauss rows and a short ternary combination for twelve
images. All preimages, full heads, denominators and individual contents
are reconstructed. The left actual source gives:

| n | kappa | First valuation, height | Second valuation, height | Ternary margin |
| --- | ---: | --- | --- | ---: |
| 2 | 2227 | 2229, 1113 | 2227, 1115 | 1112 |
| 4 | 8215 | 8213, 4106 | 8215, 4108 | 4107 |
| 6 | 17867 | 17868, 8934 | 17866, 8933 | 8934 |
| 8 | 32488 | 32488, 16244 | 32490, 16244 | 16243 |

The height is the bit length of the maximum absolute primitive coefficient.
All actual Gauss rows have |a|>1, so primitivity itself also excludes an
integer root. The fixed-1895 control has one zero row and nonzero/guarded
margin 10, which fails to pay log2(1896). Increasing a finite exclusion
range is not an unbounded source-height theorem.

For a general odd-saturated image centered at rho, its source contact is
sigma=min(kappa,v2(xi+rho)). The actual right-pivot examples give

| n | Index kappa | Source contact sigma |
| --- | ---: | ---: |
| 2 | 2459 | 2343 |
| 4 | 8780 | 8557 |
| 6 | 18921 | 18602 |
| 8 | 34535 | 34132 |

The useful-margin bound loses kappa-sigma in these cases. Treating the
index as source precision is false. The lower bound from each full
preimage's ordinary conductor is retained separately from intrinsic
contact; neither replaces the other silently.

## Continuation and controls

The first-minimum route now needs actual numerator arithmetic that
excludes a persistent rational line. Its first nonlinear candidate is
[[theory/models_computation/L11205_quadratic_carry_radical/_index|the complete carry invariant]],
whose radical is precisely the original direction. Retaining that
coordinate restores the full endpoint recurrence but still needs a
height estimate. The parallel
[[research/models_computation/source_arithmetic_tools/mahler/interval_arithmetic|interval product route]]
retains both endpoints and offers another precise sufficient input.
Neither failure rules out a different nonlinear relation retaining the
source, or an arithmetic estimate beyond local profiles.

The ordinary originals of the signed cycles through 5 and 17 and quinary
cycles through 13 and 17 retain a bounded rational line in their binary
lattices. Their ternary-guarded finite prices do not pay M+1. No growing
quadratic-Thue representation of those native cycles is assumed.
All seven [[research/models_computation/source_arithmetic_tools/mahler/applications|native interfaces]]
keep their separate acquisition, source and endpoint obligations.
