---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/remainder_coupling/construction
title: Complete modular remainder reconstruction
desc: |
  The canonical old connection gives a same-prime invertible pivot and a
  complete integral parameter lattice. Low score also gives logarithmically
  many legal remainder coordinates. Neither conclusion pays their height.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# Complete modular remainder reconstruction

***

This is an elementary author argument by Plasma AI for the
[original-coordinate target](_index.md). All statements below use the
actual jump, rather than a proposed rational lift of a modular recurrence.

## The old connection and the jump convention

Fix p in {5,23}. Let the first n terms of g have minimal recurrence
order l, and suppose the order increases when g_n is appended. Put

```text
r=ceil((n+1)/2), N=n+2, s=2r+1-N in {0,1}.
```

An order-l normalized connection C=1+sum_(j=1)^l c_j X^j satisfies
sum c_j g_(k-j)=0 for l<=k<n. Its order includes a possible initial
transient; deg C need not equal l.

First, 2l<=n. Inconsistency on appending the equation k=n supplies a
row relation mu on indices l,...,n, normalized by mu_n=1, with

```text
sum_(k=l)^n mu_k g_(k-j)=0,       1<=j<=l.
```

It is normalized in this way because a relation with zero last coefficient
could not witness inconsistency of the formerly consistent system.
Reversing the coefficients gives an order n-l connection on indices
n-l,...,n-1. If 2l>n, this is an order below l, a contradiction.
Consequently l<=r-1.

Let D_g=sum g_k X^k and P=(C D_g) mod X^n over F_p. Then
deg P<l, gcd(C,P)=1, and max(deg C,deg P+1)=l. A common factor has
nonzero constant term, so dividing it out would lower the order; a smaller
displayed maximum would do the same. The case l=0 has C=1,P=0.

For another normalized minimal pair E,J, the polynomial CJ-EP has
degree at most 2l-1<n and vanishes modulo X^n. It is zero. Coprimality
then gives E=CH,J=PH. The maximum-degree identity forces H constant,
and normalization forces H=1. Thus the old C is unique. Since the
order jumps, its discrepancy at index n is nonzero. A normalized
connection of order h for the appended prefix gives a cross polynomial
of degree at most l+h-1 with a nonzero degree-n coefficient. Hence
h>=n+1-l. These observations also certify the conventions used in the
exact finite checks.

Lift C coefficientwise to centered integer residues at this same p, and set

```text
G=(1-X)C, e=deg G, d=2r-e, b_j=[GF]_j, W=sum |[G]_j|.
```

Then G(0)=1, G(1)=0, 1<=e<=l+1<=r, and

```text
W<=2+(p-1)(e-1)<=2+(p-1)l.
b_j=0 mod p for l+2<=j<N,       b_N!=0 mod p.
```

The first W bound uses the actual degree of C. Prefix coefficients b_j
are modular errors and need not vanish over the integers.

## Pivot and same-prime ranks

The pivot positions of V are J={s,...,s+r-1}. They are legal because
d>=r. The images of X^(s+j)G in the original sign matrix form

```text
T[i,j]=b_(N+i-j),                  0<=i,j<r.
```

Above the diagonal the index lies between N-r+1 and N-1, inside the
modular zero interval; N-r+1>=l+2 follows from the two possible
values of n. The diagonal is b_N. Thus det T is prime to p.
All these polynomials have sum zero. Their images span F_p^r, so M_r
has rank r, and an equation ones=u M_r would give 0=u T and then
ones=0. The augmented rank is r+1 at this same prime and level.

## The complete integral chart

Fix 0<=m<e and write

```text
Q=R-GV,              deg R<=m, deg V<=d.
```

Retain every coefficient w of V outside J; there are r-e+1 of them.
Let B be their images under multiplication by G followed by M_r.
Then MQ=0 is exactly

```text
v_J=T^(-1)(MR-Bw)=A z/D,
z=([R]_0,...,[R]_m,w),           k=m+r-e+2,
Gamma_m={z in Z^k : A z=0 mod D}.
```

Here A is integral and D>0 is prime to p, for instance a common
denominator dividing |det T|. Each Gamma_m point gives integral V and
Q. Conversely every integral pair (R,V) with these degrees and MQ=0
gives exactly one such point. This is completeness for the integral chart;
no endpoint or nonpivot variable has been removed.

