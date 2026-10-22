---
name: theory/g2_divergence/L808_short_sum_zero_image_separation/_proof
title: Proof of short-selector and sum-zero separation
desc: |
  A last-symbol change leaves two integral quotient parameters.
  Their complete congruence lattice has a short basis, although
  its sum-zero line has a large first constant coefficient.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# Proof of short-selector and sum-zero separation

***

All finite arithmetic below is reconstructed by
[evidence/main.py](evidence/main.py) from the literal signs and the
retained parameter pairs. It checks integer equations, not an
approximate reduced basis. The bridges to the entire lattices are
proved here.

## The modified window

Let r=8191 and e=r+1=8192. Write F_old for the original L803
prefix, and F=F_old+delta X^(3r) for the modified prefix. Here
delta=2. The sparse polynomial G in the statement has degree e,
G(0)=1, leading coefficient -1, G(1)=0 and height1. Put

```text
H=(G F_old)_[0,e].
```

The checked identities are

```text
G F_old=H mod X^(3r+1), gcd_Q[X](G,H)=1, H(1)=558.       (1)
```

The actual jump concerns differences only through a_(2r), which
are unchanged. Thus L803's jump at16380 from8190 to8191 persists.
The same verified polynomial module bases certify the needed ranks,
and the jump-level argument supplies fullness and nontrapping on
the full modified window. The evidence reconstructs those bases.

The complete modified signed scan has150968519 maximal runs,
longest length47, and maximum numerator1750R-231(i+k) equal
to14630 at(8,12,11,-1). Since243^250>2^1981,
log_2(243/128)>231/250. Hence E_r<14630/250<r/10.

## Two parameters describe every integer kernel vector

For Q of degree at most2r, let k=Q(0). If Q belongs to the
modified kernel, choose P=(QF_old)_[0,2r]. The original product
has zero coefficients on[2r+1,3r-1] and coefficient -delta k
at3r. Multiplying by G and using (1), with G(0)=1, gives

```text
QH-PG=X^(3r)(-delta k+bX)                               (2)
```

for an integer b. The degree is at most3r+1, so no other high
coefficient is omitted. Conversely (2), with deg P<=2r and
Q(0)=k, gives all the modified kernel equations by division by
G as a formal series. Also evaluation at1 yields

```text
558 Q(1)=b-delta k.                                    (3)
```

Let U be the degree-below-e representative of X^(3r)H^(-1)
modulo G, and let V=XU modulo G. Write U=u/d and V=v/d with
integer coefficient vectors u,v and d>0, chosen so that
gcd(d,u_0,...,u_(e-1))=1. Multiplication by X is integral and
invertible modulo G because both its end coefficients are units.
Thus this common denominator convention is legitimate.

The remainder of Q modulo G is forced by (2) to be

```text
W(k,b)=-delta k U+bV.                                  (4)
```

When (4) is integral, the polynomial

```text
Q(k,b)=W(k,b)+(k-W(k,b)(0))G                            (5)
```

is integral, has constant coefficient k, degree at most e, and
satisfies (2): the difference in (2) is divisible by G, and its
quotient has degree at most2r. It therefore belongs to the actual
modified kernel.

Every integer kernel vector is uniquely (5) plus XG S for an
integer S of degree at most r-2. Indeed division by the unit-leading
G is integral, fixes the remainder (4), and fixes the quotient's
constant coefficient by Q(0)=k. This proves an integral, not just
rational, reduction to the parameter lattice

```text
L={(k,b) in Z^2: -delta k u_j+b v_j=0 mod d for all j}. (6)
```

## The complete congruence lattice and the short lift

Use Bezout coefficients of d and the u_j to obtain an integer
linear functional whose value on u is1 modulo d. Let tau be its
value on v modulo d. Applying it to (6), and then subtracting
tau u_j from v_j, proves the exact equivalent conditions

```text
delta k=tau b mod d,  m divides b,
m=d/gcd(d,v_0-tau u_0,...,v_(e-1)-tau u_(e-1)).         (7)
```

