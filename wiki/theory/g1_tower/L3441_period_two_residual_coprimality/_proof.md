---
name: theory/g1_tower/L3441_period_two_residual_coprimality/_proof
desc: Removing parity Vandermondes gives Gaussian-binomial rows whose complete blocks interpolate at the two distinct nodes 1 and -1.
tags: []
sources: []
created: 2026-10-26T20:35:00Z
updated: 2026-10-26T20:35:00Z
---

# theory/g1_tower/L3441_period_two_residual_coprimality/_proof

***

All residuals are integers prime to six by
[[theory/g1_tower/L3439_period_two_residual_index/_index|L3439's
cofactor divisibility and normalization]]. It is therefore enough to
exclude a common prime ell>=5. Fix such a prime. Write h=2/3 in
F_ell, q=h^4, t=h^8, and let d be the multiplicative order of t.
In particular h is nonzero and h!=1. The latter uses the actual
integers 2 and 3, whose difference is a unit at every prime.

## Divide before specializing

Let G_(j,a)(t) be the Gaussian binomial polynomial, zero for a>j,
defined by

    G_(0,0)=1,
    G_(j,a)=G_(j-1,a-1)+t^a G_(j-1,a).

For epsilon=0 take kappa=h^(-1), and for epsilon=1 take kappa=h.
Put w_j=q^j kappa^(j mod 2). Define the n-square matrix N_(epsilon,n)
by its interleaved rows, with columns j=0,...,n-1:

    row 2a:     G_(j,a)(t),
    row 2a+1:   w_j G_(j,a)(t).                         (1)

Its empty determinant is one. We first work over Q(h), treating h
as an indeterminate. L3439 removes row and column monomials from the
moment matrix to give K_(i,j)=q^(ij) kappa^(1_(i,j both odd)).
The even rows of K are (t^a)^j; the odd rows are w_j(t^a)^j.

Replace each group by its successive Newton divided differences at
the nodes 1,t,...,t^a. The divided difference of X^j on these nodes
is G_(j,a)(t); this follows either from the displayed recursion or
the generating function product_(i=0..a)(1-t^i z)^(-1). Thus

    det K = V_even V_odd det N_(epsilon,n),             (2)

where each V_group is the Vandermonde product of that group's row
nodes. Their product differs from V_n of the statement by a signed
monomial in 2 and 3 after h=2/3. The normalization from det K to
D_(epsilon,n) also uses only powers of 2 and 3. Consequently

    R_(epsilon,n) = u_(epsilon,n) det N_(epsilon,n),     (3)

with u_(epsilon,n) a signed unit of Z[1/6]. Identity (2) was proved
before specialization. Formula (1) is polynomial in t and Laurent
polynomial in h, so (3) can be reduced modulo ell even when the
Vandermonde factors vanish there. In particular the residual and
det N have exactly the same zero condition modulo ell.

## Gaussian-binomial reduction at a root of unity

Write j=ld+s and a=Ad+b with 0<=s,b<d. Then in F_ell,

    G_(ld+s,Ad+b)(t) = binom(l,A) G_(s,b)(t).           (4)

Here binomial coefficients are ordinary integers reduced in the
field; no factorial is inverted. To derive (4), use the finite
product identity

    product_(i=0..j-1)(1+t^i z)
      =sum_a t^(a(a-1)/2) G_(j,a)(t) z^a.

A complete block of d factors is 1-(-z)^d. Split the product into
l complete blocks and the remaining s factors, and compare the
coefficient of z^(Ad+b). The sign from a complete block cancels
the ratio of the two displayed powers of t. For odd d both are
one; for even d both are (-1)^A. This proves (4), also when l or A
exceeds the characteristic.

For each residue s there are field elements alpha_s,beta_s such that

    w_(ld+s)=alpha_s+beta_s(-1)^l,  beta_s!=0.          (5)

Indeed q^d is 1 or -1, and the weights are periodic in l with
period two. If d is even, the order of h has a two-part at least
16, so q^d=-1. Then the two weights are opposite nonzero values.
If d is odd, equality of the two weights would give
q^d kappa^(1-2(s mod 2))=1, hence h=1 or h=-1. The first is
excluded. At h=-1 one has d=1, q^d=1 and kappa=-1, so the two
weights are again unequal. Division by 2 in (5) is legitimate.

## Complete blocks are invertible

