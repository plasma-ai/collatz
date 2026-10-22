---
name: theory/g2_divergence/L807_principal_sum_zero_supply/_proof
title: Proof of automatic principal supply
desc: |
  Pigeonhole supplies one polynomial-height relation. Primitive
  factor height pays all shifts. A hypothetical factor 243X-128
  would create one too many independent sum-zero relations.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# Proof of automatic principal supply

***

Use the notation of the
[[theory/g2_divergence/L807_principal_sum_zero_supply/_index|claim]].
The augmented rank gives dim S0=r. Extend the finite signs arbitrarily
to an infinite sign sequence when applying L806; its factor estimate
uses only the given prefix and the polynomial q.

## One short relation

Put H0=4n^2=(2n)^2 and A=[M;ones]. Every entry of A is a sign.
Each coordinate of A x, for x in {0,...,H0}^n, ranges in an integer
interval of length nH0. There are at most (nH0+1)^(r+1) images.
For r>=2,

```text
(H0+1)^n > H0^n > (2nH0)^(r+1) >= (nH0+1)^(r+1).
```

The middle inequality is H0^r>(2n)^(r+1), since n=2r+1;
with H0=(2n)^2 it follows from 2r>r+1. Two distinct points
therefore have the same image. Their difference is a nonzero
integer vector q in S0 with height at most H0.

## The whole principal space is supplied

The assumed equality makes G a member of S0, so G(1)=0.
Its shifts X^s G, 0<=s<r, give [GF]_j=0 on the union of
the intervals [2r+1-s,3r-s], namely [r+2,3r]. Also G divides
the nonzero q just supplied. All hypotheses of
[[theory/g2_divergence/L806_primitive_factor_first_failure/_index|L806's
primitive-factor bound]] now hold. Hence

```text
W(G)<=2^(r+1)sqrt(n)H0=2^(r+3)n^(5/2).                 (1)
```

The r shifts of G are integral and independent by their distinct
leading degrees. They span S0 by the principal-space hypothesis,
and each has height at most W(G).

For r=16 the inequality 64(2r+1)^5<=2^(2r) reads
2504665152<=4294967296. On increasing r its left-side ratio is
at most (35/33)^5<4, the right-side ratio. Therefore it holds for
every r>=16. Taking square roots in that inequality proves from
(1) that W(G)<=2^(2r).

This argument uses the actual equality of spaces. One short member
of a proper subspace does not imply that all of S0 is principal.

## Excluding the evaluation factor

Suppose G=(243X-128)J in Q[X]. Gauss's lemma makes J integral;
deg J<=r and J(1)=0. The factor-measure argument in
[[theory/g2_divergence/L806_primitive_factor_first_failure/_proof|L806's
proof]] gives M(q)<=sqrt(n)H0, while the nonzero integer cofactor
of q/G has Mahler measure at least one. Since M(243X-128)=243,

```text
W(J)<=2^r M(J)<=2^r sqrt(n)H0/243
     =4*2^r*n^(5/2)/243 < 243^(2r-1).                 (2)
```

For the final strict bound, n<=3^r for r>=1, and
4*2^r*n^(5/2)<=4*54^r<243^(2r).

Write h_j=[JF]_j. The zero interval from the preceding section gives

```text
128 h_j=243 h_(j-1), r+2<=j<=3r.
```

All h_j are integers. Coprimality of128 and243 implies, for an
integer t,

```text
h_(r+1)=128^(2r-1)t,  h_(3r)=243^(2r-1)t.
```

But |h_(3r)|<=W(J), and (2) forces t=0. Thus every h_j on
[r+1,3r] vanishes. Each of J,XJ,...,X^r J now belongs to S0:
its degree is at most2r, its value at1 is zero, and every required
convolution coefficient lies in that zero interval. Their distinct
leading degrees make them r+1 independent nonzero polynomials,
contradicting dim S0=r. This proves the claimed nondivisibility. ∎

**Verification record.** The proof is author-recorded. No basis
height, principal-space occurrence, or future noncancellation was
assumed beyond the claim's explicit hypotheses. The argument does
not compare the real and 2-adic values of a tail series.
