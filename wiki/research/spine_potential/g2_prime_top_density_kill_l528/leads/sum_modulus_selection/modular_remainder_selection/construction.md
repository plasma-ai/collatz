---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/modular_remainder_selection/construction
title: The complete modular correction parameters
desc: |
  Elementary jump and uniqueness arguments give a canonical centered
  connection. A pivot minor invertible at the required prime gives exact
  integral parameters, rational fullness, constant-remainder saturation,
  and an explicit original-coordinate height cost.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# The complete modular correction parameters

**Standing.** Elementary author argument by Plasma AI. This proves
[the construction](_index.md) and its stated conditional height bound,
not a uniform bound on the required lattice points.

Let a_j in {-1,1}, F=sum a_j X^j, and g_k=a_(k+2)-a_(k+1)
for k>=0. Over an odd prime field, L(n) is the least l admitting
a normalized connection C=1+sum_(j=1)^l c_j X^j with

```text
g_k+sum_(j=1)^l c_j g_(k-j)=0,       l<=k<n.
```

Take an actual jump L(n+1)>L(n)=l, and put
r=ceil((n+1)/2), N=n+2, s=2r+1-N in {0,1}.
As usual M_r[i,k]=a_(2r+1+i-k) for 0<=i<r and 0<=k<=2r.

## A jump bounds the preceding order

The order-l equations for the first n terms are consistent.
Appending the equation with k=n makes them inconsistent. Linear
algebra therefore gives coefficients mu_k, l<=k<=n, annihilating
all coefficient columns and not the right-hand-side column.
Necessarily mu_n is nonzero, since the old system is consistent;
normalize it to 1. The coefficient-column equations say

```text
sum_(k=l)^n mu_k g_(k-j)=0,       1<=j<=l.
```

With d=n-l and t=n-j, these are a normalized order-d recurrence
on every index d<=t<n. If 2l>n, then d<l, contradicting
minimality of l. Hence 2l<=n and l<=r-1. This argument includes
the zero-order case without a synthesis theorem.

For later use, put D_g=sum g_k X^k and P=(C D_g) mod X^n.
Then deg P<l. The polynomials C and P are coprime: a nonconstant
common factor has nonzero constant term, and division by it would
give a smaller normalized recurrence on the same prefix. Any second
normalized order-l pair (E,J) has
CJ-EP=0 modulo X^n and degree at most 2l-1<n. Thus CJ=EP.
Coprimality and minimality force E=C and J=P: writing E=CH and
J=PH, the equality max(deg C,deg P+1)=l forces H to be constant,
and normalization makes it 1. For l=0, C=1 and P=0 directly.
The pre-jump normalized connection is unique.

More generally, if a connection of order h works on n+1 terms,
the nonzero discrepancy of C gives a nonzero coefficient of CJ-EP
at degree n. Since its degree is at most l+h-1,

```text
h>=n+1-l.                                             (1)
```

This also provides a lower-order certificate for a finite jump.

## A pivot that is invertible at the required prime

Lift each coefficient of C to its centered residue modulo p,
keeping C(0)=1, and set

```text
G=(1-X)C,  e=deg G,  d=2r-e,  b_j=[GF]_j,  delta=b_N.
```

Then 1<=e<=l+1<=r, G(0)=1, G(1)=0, and

```text
b_j=0 modulo p for l+2<=j<N,       delta!=0 modulo p,
W(G)<=2 W(C)<=2+(p-1)l.                               (2)
```

For j>=l+2, the coefficient b_j is exactly the corresponding
connection discrepancy on g. A jump means that the unique old
connection fails at the next term, proving the assertion at N.
No coefficient b_j is asserted to vanish over the integers.

Among the coefficients of V of degree at most d choose pivot
positions J={s,...,s+r-1}. They are legal because d>=r. Define
T by applying M_r to the r polynomials X^(s+j)G:

```text
T[i,j]=b_(N+i-j),             0<=i,j<r.                (3)
```

Above the diagonal the index lies in [l+2,N-1], so (2) makes
T lower triangular modulo p. Its diagonal is delta. Therefore
det T=delta^r modulo p is nonzero.

This also proves fullness and nontrapping at this very window.
The r columns X^(s+j)G have coordinate sum zero and M_r maps
them onto F_p^r. Thus M_r has rank r. If its rows spanned the
ones row, that row's coefficients would annihilate T and hence
would all be zero, a contradiction. The augmented rank is r+1.

## Exact integral parameters

Fix 0<=m<e. Write Q=R-GV with deg R<=m and deg V<=d.
The nonpivot positions Jc have k=r-e+1 elements. Write w for
those k coefficients of V and B for the corresponding columns
M_r(X^jG). The equations M_r Q=0 are exactly