The second equivalence is the elementary intersection of the
conditions d divides b(v_j-tau u_j). Define

```text
g=gcd(|delta|,d), s=g/gcd(g,tau m), b0=ms, d0=d/g,
k0=(tau b0/g)*(delta/g)^(-1) mod d0.                    (8)
```

The quotient tau b0/g is integral, and delta/g is a unit modulo
d0. Formula(7) has the exact integral basis

```text
(d0,0), (k0,b0).                                      (9)
```

This calculation pays all integral-lattice conditions. An unbounded
Bezout coordinate change is not used as a height estimate.

For this input, the recomputed d has41024bits, m=30, g=2,
s=1, and the parameter index d0 b0 has41028bits. The two retained
parameter pairs belong to (6), and the absolute determinant of
their two-by-two matrix is exactly d0 b0. They therefore form
an integral basis of the entire lattice (6). No choice made by a
lattice-reduction implementation is trusted as a certificate.

Apply (5) to both pairs. Every coefficient of each remainder is
checked integral, and every one of the r original kernel equations
is checked after the lift. Both polynomials have20514-bit height;
their sums modulo23 are respectively7 and21. Since20514<3r,
each fits below2^(3r). Together with XG,...,X^(r-1)G they form
an integral basis of the whole kernel by the unique decomposition
following (6). The latter directions have height1.

## The entire short sum-zero family misses a direction

By (3), a kernel vector is sum-zero exactly when b=delta k.
Put

```text
T=delta(V-U)=-delta X^(3r)(1-X)H^(-1) mod G.
```

Let D be its least common positive denominator. Then (4) is
integral on this line precisely when D divides k. The particular
integer polynomial

```text
Q*=DT+(D-DT(0))G                                      (10)
```

has constant coefficient D and belongs to S0. Thus the full
sum-zero integer lattice is

```text
S0 intersect Z[X]=Z Q* + XG Z[X]_(degree<=r-2).          (11)
```

The evidence recomputes D, matches its retained exact integer,
and verifies41016bits and D>2^(5r). It also checks every original
kernel equation of (10). Consequently any sum-zero relation of
height at most2^(5r) has k=0 and lies in the second summand of
(11). The r-1 height-one shifts in that summand already lie in
the box, so its rational span is exactly the stated space. A
full rational spanning family of S0 must contain k!=0 and
therefore has a member of height at least D.

This whole S0 is nonprincipal. The polynomial G is squarefree;
its factors1-X^8144,1+X^16,1+X^32 have disjoint roots, and
its root at1 is simple. Coprimality in (1) and the defining
congruence for T give gcd(G,T)=1-X up to a nonzero scalar.
Also Q*(0)=D!=0. Hence the gcd of the entire space (11) is
1-X. If S0=K Q[X]_(degree<=r-1), that gcd would be K up to
scalar, so all its degrees would be at most r. But (11) contains
X^(r-1)G of degree2r, a contradiction.

## Every divided short image is proportional

Write C=G/(1-X). The recurrence in (1) makes [C F_old]_j
constant on[r+1,3r], with value H(1)=558. Also C(1)=32576.
For any q=XG S in the box, deg S<=r-2, so its integral quotient
p=q/(1-X)=XC S has

```text
[pF]_(2r)=558 S(1),  p(1)=32576 S(1).                  (12)
```

The change at3r cannot affect the coefficient at2r. The same
calculation or the original q equations gives Mp equal to the
constant vector in (12). As558!=0, any exact linear combination
of these divided polynomials that cancels their M image also
cancels evaluation at1. In particular no normalization of the
two-image construction on the entire box can escape modulo23,
or even have nonzero rational evaluation. The direct polynomials
from (5) do escape, completing the claimed separation. ∎

**Verification record.** The finite algebra and complete arithmetic
checks are author-recorded. The result concerns one modified literal
window. It proves neither eventual failure of short-space supply
nor occurrence of a paid direct lift at unbounded levels of every
remaining source.
