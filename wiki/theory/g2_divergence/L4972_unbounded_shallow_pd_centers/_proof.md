---
name: theory/g2_divergence/L4972_unbounded_shallow_pd_centers/_proof
title: "Unbounded affine centers between shallow pd endpoints - proof"
desc: |
  Ordinary pd-to-pd unit-gap segments of endpoint depths at most three have unbounded centers and fixed-count deposit variation.
tags: []
sources: []
created: 2026-10-27T22:10:00Z
updated: 2026-10-27T22:10:00Z
---

# Unbounded affine centers between shallow pd endpoints - proof

***

This proves [[theory/g2_divergence/L4972_unbounded_shallow_pd_centers/_index|L4972 at its stated scope]].

For the shortcut map T(x)=x/2 on even x and (3x+1)/2 on odd x,
call x pd when 3v2(T^s(x)+1)-2s<=3v2(x+1) for every s>=0.
The endpoint variable below is z=x+1; a unit-gap depth-d block is
f_d(z)=(3^d z+2^d)/2^(d+1), with inverse g_d(z)=(2^(d+1)z-2^d)/3^d.

The new interval construction relies on the individual inverse branches being contractions. An H2 segment may contain depth one, whose inverse is

```text
g_1(z)=(4z-2)/3.
```

A growing total map does not remove this internal expansion. More strongly, the resulting problem occurs on ordinary positive segments whose two endpoints really are pd, with depths at most three.

## Equal-count deposits with unbounded variation

For n>=2 consider the two backward words

```text
w_low = 1^n 3^n,       w_high = 3^n 1^n.
```

Both have J=6n, K=4n and A=2^J/3^K=(64/81)^n<1. Thus their forward maps have multiplier (81/64)^n>1.

Write g_w(z)=A z-B_w. Direct composition gives

```text
B_high-B_low
  = (30/11)((4/3)^n-1)(1-(16/27)^n) -> infinity.   (PD-width)
```

The forward affine center is

```text
h_w=C_w/(3^K-2^J)=B_w/(1-A).
```

In particular h_high tends to infinity. It remains to realize these words with ordinary positive pd endpoints; arbitrary formal or 2-adic words would not suffice.

## Constructing ordinary pd endpoints for every n

Fix either backward word and its positive integer carry C. Put

```text
m=3K+3,
r_m=(2+2^m)*3^(-1) mod 2^(m+1),
y=(2^J r_m-C)*3^(-K) mod 2^(J+m+1),
```

taking the least nonnegative residue, and define

```text
p=(3^K y+C)/2^J.
```

The congruence forces the complete reversed forward word and p=r_m mod 2^(m+1). This word contains a depth-three block, so y cannot be the fixed depth-one anchor 2; its first actual depth is one or three, excluding 0,1,3 as well. Hence y>=4. Its positive forward orbit through the prescribed word stays positive, has exactly those depths, and ends at p>y.

At p, v2(p)=1 and v2(3p-2)=m. Write

```text
t=(3p-2)/2^m,
```

a positive odd integer. The x-coordinate p-1 therefore takes one odd shortcut step followed by m-1 even steps to t.

For every unit-gap word,

```text
C/2^J = (1/2) sum_(proper backward prefixes) 3^(K_prefix)/2^(J_prefix)
      < 3^K/4.
```

Also y<2^(J+m+1). It follows that t+1<=8*3^K, and therefore

```text
(t+1)^3 <= 2^9 27^K < 2^9 64^K = 2^(2m+3).     (PD-tail)
```

Before time m after p-1, all the depths except the initial one are zero. After time m, the universal ternary bound
z_(m+u)<=(3/2)^u(t+1) gives

```text
2^(3d_(m+u)-2(m+u))
   <= (t+1)^3 2^(-2m)(27/32)^u <= 8.
```

Thus p-1 is pd with depth one for its entire future, without any convergence premise.

The source y-1 is pd as well. If its forward word starts with depth three, all internal depths are at most its initial depth three. If it starts with n depth-one blocks, the first possible depth three is at shortcut time 2n>=4, when 3*3-2*(2n)<=3. All remaining internal depths are at most three. After the segment ends, the pd inequality at p-1, shifted by the positive segment length, proves the source inequality. The source depth is one or three.

This proves that for every n>=2 both equal-count words have ordinary positive realizations with pd endpoints of depths <=3. Formula (PD-width) is therefore an actual bounded-pd-depth counterexample to a uniform word-order interval width. Likewise there is no finite C(3) such that every growing pd-to-pd unit-gap segment with endpoint depths <=3 has h<=C(3).

## Scope, ordinary witness and controls

For n=2 the high backward word3311 has J=12,K=8,C=15710 and
ordinary endpoints y=973964079970, p=1560102131030. Both y-1 and p-1
are pd of depth one. Its affine center is3142/493, m=27 and t=34871.
The finite evidence replays both orders at n=2,3,4,8,16,32 and also checks
both endpoints with the complete finite pd horizon of L4954.

The source changes with n. No infinite H2 orbit or counterexample to L528
is constructed. A bound depending on the source, word or excursion lies
outside this counterexample and still needs a fixed-source consumer.
The proof uses positivity and the ternary tail factor27/32<1. For5x+1 that
factor becomes125/32>1, so this pd certificate is unavailable. No assertion
excluding a3x-1 positive cycle follows from these positive3x+1 examples.


**Verification record.** The argument is author-recorded; the shared finite evidence checks the declared instances. No independent assessment is claimed.