The map to Q is injective over Q: if R=GV and deg R<e, then R=V=0.
Since D Z^k is contained in Gamma_m, its image has rank k. For m=e-1
this is r+1, the full rational nullity of M_r. The original character and
height satisfy

```text
Q(1)=R(1),                 H(Q)<=H(R)+W H(V).
```

In particular R=D,w=0 gives an integer escaping vector, of as yet unpaid
height. Primitive normalization preserves its escape because its content
divides its sum and is therefore prime to p.

At m=0 the image is saturated in its rational subspace. The constant
remainder of an integer Q is Q(1), hence integral, and division by the
primitive polynomial G gives integral V by Gauss's lemma. At m>0 this
reason alone does not give saturation. A unit leading coefficient of G
does give it, by integral polynomial division. Rational fullness at m=e-1
does not require saturation of a short displayed family.

For executable completeness, start with a column basis U for the already
imposed congruences. On the next row c, reduce cU modulo D to v.
A unimodular column operation sends v to (g,0,...,0), where g is the
gcd of its entries. The new condition is exactly D|g x_1. Multiplying
that first basis column by D/gcd(D,g) therefore intersects with the
entire new congruence kernel. Induction, with checked unimodular Hermite
changes, proves completeness. Checking final congruences without these
index-preserving steps would prove only inclusion.

## Low score supplies logarithmically many remainder coordinates

For r>=4 and E_r<r/10, one has

```text
2^e>r/2,                       e>=floor(log_2 r).       (1)
```

Suppose instead K=2^e<=r/2. The order-e recurrence for a modulo p
holds for l+2<=j<=n+1. Consider states of e consecutive signs beginning
at t_0=l+2-e. There are n-l transitions available, at least r-1, so
the first K+1 states exist. Only K sign states are possible. Two agree,
beginning at i and i+q with 1<=q<=K and i+q<=t_0+K.

The recurrence determines each next entry. Equality propagates to the
end of the recurrence interval. Signs are distinct modulo p, so the
agreement is literal and has length R=n+2-q-i. Its whole comparison
lies in [1,n+1], hence in [1,3r]. Using beta<1 gives

```text
E_r>=7R-beta(i+q)
   >7(n-l+e-K)-(l+2-e+K)
    =7n-8l-2+8e-8K
   >=6r-8+8e-8K
   >=2r+8(e-1)>=2r.
```

This contradicts E_r<r/10 and proves (1). The argument counts only
states actually in the sign window; it assumes no infinite integer
recurrence or exact rational prefix lift.

For a positive construction one may explicitly restrict Gamma_m by keeping
one chosen nonpivot coefficient and setting the other nonpivot coefficients
to zero. Call this smaller family Lambda_m^a. Its rational dimension is
m+2, since it contains the D-scaled coordinate frame. It is not the
complete Gamma_m unless there was only one nonpivot coefficient. All its
members still have the original kernel and character identities above.
Thus (1) makes at least floor(log_2 r)-1 successive extensions of this
rank-two starting family legal. This is a supply of coordinates, not a
claim that their integral extensions are cheap.

## An initial bound with its full cost

Every entry of T has absolute value at most W. Cramer's formula with
D=|det T| gives an integral frame for Lambda_m^a of original height at most

```text
C_r=(1+W)(sqrt(r) W)^r.                              (2)
```

For a remainder column, the replacement column consists of signs, so its
determinant is bounded by r^(r/2) W^(r-1). For the retained nonpivot
column, both the replacement determinant and D are at most
r^(r/2) W^r. Reconstructing Q=R-GV proves (2), including the free
coefficient. No determinant root is used as a height bound.

At m=0, multiply the remainder frame vector by p and leave the other
vector alone. Both now have zero character and span the starting real
plane, which contains the original escaping seed. Their original
Gram--Schmidt trace is at most

```text
T_0 <= (p^2+1)(2r+1)(1+W)^2 (r W^2)^r.              (3)
```

The [simultaneous contraction calculation](reduction.md) states exactly
what would be needed to reduce this r log r initial cost. Neither (1),
completeness, nor (3) proves that contraction.

**Verification record.** Complete elementary author arguments for the
displayed chart, coordinate supply and conditional bounds. The
[evidence](evidence/_index.md) checks the finite conventions and retained
controls; the unbounded degree argument is a proof, not an experimental
inference.
