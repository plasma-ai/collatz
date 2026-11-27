---
name: theory/g1_tower/L3430_primitive_coset_rational_obstruction/_proof
desc: |
  Cut products and a near-reverse term determine the dyadic module;
  small character moments force bounded-height rational reconstruction.
tags: []
sources: []
created: 2026-10-26T13:10:00Z
updated: 2026-10-26T13:10:00Z
---

# theory/g1_tower/L3430_primitive_coset_rational_obstruction/_proof

***

Write B_j=sum_(h=1..j)b_h, so T_j=2j^2+8j+B_j. Every increment of B
is zero or one. All valuations below are dyadic, with v2(0)=infinity.
The common variable throughout is the original bank X.

## The cut module

Fix n>=3. For an unmarked count m put

```
g_0=0,
g_m=mT_(m-1)+nm(n-m)/2       (1<=m<=n),
V=g_n=nT_(n-1).
```

The g_m are integers. They increase with m. Indeed, for 1<=m<n,

```
g_(m+1)-g_m
 = (m+1)T_m-mT_(m-1)+n(n-2m-1)/2,
(m+1)T_m-mT_(m-1) >= 6m^2+14m.
```

If 2m+1<=n, both terms in the first line are nonnegative and the
first is positive. Otherwise m>=n/2 and the positive quadratic term
exceeds n(n-1)/2, which bounds the negative term. Also g_1=n(n-1)/2>0.

Put Y=X-rho and write L_j(rho+Y)=a_jY+c_j. Here a_j is odd and
v2(c_j)=T_j. A cut at l reverses the first l rows and columns and
also reverses their complements. Its polynomial is

```
Q_l=2^(nl(n-l)/2) L_(l-1)^l L_(n+l-1)^(n-l),    1<=l<n.
```

Consider its coefficient of Y^(n-m). Before the dyadic scalar, its
unique least valuation at m=l chooses all l low-index constants and
none of the high-index constants. That coefficient has valuation g_l.
For m<l, every summand has valuation at least
nl(n-l)/2+mT_(l-1). Its excess over g_m is at least

```
(l-m)[n(n-l-m)/2+m(2(l+m)+4)] > 0.                 (1)
```

To see positivity, put h=l+m. If h<=n it is immediate. If h>n and
2m>=n/2, the bracket is positive. In the remaining case its minimum
over h<=n+m is at h=n+m, where it equals
3nm/2+2m^2+4m>0. The bound on T_(l-1)-T_(m-1) used in (1) follows
from the polynomial part of T and the monotonicity of B.

For m>l, let delta=m-l. Every summand has valuation at least
nl(n-l)/2+lT_(l-1)+delta T_(n+l-1). The contribution of B to the
excess over g_m is at least -l delta. Expanding the quadratic and
linear parts of T gives the following positive lower bound for the
total excess:

```
delta[(n-m)(3n/2+2m+4l+4)+nl/2+2ml-l] > 0.        (2)
```

Thus, after dividing column n-m by 2^g_m, the row Q_l has its only
odd entry in column m=l. Its leading endpoint has valuation
nl(n-l)/2>=3. Formula (2) at m=n shows that its normalized constant
endpoint is also divisible by four.

The reverse polynomial is Q_*=L_(n-1)^n. Its normalized endpoints
are odd. Every middle coefficient has valuation excess at least

```
m(n-m)[3n/2+2m+4]       (1<=m<n),                 (3)
```

so these entries vanish modulo four. For (3), use
T_(n-1)-T_(m-1)>=(n-m)(2(n+m)+4); any binomial coefficient adds
only nonnegative valuation.

The near-reverse permutation exchanges the images of rows zero and
one in the reverse permutation. Its polynomial is

```
Q_+=2 L_(n-2) L_n L_(n-1)^(n-2).
```

Its leading coefficient is two modulo four. Its constant valuation
exceeds V by 1+T_(n-2)+T_n-2T_(n-1)>=4, since the second difference
of T is at least three. For 1<=m<=n-2, the lower bound
1+mT_(n-2)-g_m for its middle valuation excess is at least two:
put delta=n-m>=2 and use

```
T_(n-2)-T_(m-1) >= (delta-1)(2(n+m)+2)
                         >= delta(n+m+1).
```

For m=n-1, omit the high-index constant to obtain the sharper excess

