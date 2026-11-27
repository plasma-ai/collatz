---
name: theory/g1_tower/L3783_rational_center_boundary_height/_proof
desc: Dyadic valuation forces a sharp cost at the two rational boundaries and identifies the surviving defect.
tags: []
sources: []
created: 2026-10-27T15:30:00Z
updated: 2026-10-27T15:40:20Z
---

# theory/g1_tower/L3783_rational_center_boundary_height/_proof

Write q_0=u/v in lowest terms with v>0, and put
s=v2(M+q_0). The nonzero integer Mv+u satisfies

```text
|Mv+u| <= (M+1)H(q_0),
s=v2(Mv+u)-v2(v) <= log_2((M+1)H(q_0)).             (1)
```

Suppose first that the transport is exact. If K<=s, (1) already gives
the asserted bound because H(q_1)>=1. If K>s, exact transport gives
v2(m+q_1)=s-K<0. Subtracting the integer m preserves this negative
valuation. The reduced denominator of q_1 is therefore divisible by
2^(K-s), and

```text
H(q_1)>=2^(K-s),
(M+1)H(q_0)H(q_1)>=2^s 2^(K-s)=2^K.
```

For the sharpness family, q_1 has numerator 3^k-2^(2k-1), which is odd
and has absolute value at most 2^(2k-1). Thus its reduced denominator
and height are 2^(2k-1). Both centered endpoints are positive and
2^(2k)(1+q_1)=2*3^k. Hence equality holds for every k>=1.

Now suppose the height inequality is strict and a defect R is allowed.
Since m is an integer, v2(m+q_1)>=-h(q_1), with the convention that
the valuation of zero is infinite. Thus

```text
v2(2^K(m+q_1)) >= K-h(q_1)
 > h(q_0)+log_2(M+1) >= s.
```

The other transported term 3^D(M+q_0) has valuation s. Subtracting terms
of unequal valuations gives R nonzero and v2(R)=s. This proves the
defect clause. If M+q_0=0 instead, taking q_1=-m makes both transported
coordinates zero; no valuation argument excludes that root.

## Scope and controls

The proof uses an ordinary integer m when it passes from a negative
valuation of m+q_1 to the denominator of q_1. It does not use a positive
Collatz toll, and holds with any odd multiplier in place of 3^D. It
therefore supplies no distinction between 3x+1 and the signed or
multiplier-five controls. That distinction must enter a subsequent
word-dependent estimate. The positive 1-cycle realizes equality rather
than contradicting the claim.
