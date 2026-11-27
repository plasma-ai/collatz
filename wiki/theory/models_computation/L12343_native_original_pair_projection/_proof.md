---
name: theory/models_computation/L12343_native_original_pair_projection/_proof
title: "Proof of L12343"
desc: "Complete original-source algebra and price for the stated native interpolation construction."
tags: []
sources: []
created: 2026-10-29T09:50:00Z
updated: 2026-10-29T09:50:00Z
---

# Proof of L12343

Author-recorded proof of the [precise statement](_index.md); no independent
verification tier is asserted.

Fix the complete positive integer prefix, precision m=2d and unit parity order of L12342. Use its ordinary quotient basis Q0,Q1 and weighted norm F_d. Both native coefficient series retain all terms and their time-varying odd denominators.

## Degree-preserving removal, including the saturated endpoint row

Let integer A,B,P, with all degrees below m, satisfy the complete coupled
contact A E_full+B E_normalized-P=0 modX^m. Their degrees need not be
balanced. Its original pair is

```text
alpha=(A+B)(2), beta=P(2),
k=(N alpha+beta)/2^m in Z.                          (Q9)
```

To prove the last integrality, set I=(B E_normalized) mod X^m. Its coefficients are integers because A E_full and P have integer coefficients. The complete endpoint identity gives N B(2)+I(2)=2^m sum_j B_j y_(m-j). The left side is integral and the right sum has odd denominator, so this value belongs to2^m Z. The same reasoning for A and P-I proves the ordinary component belongs to2^m Z. Adding gives the stated k in Z. Assume N alpha+beta is nonzero, so g=gcd(alpha,beta)>0. At a unit parity order, use L12342's ordinary quotient basis Q0,Q1. Then form the ordinary balanced pair alpha Q0+k Q1. Its degree
is at most d and its original pair is exactly (alpha,beta). Clearing
its least odd denominator D changes the pair to D(alpha,beta). If
g=gcd(alpha,beta), its actual original gcd is Dg. Consequently the
primitive original pair, value and its complete valuation are preserved.
Extra even valuation in k is preserved too; no odd-head restriction is
needed for this projection. If the cleared coefficient vector has its own
content h, first dividing by h leaves affine content Dg/h; the combined
refund is still exactly Dg. The operation removes the normalized channel
and any source-zero ambiguity without an unsaturated endpoint-basis step.

The price is explicit rather than free. Set

```text
tau_(N,d)=max(F_d(1,N/2^m)/N, F_d(0,1)/2^m).
W=N(||A||_2+||B||_2)+||P||_2.
```

Homogeneity and the triangle inequality give

```text
F_d(alpha,k)
 <= |alpha| F_d(1,N/2^m)+|beta| F_d(0,1)/2^m
 <= tau_(N,d)*(N|alpha|+|beta|) <= tau_(N,d)*W.        (Q10)
```

Both sides can be divided by the same actual original content g. This
proves the stated degree preservation and price at every unit order.

For an application beyond the claim, a hypothetical divergent positive
ternary source has cofinal unit orders by
[[theory/models_computation/L11172_native_unit_hankel_orders/_index|L11172]].
A subexponential bound on tau at those same affordable orders would preserve a hypothetical
exponential saving. **[GAP Q2]** No such source-conditioned bound, nor a
bound on the needed particular directions, is proved. Cofinal unit
orders alone do not ensure overlap with a separately selected set of
affordable orders; any application must supply that overlap explicitly.

The index-three saturated endpoint fixture is an exact successful test of
the operation. At N=27,m=4,d=2 use

```text
A=42-32X^2,
B=279-135X-3X^2,
I=B E_normalized modX^4=93-14X-16X^2+10X^3,
P=2403+3472X-1776X^2.
```

The normalized component has head B(2)=-3 and value0. Its (B,I) is the
row outside the index-three adjacent integral span exhibited in
[[research/models_computation/native_source_modules/schur|native schur]]. The whole coupled original pair is(-89,2243), value-160,
primitive content1 and exact valuation5. The balanced ordinary projection
has least odd clearing21 and integral polynomials

```text
A'=913-5X-693X^2,
P'=50215+75504X-38530X^2.
```

The original affine gcd is exactly21. After its refund the original pair
is again(-89,2243), with degree2 and the same valuation5. The full paid
polynomial price changes from36188 to455108/21. No unchanged-conductor
claim is being inferred from an uncomputed gcd or a rational basis alone.
