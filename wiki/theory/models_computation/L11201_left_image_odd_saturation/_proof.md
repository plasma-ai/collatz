---
name: theory/models_computation/L11201_left_image_odd_saturation/_proof
title: "Proof: Odd saturation of the complete left correction"
desc: "Explicit lifts refund every odd image factor, and the left corrected image has the exact binary source congruence lattice."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Proof: Odd saturation of the complete left correction

***

Write C(k)=binom(k,2). The source and the full pair are exactly those of
[[theory/models_computation/L11198_paired_quadratic_conductor/_index|L11198]];
no component or head is removed.

## An explicit odd-saturation lift

First let an arbitrary full-rank integer lattice have row HNF
B=((a,b),(0,c)), with a odd and c>0. Put kappa=v2(ac)=v2(c) and
rho=b*a^(-1) mod 2^kappa. The coordinates of an integer (x,y) in B are

```text
x/a, (ay-bx)/(ac).
```

Both have odd denominator if and only if y-rho*x=0 mod 2^kappa.
Their denominator lcm d is then positive odd and divides the odd part
of ac. Thus

```text
Lambda^(odd)=Z(1,rho)+Z(0,2^kappa).
```

For the corrected image in the statement, an integer expression of
d(x,y) in the normalized generators (D/g)C(v_i) lifts to an explicit
rational corrected vector with complete pair (g/D)d(x,y). Multiply
that vector by D/g; its pair is exactly d(x,y). Clearing its entire
vector denominator and dividing its vector content multiplies this
pair by one nonzero rational scalar. Clearing and dividing the entire
pair afterwards gives prim(x,y), up to sign. The odd multiplier is
present in the evaluated pair and is refunded by that pair's measured
gcd. No bound for the resulting vector norm is asserted.

For an arbitrary center rho the source precision is only
sigma=min(kappa,v2(xi+rho)). A primitive pair obtained from x has
valuation at least sigma-v2(gcd(x_1,x_2)). The equality sigma=kappa
needs the additional source calculation below.

## The left correction is an isomorphism at 2

The entries of E and A have the same binary costs

```text
40tj+87(J+t+j)+epsilon_(J+t+j).
```

The bilinear mixed difference on positive row and column gaps u,v is
40uv, larger than the absolute bit-error bound 2. Hence reversing
assignments uniquely minimize every minor. The leftmost n columns
minimize maximal minors, and both left Cramer kernels have integral
pivot coordinates at 2. Each free coordinate j>=n can be any element
of Z_2. The correction Pi preserves those free coordinates, so it
identifies ker_Z2(E) with ker_Z2(A). The rational E-kernel intersected
with Z^(d+1) is saturated; tensoring it with Z_2 gives this local
kernel. This establishes local equality only.

## The complete source-pair index

For the full matrix's local Cramer basis w^(j), n<=j<=d, the proof
of L11198 gives

```text
v2(U'(w^(j)))=-40[C(j)+Jj],
v2((SU'-V')(w^(j)))
  =nu'+87(j-n)+epsilon_(J+j)-epsilon_(J+n).
```

The free term uniquely minimizes U'. At the sole equal-weight boundary
J=0,n=j=1 the pivot coefficient has positive valuation, so the formula
still holds. Tail valuations increase strictly with j; U'-valuations
decrease strictly for j>=1. Therefore the determinant on w^(n),w^(d)
has a unique smallest product, of valuation nu'-D2', where
D2'=40[C(d)+Jd]. No other two Cramer rows have a smaller determinant
valuation.

Replacing the tail coordinate by 35U'+cV' multiplies image determinants
by a factor of valuation 11, since

```text
35U'+cV'=-xi*(27U')-c*(SU'-V'),  v2(c)=11.
```

Clearing by 2^D2' adds 2D2' to determinant valuations and leaves a unit
in the first projection. Thus the local index is 2^kappa with
kappa=D2'+nu'+11, and there is no common binary content. The global
normalization D/g differs from this local clearing by a 2-adic unit.
Every normalized pair lies in the congruence a*xi+b=0 mod 2^kappa.
That congruence lattice has the same index and a unit first projection;
hence equality holds over Z_2. The explicit HNF calculation above
identifies its integer intersection with Lambda^(odd), proving the claim.

All statements concern the same xi. Under a hypothetical xi=M in the
positive ordinary integers, a primitive source pair can be tested at that
one M only after its original height and nonvanishing guard are paid.
The equality alone supplies no such height estimate. Rational originals
can have the same local lattice form, so it excludes no control cycle.