```
1+(n-2)(T_(n-1)-T_(n-2))-n(n-1)/2 >= 2.
```

The inequality follows from T_(n-1)-T_(n-2)>=4n+2 and n>=3.
Hence every other normalized entry of Q_+ vanishes modulo four.

Order the normalized columns by m=0,...,n. Every row satisfies equality
of its endpoint entries modulo two. The normalized matrix has determinant
two modulo four: expand using Q_+'s first entry, then Q_*'s last entry,
and the cut rows leave an odd matrix modulo two. Its determinant valuation
is exactly one. Therefore its Z_2 row module equals the full index-two
endpoint parity kernel. Translation by rho has unit triangular matrix
over Z_2. Undoing the column divisions proves

```
D_n tensor Z_2 = {
  sum q_k (X-rho)^k:
  q_(n-m) in 2^g_m Z_2 for all m,
  q_0/2^V = q_n modulo 2
}.
```

This also proves full rank and dyadic determinant exponent
1+sum_m g_m. There is no assertion about the odd determinant factors.

## Primitive certificates and odd saturation

For any full-rank lattice D in Z^d, write its index as 2^A O with O
odd. Its odd saturation is

```
S={x in Z^d: hx in D for some positive odd h}
 =D+2^A Z^d,              [Z^d:S]=2^A.             (4)
```

In the finite quotient Z^d/D, the image of multiplication by 2^A is
exactly its odd-primary part, which is the subgroup killed by odd
integers. This proves (4). Odd division preserves any common dyadic
value bound. Since S has power-of-two index, its reduction modulo three
is all F_3^d, so every evaluation character used below is nonzero.

Suppose Q in D has full content 2^a h with h odd, and primitive part P.
Then F=Q/h belongs to S, its content is 2^a, and F and P have identical
root sets modulo three. Moreover

```
V-a-log2||P|| = V-log2||F||.                       (5)
```

Conversely any F in S has an odd multiple in D. Removing content gives
at least the margin on the right of (5). A shortest vector of S outside
one evaluation kernel cannot have a nontrivial odd content: dividing by
it preserves both membership and escape and decreases the norm. Thus
optimization of primitive margins in D is exactly optimization of raw
norms outside the corresponding kernel in S. This is true for either
coefficient norm used here.

## Elementary character transference

Let L be a full-rank integral lattice in R^d and chi:L->F_3 a nonzero
homomorphism. Put C=min{||x||_2:chi(x)!=0}. There is a vector u
representing chi/3 modulo L* with

```
||u||_2 <= sqrt(d) 2^((d-2)/2)/C.                  (6)
```

Here is an elementary construction. Choose a size-reduced basis b_i,
indexed from zero, whose Gram-Schmidt squared lengths B_i satisfy
B_i>=B_(i-1)/2. Such a basis is obtained by the delta=3/4 reduction
algorithm: size reductions put the Gram-Schmidt coefficients in
[-1/2,1/2], and any swap failing its Lovasz inequality decreases the
positive-integer product of squared prefix volumes by a factor less
than 3/4. The squared prefix volumes are positive integers because
the lattice is integral. Thus only finitely many swaps occur, and the
stated properties hold on termination.

Let s be the first row on which chi is nonzero. Size reduction gives
||b_s||^2<=2^s B_s, and ||b_s||>=C. For every i>=s, it follows that
B_i>=2^(-(d-1))C^2. Let c_i=0 before s. In increasing order thereafter,
choose c_i in [-1/2,1/2] so that

```
c_i+sum_(j<i) mu_(ij)c_j = chi(b_i)/3 modulo Z.
```

Then u=sum_i c_i b_i*/B_i represents the desired character. Its norm
squared is sum_i c_i^2/B_i, which is at most d2^(d-2)/C^2. This loose
bound proves (6), without an analytic transference theorem.

## Small dual moments are geometric

Return to S_n, the odd saturation of D_n. Set

```
E=V+1,       F=g_(n-1),       A_n=sqrt(n+1)2^((n-1)/2).
```

The module description shows that 2^E X^j belongs to S_n tensor Z_2
for 0<=j<=n. It also shows that 2^F(X-rho)X^j belongs for 0<=j<n:
its constant Taylor coefficient is zero, all other required weights are
at most F, and its top coefficient is even. Since S_n has only dyadic
index, every w in its Euclidean dual has dyadic rational coordinates,
and these inclusions imply

