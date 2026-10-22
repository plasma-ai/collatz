---
name: theory/g2_divergence/L803_actual_jump_height_separation/_proof
desc: |
  Monic division identifies an integral rank-one quotient of a literal
  kernel. A complete remainder row gives an all-witness height lower
  bound; the first nonzero convolution supplies a later actual selector.
tags: []
sources: []
created: 2026-10-20T23:49:06Z
updated: 2026-10-20T23:49:06Z
---

# theory/g2_divergence/L803_actual_jump_height_separation/_proof

***

The finite inputs and each arithmetic obligation are retained in
[[theory/g2_divergence/L803_actual_jump_height_separation/evidence/_index|evidence]].
The bridges from the checked identities to the claim are elementary.

## Literal input and qualification

There are sixteen channels. Fifteen literal sign words have period509;
the last is (1,1,1,-1), of period four. Interleave them by

```text
a_0=1,
a_n=b_((n-1) mod16)[floor((n-1)/16) mod period], n>=1.
```

At N=24574 flip exactly that letter, and retain the resulting word
through index36861. The evidence consumes the literal word and channels,
and checks this construction without a random generator. Before the
flip a common source period is32576, which exceeds3*8191.
Thus a period shorter than the whole checked window is not being used
as a substitute for the signed-agreement test.

Put r=8191, e=r+1=8192 and

```text
G=(1-X^8144)(1+X^16+X^32+X^48).
```

Its leading coefficient is -1, constant coefficient is1, degree is e,
coefficient height is1, weight is8, and G(1)=0. Exact convolution
checks [GF]_n=0 for e+1<=n<=3r. The product numerator
H=(GF)_[0,e] is also checked. Every shift X^j G, 0<=j<r, belongs to
Lambda_r: the highest numerator degree is e+r-1=2r. Their distinct
leading degrees make these r integer relations independent, and all
have sum zero.

The factorization of its second factor as (1+X^16)(1+X^32) also
shows that G is squarefree and cyclotomic: these root sets are
disjoint from one another and from X^8144=1, since509 is odd.

The qualification uses three separate verified polynomial module bases
over F_23 for the differences and signs. Their nonzero monomial
determinants and leading degrees certify nonsingular Hankel matrices.
The resulting recurrence consistency/minimality ranks certify
L_g(16380)=8190 and L_g(16381)=8191. The separate sign and difference
rank certificates give rank M_r=r and rank[M_r;ones]=r+1, at this
same prime and unshifted level. This is the qualification argument of
the declared L799 arithmetic helper; small direct matrices control its
rank implementation. No integer-quotient height is used to obtain
these qualifications.

The complete signed scan covers every positive lag, both signs, and
all lengths and starts in [1,3r]. It counts150968604 maximal runs;
the longest has length47. The maximum of the exact rational upper
score 1750R-231(i+k) is14630, attained at
(i,k,R,sigma)=(8,12,11,-1). The strict integer inequality
243^250>2^1981 gives log_2(243/128)>231/250. Hence

```text
E_r<14630/250<r/10.
```

## The primitive quotient controls every last direction

Divide any integer polynomial Q of degree at most2r by G. Its unit
leading coefficient makes the quotient and remainder integral:

```text
Q=G S+V,  deg S<=r-1,  deg V<e.
```

All allowable G S lie in Lambda_r. Consequently Q lies in the kernel
if and only if V does. Equivalently M_r=C T, where C consists of the
first e columns and T is the integer remainder map, whose first e
columns are the identity. Thus rank C=rank M_r=r over Q, and the
kernel restricted to deg V<e has dimension e-r=1.

The evidence constructs a nonzero integer R of degree below e from
the numerator of X^(3r+1)H^(-1) modulo G, then divides by the gcd of
all its coefficients. It independently checks every equation M_r R=0
and gcd(R_0,...,R_(e-1))=1. A rational multiple tR is integral only
if t is an integer, by Bezout's identity for those coefficients.
Therefore the full integer kernel has the exact decomposition

