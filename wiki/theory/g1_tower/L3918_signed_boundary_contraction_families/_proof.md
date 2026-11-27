---
name: theory/g1_tower/L3918_signed_boundary_contraction_families/_proof
desc: Explicit one-window and two-window signed-boundary families admit smaller positive sources at their full unequal-clock prices.
tags: []
sources: []
created: 2026-10-28T06:40:07Z
updated: 2026-10-28T06:40:07Z
---

# theory/g1_tower/L3918_signed_boundary_contraction_families/_proof

***

## A paid second-point boundary

The signed first-hit word 1010000 sends M=15 to 1 and has five evens and two odds. Its positive bank is z=32*(n+1)-15. Prepend h=11111110101111, of length 14, odd count 12 and shifted carry C_h=72576. The full shifted source is

```text
U=(2^14*(32Y-14)-72576)/3^12
 =(2^19*Y-301952)/3^12,       Y=n+1.
```

At n=11547 this gives u=11391; direct literal replay of h1010000 reaches 25982, the endpoint of 11 from n. The full price is 2^19/3^12. Increasing n by 4*3^12 and u by 2^21 increases both endpoints by 3^14, preserving both full source residue classes. Their difference is 156+28612R>0. Thus the whole progression has legal words and strict original descent.

Since (n+1)/4=2887+3^12R, the condition

```text
R=(2^(D-2)-2887)*(3^12)^(-1) mod2^(D-1)
```

gives exact depth D for every D>=2.

## A paid bridge through an earlier deep window

Let n=2^D*m-1 and y=(3^D*m-1)/2. The M=30 suffix 01010000 gives bank z=64*(y+1)-30. Its first extra odd has root

```text
r0=(2z-1)/3=64*3^(D-1)*m+1.
```

An inverse E followed by O maps X to (4X-1)/3=1+(4/3)*(X-1). Repeating D-1 times is legal and positive, and yields X=B*m+1 with B=2^(2D+4). Taking k further inverse odds gives

```text
u+1=2^k*(B*m+2)/3^k.
```

The ternary class in the statement makes this integral. The binary class makes m odd and v2(3^D*m+1)=E+1, so the original two depths are D,E. These classes are compatible by the coprime CRT and have infinitely many positive members. Every displayed inverse step is legal, or follows by integer endpoint/source intersection in Z[1/2] and Z[1/3]; all sources remain positive.

The chronological incoming word is 1^k(10)^(D-1)1 01010000. Its length is k+2D+7 and odd count k+D+2; the original length is D+3 and odd count D+2. The price is consequently 2^(D+4)*(2/3)^k=(8/9)^(D+4), with k=2D+8.

The positive offset is paid as well. Strict u<n reduces to

```text
2^D*m*(3^k-2^(k+D+4))>2^(k+1).
```

For D>=1,

```text
3^k-2^(k+D+4)=9^(D+4)-8^(D+4)
             >=8^(D+3)>2^(D+9)=2^(k+1-D).
```

Thus every positive m in the stated class pays the original source, not just the late window start. Positivity of u follows from the positive integer quotient (B*m+2)/3^k. No cofinal occurrence on an independently fixed source follows from selecting these progressions.