```
v2(w_i)>=-E,
v2(w_(i+1)-rho w_i)>=-F.                          (7)
```

For a fixed r, assume (V-log2 C_(n,r))/n<=B, with B>=0. Formula (6)
gives u in (1,r,...,r^n)/3+S_n* such that

```
||u||_2 <= A_n 2^(-V+nB).
```

The vector w=3u belongs to S_n*. Each minor
w_i w_(j+1)-w_(i+1)w_j has dyadic valuation at least -E-F by (7),
because the terms involving rho cancel. It is a dyadic rational,
so if nonzero its absolute value is at least 2^(-E-F). Its absolute
value is also at most 18||u||_2^2.

The decisive gap is quadratic:

```
2V-E-F=V-g_(n-1)-1
 = (11/2)n^2+(5/2)n-9+B_(n-2)+n b_(n-1).
```

Thus, for a fixed B and all sufficiently large n, every minor must
vanish. Put z=2^E w. This is an integer vector. The character condition
gives

```
z_i=2^E r^i modulo 3,
```

so z_0 is nonzero. Vanishing of the two-by-two minors gives a reduced
rational ratio a/b, b>0. Integrality at coordinate n forces b^n to
divide z_0, hence for a nonzero integer t,

```
z_i=t a^i b^(n-i),
|t| max(|a|,b)^n <= 3 A_n 2^(1+nB).              (8)
```

The case a=0 is allowed. Since (3 A_n 2)^(1/n) is bounded for n>=3,
the height max(|a|,b) is bounded in terms of B alone. The congruence
of z implies that t and b are prime to three and that a/b=r modulo
three.

Equation (7) at i=0 also gives

```
v2(t b^(n-1)(a-b rho)) >= E-F.                    (9)
```

If b were even, a-b rho would be odd. The left side of (9) would then
be at most log2(|t|max(|a|,b)^n)=O_B(n), whereas E-F grows
quadratically. Thus b is odd for all sufficiently large n in this
argument. Consequently (9) implies

```
v2(rho-a/b) >= E-F-log2|t| -> infinity.
```

If the margin is bounded above by B along an unbounded sequence of n,
one of the finitely many rationals of bounded height recurs infinitely.
The increasing approximation precision proves that it equals rho in Q_2.
It has denominator prime to six and reduces to r. Taking the
contrapositive proves the asserted limit to infinity whenever that
exception is absent.

## The rational exception and residue-covering families

Suppose rho=a/b in lowest terms, b>0, gcd(b,6)=1, and rho=r modulo
three. For Q in S_n outside the r-kernel, b^n Q(a/b) is a nonzero
integer divisible by 2^V. With H=max(|a|,b), Cauchy-Schwarz gives

```
2^V <= sqrt(n+1)H^n ||Q||_2,
(V-log2 C_(n,r))/n <= log2 H+log2(n+1)/(2n).       (10)
```

This proves the converse. For comparison, if a rational rho has
denominator divisible by three, or reduces to a different finite r,
the polynomial 2(bX-a)^n is in the parity module and escapes r.
Its ordinary coefficient norm is 2(|a|+b)^n, consistent with the
unbounded margin conclusion. Positive integer banks are included
among the exceptions in (10), as required by the integer norm bound.

Finally ||Q||_2<=||Q||_1<=sqrt(n+1)||Q||_2. The difference between the
two normalized margins tends to zero. By (5), choosing a shortest
escaping vector for each of the three residues produces the required
primitive family in D_n exactly when there is no rational exception.
There are only three residues, so their pointwise limits give the
common limit. A matching rational exception bounds one of the three
margins at every order and precludes even a cofinal unbounded family.

## Application boundary

No exact toll-one recurrence is used in this proof. It therefore leaves
the rational cases as necessary exceptions. On an actual reset tape,
rho=a/b would give integer numerators
N_j=(3^S_j a+bE_j)/2^T_j satisfying
2^(1+d_(j+1))N_(j+1)=3^d_j N_j+b. Excluding its positive-integer-bank
case requires further arithmetic. The dyadic module and short-coset
classification do not supply that exclusion or selection on arbitrary
H1 tapes.