Write n=2kd+r with 0<=r<2d. Consider the leading 2kd-square block
of N_(epsilon,n). The row indices in each parity have
a=Ad+b with 0<=A<k and 0<=b<d. The column indices have
j=ld+s with 0<=l<2k and 0<=s<d.

The d-square matrix (G_(s,b)(t))_(s,b) is triangular with diagonal
one. For each A, invert it in the two row groups. This separates
the column residues s. Within one residue, (4) and (5) give the
row space of

    binom(l,A),  (-1)^l binom(l,A),  0<=A<k.           (6)

These 2k functions are independent on l=0,...,2k-1 over any field
of odd characteristic. To see this, transpose their evaluation
matrix. Up to signs in the second group it sends a polynomial of
degree below 2k to its Hasse derivatives of orders below k at 1
and -1. Its kernel consists of polynomials divisible by both
(X-1)^k and (X+1)^k. These factors are coprime, and their product
has degree 2k, so the kernel is zero. This argument works when
k is at least the characteristic. Each beta_s is nonzero, so the
leading 2kd-square block is invertible.

## The exact Schur complement

For k=0 there is nothing to eliminate. Suppose k>=1. The remaining
rows have a=kd+b with b<d. By (4), their restriction to a column
residue s is a multiple of

    F_k(l)=binom(l,k),
    alpha_s F_k(l)+beta_s H_k(l),
    H_k(l)=(-1)^l binom(l,k).

Eliminating the leading block means subtracting the unique
interpolants in the space (6) on l=0,...,2k-1. Let S denote shift
of the integer argument l, and put L=(S^2-1)^k. This operator
annihilates (6), while the integer binomial identities give

    L F_k(l)=2^k,
    L H_k(l)=2^k(-1)^l.                               (7)

Each interpolation residual vanishes at l=0,...,2k-1. Evaluate (7)
at l=0 and l=1. Because L uses only even shifts and has leading
coefficient one, the residual values at l=2k,2k+1 are respectively

    F_k:  (2^k, 2^k),
    H_k:  (2^k,-2^k).                                 (8)

The remaining r columns have only these two possible quotient
indices. Also w_(2kd+j)=w_j. Restoring the factors G_(s,b)(t),
(8) says that the whole Schur complement is exactly

    2^k N_(epsilon,r).                                (9)

Since its leading block is invertible and 2 is nonzero,

    det N_(epsilon,n)=0 iff det N_(epsilon,r)=0,
    r=n mod 2d.                                      (10)

This is a zero-condition reduction, not a division by a vanishing
Vandermonde or by factorials in the finite field.

## The base range and the integer conclusion

For 0<=r<2d, no factor of V_r vanishes modulo ell: its factors
involve t^j-1 only for j<d. Thus (3) identifies common zeros of
the two size-r N matrices with common zeros of D_(0,r),D_(1,r).
L3439's two-parity rank argument excludes the latter through order
2d. Its deciding facts are as follows. The first 2d-square moment
block has d distinct nodes t^j, with two unequal weights at each
node by (5), and is invertible. A first simultaneous zero of the
two consecutive-start Hankel determinants at a smaller order,
together with their nonzero preceding-order determinants, would
give a fixed recurrence of smaller order at every start. This
contradicts that invertible block. Orders zero and one have
determinant one.

Equations (3) and (10) therefore exclude a common zero of the two
residuals modulo every ell>=5, at every n. They are already prime
to six. Hence gcd(R_(0,n),R_(1,n))=1 for all n.

Finally apply L3439's proved divisor

    Omega_(m,n,2) divides P_floor((n-2)/2) J_(n-1)^4.

The gcd theorem makes J_(n-1)=1. This proves the stated uniform
index divisor. No conclusion about the length or residue of a
short vector follows from the index alone.

## Verification scope and controls

This proof is author-recorded. Exact finite checks reconstruct the
integer residuals, test (4), compare their zeros to (1), and check
the matrix identity (9), including k greater than the characteristic.
They are diagnostic checks of the formulas, not the all-order warrant.

The argument uses the alternating tape and its two parity classes.
It supplies no binary-tape or arbitrary-H1 transfer. Constant-depth
cyclic controls have no such increasing-depth moment construction;
their integer-root obstruction to short escape is unchanged. The
same-index bank-one lattice still defeats an index-only character
bound. No integer orbit is excluded by residual coprimality alone.
