---
name: theory/g1_tower/L3436_corner_determinantal_divisors/_proof
desc: |
  Newton evaluation diagonalizes the affine minor ideals; corner
  perturbations and rank-one expansions give exact surviving divisors.
tags: []
sources: []
created: 2026-10-26T17:20:00Z
updated: 2026-10-26T17:20:00Z
---

# theory/g1_tower/L3436_corner_determinantal_divisors/_proof

***

Use the T,U,c,H,D and bordered-pair definitions of
[[theory/g1_tower/L3435_bordered_bit_bank_pairs/_proof|L3435]].
Write h=2/3, q=h^4, z=2^10/3^9 and R=Z[1/6]. Divisibility in R
ignores only the prime factors 2 and 3; every F_n is prime to 6.

## Local-word recurrence

Equation (1) of L3435, together with D_(s,0)=D_(s,1)=1, shows
inductively that D_(s,n) depends only on
w=(b_(s+1),...,b_(s+2n-2)). The prefix before the word contributes
only powers of 2 and 3 already removed by the normalization.
With zero-based word indices, the exact recurrence is

    D(w)=[2^a D(w[:-2])D(w[2:])-3^c D(w[1:-1])^2]/D(w[2:-2]),
    a=(n-1)(4+w_(n-1)-w_(n-2)),
    c=4(n-1)+sum_(i=0..n-2)(w_(2i+1)-w_(2i)).             (1)

Here D(empty)=1; the denominator for n=2 is also 1. The rational
determinant construction proves that the division is exact and that
its result is a nonzero integer prime to 6. No arbitrary-word
nonvanishing conjecture is needed.

## Affine minor ideals

The affine coefficient is c_j^0=z^j q^(j(j-1)/2). Scaling rows and
columns of its n-by-(n+1) coefficient block by units of R transforms
the block to V_(i,j)=q^(ij), 0<=i<n,0<=j<=n.

Change the column basis from x^j to the monic Newton polynomials
N_j(x)=product_(r=0..j-1)(x-q^r). This is a triangular basis change
with diagonal entries 1, hence invertible over R. Its evaluations are

    N_j(q^i)=q^(j(j-1)/2) product_(r=1..j)(q^r-1) G_(i,j)(q),

where G_(i,j) is the Gaussian polynomial, taken to be zero for j>i.
This follows directly by factoring each q^i-q^r and cancelling the
finite products in the usual Gaussian recurrence. Thus the first n
columns form a lower triangular Gaussian matrix with diagonal 1,
times the diagonal factors

    d_j=q^(j(j-1)/2) product_(r=1..j)(q^r-1), j=0,...,n-1.

The last column is zero. Multiplying by the inverse Gaussian matrix
is another invertible operation over R. Moreover d_j divides d_(j+1)
in R. Therefore every k-square minor of the resulting diagonal block
is divisible by d_0...d_(k-1), and this product itself occurs as a
minor. Expanding minors under the two invertible basis changes shows
that their ideals are unchanged. The product is a unit times

    F_k=product_(j=1..k-1)(2^(4j)-3^(4j))^(k-j).

This proves the required divisor for every affine minor, not just
the determinant or a product of successive minima. In particular
D(0...0)=F_n, with its sign fixed by the ordered factors.

## A corner perturbation

Consider the n-by-(n+1) block, and suppose its local bit word
(b_(s+1),...,b_(s+2n-1)) is supported in its first r positions.
The cumulative bit phase is constant after r. Factor the common
terminal h-power from the affine block. The difference from that
block is supported where i+j<r. It has nonzero rows only among the
first r rows, so its rank over the fraction field is at most r.
All entries lie in R.

Expand any n-square minor by choosing which columns come from this
perturbation. A term with more than r such columns vanishes. If it
has k<=r perturbed columns, Laplace expansion along them leaves
affine minors of size n-k, multiplied by minors with entries in R.
Every such affine minor is divisible by F_(n-k), which is divisible
by F_(n-r). Hence F_(n-r) divides every cofactor of the coefficient
block in R.

The evaluated numerator and denominator are R-linear combinations
of these cofactors, and their normalizing factors are units of R.
Thus F_(n-r) divides C as an integer. The two extreme cofactors are
H_(s,n) and, up to sign, H_(s+1,n), so F_(n-r) also divides their
normalized integer gcd. Primality to 6 turns each R-divisibility
into the asserted integer divisibility.

## Exact endpoint defects

Let H^0 denote the affine Hankel determinant. A bit in the first
position of the length-(2n-2) local word multiplies every entry by h
except the top-left one. A rank-one determinant expansion gives

    H_left=h^n H^0_(s,n)+(1-h)h^(n-1)c_s^0 H^0_(s+2,n-1).

Its dyadic normalizing exponent increases by n, while its ternary
one increases by n-1. In the second summand the ternary exponents
cancel exactly. The remaining dyadic exponent is

    T_s^0+(n-1)T_(s+n)^0-nT_(s+n-1)^0=2n(n-1).

Substitution gives

    3D(10...0)=F_n+2^(2n(n-1)-1)F_(n-1).               (2)

A bit in the last position changes only the bottom-right entry:

    H_right=H^0_(s,n)+(h-1)c_(s+2n-2)^0 H^0_(s,n-1).

The dyadic exponent is unchanged, and the ternary exponent increases
by one. Again the ternary exponents cancel in the correction; now

    T_(s+2n-2)^0+(n-1)T_(s+n-2)^0-nT_(s+n-1)^0=2n(n-1).

Therefore

    D(0...01)=3F_n-2^(2n(n-1))F_(n-1).                 (3)

The quotient F_n/F_(n-1) is an integer prime to 6. Its gcd with
either of the correction powers of 2 is 1. Equations (2) and (3)
then show that each endpoint determinant has gcd exactly
|F_(n-1)| with F_n; the factor 3 in (2) is a unit for this gcd.

## Scope of the surviving divisor

This theorem controls a specified corner support, not arbitrary bit
changes. An interior bit can have full rank in the coefficient
block, leaving only F_0=1 in the rank bound. Also
log_2|F_n/F_(n-r)| has order r n^2 for fixed positive r as n grows.
Consequently the theorem alone does not preserve the thin affine
precision gain. A useful approximation estimate must control the
remaining primitive evaluated pair as well as this divisor. That
additional estimate is open.