```text
v_J=T^(-1)(M_r R-Bw).                                 (4)
```

The right side is a rational linear function of z=(R,w), where
R contributes m+1 coefficients. Choose a positive common denominator
D for this matrix and write it as A/D. It can be chosen prime
to p, since det T is a p-unit. Define

```text
Gamma_m={z in Z^(m+1+k): A z=0 modulo D}.              (5)
```

Every point of (5) gives an integer V by (4), hence an integer
Q in the original kernel. Conversely every integer pair (R,V)
of these degrees satisfying the original equations gives exactly
one such parameter point. In particular

```text
deg Q<=2r,        Q(1)=R(1),
H(Q)<=H(R)+W(G)H(V)<=H(R)+(2+(p-1)l)H(V).              (6)
```

Since Gamma_m contains D Z^(m+1+k), it has full rank m+r-e+2.
Taking R=D and w=0 constructs an actual integer Q with
Q(1)=D nonzero modulo p. This is an existence construction at
unspecified height, not a short-vector conclusion.

The map from parameters to Q is injective over Q: if R=GV and
deg R<e, then R=V=0. At m=e-1 its dimension is r+1, exactly
the rational nullity of M_r by (3). Its image therefore spans
the full rational kernel. This is the fullness SM(b) needs.
Polynomial division by a nonmonic G has not been called integral.

## The constant-remainder family is saturated

Let Q be any integer kernel polynomial whose rational remainder
modulo G is constant t. Evaluation at 1 gives t=Q(1) in Z.
The polynomial Q-t is divisible by the primitive polynomial G
over Q[X]. Gauss's lemma gives (Q-t)/G in Z[X]. Its degree is
at most 2r-e. Hence Q occurs in (4)--(5) with m=0.

Consequently the image of Gamma_0 is exactly

```text
{Q in ker_Z M_r : Q modulo G is constant over Q[X]}.   (7)
```

It is saturated as the intersection of a rational subspace with
the integer kernel. When e=r, (7) has rank two. An exact shortest
vector calculation in that plane bounds every member of (7),
including primitive normalization and every integral recombination.
For m>0, rational remainders need not have integer coefficients;
no corresponding saturation assertion is used.

## Constructing the lattice without an index assumption

Start with the identity column basis U for Z^(m+1+k). For each
row c of A, compute the residue row v=cU modulo D. An integral
unimodular column operation sends v to (g,0,...,0), where g is
the gcd of its entries. If all are zero, nothing changes.
Otherwise scale the first new column by D/gcd(D,g).
This gives exactly the solutions of v x=0 modulo D inside the
previous lattice. A checked unimodular Hermite change may reduce
the basis before the next row. Induction proves completeness of
the final basis of Gamma_m; final congruences alone would prove
only containment.

All reconstruction and coefficient norms in (6) must still be
paid. Neither a determinant root nor a good real inverse is a
bound for an escaping integer point of (5).

## What direct determinant estimates actually pay

Put W=W(G). Every entry of T, every nonpivot column, and every
column M_r(X^j) for the remainder has absolute value at most W.
Choose D=abs(det T). For each free parameter coordinate, Cramer's
rule therefore constructs an integer vector with

```text
H(R)<=B,       H(V)<=B,       H(Q)<=(1+W)B,
B=(sqrt(r) W)^r.                                      (8)
```

Indeed the pivot coordinates are signed determinants with one
column replaced, and the free coordinates are D or zero. All
these r by r determinants obey the same Hadamard bound B.
The parameter vectors D times the coordinate vectors are independent.
One has R=D and hence nonzero sum modulo p; at m=e-1 all of
them together span the rational kernel. This pays an explicit
height for both qualitative conclusions, but not the required one.

From W<=2+(p-1)(r-1), the logarithm of this upper bound is
at most (3/2)r log_2 r+O_p(r). This estimate eventually exceeds
every fixed linear exponent. It is a failure of this estimate,
not a lower bound on the actual construction. Adding remainder
coordinates does not improve (8): its separate Cramer columns do
not use simultaneous cancellation. The stronger general minor
bound in the sum-modulus criterion also retains an r log r term.

The finite linear-remainder repair uses integer combinations of
these directions before measuring the original Q. Extending that
operation to a source-uniform theorem must control both its
coefficient norm and the character R(1) modulo p. A determinant
bound, a parameter count, or an average size of successive minima
does not bound the first minimum outside that character's kernel.
No distribution or balance hypothesis for those minima is assumed.