```text
Lambda_r = G Z[X]_(degree<=r-1) + Z R.                (1)
```

The two summands are disjoint, by degree of the remainder. This is
an integral decomposition, not an assumption that the displayed short
directions are saturated. The reduction and primitive generator prove it.
The exact sum is R(1)=17 modulo23. Thus a polynomial in (1) escapes
modulo23 precisely when its R coefficient is nonzero modulo23.
Every rationally full integer family has at least one nonzero R
coefficient, even if its displayed members do not escape.

For one coordinate j of V, write the complete remainder row as b:
V_j=sum_(k=0)^(2r) b_k Q_k. Its coefficients are determined without
division by a large integer. The first e entries are the coordinate
unit row, and, writing G=sum g_i X^i with g_e=-1,

```text
b_k=-g_e sum_(i=0)^(e-1) g_i b_(k-e+i), k>=e.          (2)
```

The retained maximizing coordinate has sum |b_k|=258. Therefore
every Q with nonzero quotient coefficient t satisfies

```text
258 ||Q||_infinity >= |V_j|=|t R_j| >= |R_j|.
```

The full reconstruction checks that |R_j| is the largest coefficient,
has41023bits, and strictly exceeds258*2^(5r). This proves both asserted
lower bounds. Conversely R itself escapes and has height below2^41023;
together with the r shifts of G it is an integral basis and gives the
same upper bound for the full rational spanning height. None of these
inequalities is a determinant-only or chosen-basis lower bound.

## First failure and the later actual level

The literal extension satisfies all the G recurrence equations through
N-1=24573 and has [GF]_N=-2 at N=24574. The polynomial
C=G/(1-X) has degree8191, constant coefficient1, and supplies the
difference recurrence through g_(N-1). The independent earlier
complexity certificate and monotonicity show L_g(N-2)=8191.
The prefix length N-2 is at least twice this order. Finite recurrence
uniqueness and the nonzero discrepancy modulo23 give the actual jump

```text
N'_1=N-2=24572,
L_g(N'_1)=8191,  L_g(N'_1+1)>=N-1-8191=16382,
r'=ceil((N'_1+1)/2)=floor(N/2)=12287.
```

These are the elementary uniqueness and cross-polynomial arguments
of [[theory/g2_divergence/L804_first_failure_modular_selector/_index|L804]],
not an imported recurrence-update theorem. No equality for the new
complexity is needed or claimed.

Here s=2r'+1-N=1 and d=[GF]_N/2=-1. The r' columns
X^(1+j)G, 0<=j<r', have degree at most2r' and form a triangular
convolution pivot

```text
M_(r') V=2D,  D[i,j]=[GF]_(N+i-j)/2,  det D=(-1)^r'.
```

It certifies full row rank over23 independently of the actual-jump
test. With h=M_(r')e_0 and v=adj(D)h, the integral polynomial

```text
Q=2(-1)^r'-X G sum_(j=0)^(r'-1) v_j X^j
```

has M_(r')Q=0 and Q(1)=-2. This also certifies the appended-ones
rank r'+1. Exact reconstruction checks all coefficients, every kernel
equation and ||Q||_infinity=385. L804 supplies the independent
uniform height bound 2^(4r'+1)<=2^((9/2)r'); the observed height is
not used to fit a constant.

The later complete signed scan counts339700160 maximal runs, with
longest length4285. Its maximum rational upper score is again14630,
at (8,12,11,-1), so E_(r')<14630/250<r'/10. The long agreements
begin late enough that they do not violate this precise score.

Both windows belong to the required actual qualifying class. The
first refutes a small-height bound asserted at every qualifying level;
the second shows that changing to a rigorously certified later actual
level can restore an integral selector. No argument here repeats bad
levels unboundedly in one source or proves a universal unbounded selector.
