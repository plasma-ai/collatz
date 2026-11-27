---
name: theory/g1_tower/L3286_odd_run_quartic_normal_form/_proof
desc: |
  An explicit Vandermonde determinant bounds the local defect, and a
  quadratic discriminant argument identifies persistent repeated factors.
tags: []
sources: []
created: 2026-10-26T17:00:00Z
updated: 2026-10-26T17:00:00Z
---

# theory/g1_tower/L3286_odd_run_quartic_normal_form/_proof

***

## The actual window and its box

Use the notation of the statement. Since v2(F(rho))>=s+n+1,
each ell_r(rho) has valuation s+r, for 0<=r<=n. Its slope is odd.
The kth Hasse derivative of P_r consequently has valuation at least

    n(n-r)+(n-k)(s+r)=V-k(s+r)>=V-kU.

The added monomials also obey these bounds. Thus G is contained in B.
By L3285, B has index `2^(n(n+1)U/2)` in the coefficient lattice.
G has power-of-two index because it contains every 2^V monomial.

Let C_n denote the unpadded coefficient matrix of P_0,...,P_n.
Writing each row first in powers of F gives its kth entry

    binom(n,k)(-epsilon)^(n-k) 2^(V-sk) (a/2)^(rk).

The change from powers of F to powers of X has determinant
`A^(n(n+1)/2)`, an odd nonzero integer. The remaining determinant
is a Vandermonde on `1,a/2,...,(a/2)^n`. For j>i,

    v2((a/2)^j-(a/2)^i)=-j,

because `a^(j-i)-2^(j-i)` is odd. Therefore C_n is nonsingular and

    v2(det C_n)
      =(n+1)V-s n(n+1)/2-sum_(j=1)^n j^2
          +sum_(k=0)^n v2(binom(n,k))
      =n(n+1)U/2+D.

The coefficient index of G divides abs(det C_n), because G contains
the unpadded full-rank lattice. That index is a power of two, so its
exponent is no larger than the displayed valuation. Hence
`[B:G]<=2^D`. This quotient is a finite 2-group, so multiplication
by its order kills it, and `2^D B` is contained in G. No equality
with an odd saturation is asserted or needed. The odd determinant
factors, including A, are not silently removed from an unpadded lattice.

For n=4 the defect is
`binom(5,3)+v2(1*4*6*4*1)=10+5=15`.
The coefficient index of G is at most `2^(10U+15)`. Apply L3164
in dimension five with an integer B_0 just above `2^((10U+15)/4)`.
It supplies two independent vectors with coefficient 1-norm at most
`5 B_0<=2^((5/2)U+8)`. The first-jet precision is 3U, so the
surplus before the fixed-bank evaluation cost is at least U/2-8.

## Odd runs and the original bank

For the shortcut odd branch `(a x+epsilon)/2`, direct iteration gives

    (a-2)L_(s+r)
      =a^r((a-2)L_s+epsilon 2^s)-epsilon 2^(s+r).

The factor a-2 is odd. If the states at times s,...,s+n are odd,
the identity at r=n shows
`v2(((a-2)L_s+epsilon 2^s)(M))>=s+n+1`.
Indeed its right-hand rearrangement is
`a^n F(M)=2^(s+n)((a-2)x_(s+n)+epsilon)`, whose last factor is even.
This remains true for compatible formal tapes, without an integer
realizer. For a=3 and epsilon=1 an odd run of length d is exactly
the condition `v2(x_s+1)=d`; d>=n+1 suffices.

Thus the quartic construction is available at arbitrarily late deep
anchors under H1. The affine chart is never restarted: the actual
prefix, including every shallow burst, supplies A_s and B_s.
For the 3x-1 fixed point M=1, `F=3^s(X-1)`, so the hypothesis
holds with infinite valuation, and every sufficiently short quartic
retains (X-1)^2. For the original seed seven the selected exit is
`x_0=27M-1`, M=1. Its subsequent odd states have depth one; the
five-state hypothesis does not hold. Its earlier short-supply family
is unchanged and retains that same root.

## Why only a rational repeated factor remains

The gcd of two independent polynomials of degree at most four has
degree at most three: a common divisor of degree four would leave
only constant quotients. Any repeated irreducible factor of that gcd
therefore has degree one. It is a rational linear factor, possibly
of multiplicity three; there cannot be two distinct repeated factors.
If the gcd is squarefree, L3164 supplies a squarefree p+tq with
0<=t<=6 and at most seven times the larger norm. This adds only a
constant height cost. The common repeated linear factor case is
not removed by the pencil.

We need a stronger fact about a *fixed* factor. Let
`A_0(X)=bX+c` be primitive, b nonzero, and suppose
`theta=A_0(rho)!=0`, `e=v2(theta)`.
Fix C_0. For all sufficiently large U, the space spanned by the
polynomials Q satisfying

    Q in B_4(rho;4U,U),
    ||Q||_1<=2^((5/2)U+C_0),
    A_0^2 divides Q

has dimension at most one.

To prove this, write Q=A_0^2 R. Gauss's lemma gives R in Z[X],
of degree at most two. Division by the fixed A_0 twice is a bounded
linear operation on this finite-dimensional coefficient space. For
example, recursive division from the leading coefficient gives
`||R||_1<=(1+abs(c))^8 ||Q||_1`, since abs(b)>=1. Write
`||R||_1<=2^((5/2)U+C_1)` with C_1 independent of U and Q.

The formal reciprocal at rho is

    (theta+bY)^(-2)
      =sum_(j>=0) (-1)^j(j+1)b^j theta^(-j-2) Y^j.

For U>=e, multiplication by the jet expansion of Q gives

    v2(H_k R(rho)) >= (4-k)U-2e,  k=0,1,2.               (1)

Since rho is integral at two, translation back to ordinary
coefficients shows that every coefficient of R is divisible by
`2^(2U-2e)`. Its quadratic discriminant can be evaluated at rho:

    disc(R)=R'(rho)^2-4 R(rho) H_2 R(rho).

Its valuation is at least 6U-4e by (1), whereas its absolute value
is at most `5||R||_1^2<=2^(5U+2C_1+3)`. Thus the discriminant
vanishes for large U. A constant R would have value valuation at
least 4U-2e but norm at most `2^((5/2)U+C_1)`, and is zero.
A degree-one R with discriminant zero is constant. Every nonzero
R therefore has the form `R=d B^2`, with d a nonzero integer and
B a primitive linear integer polynomial.

Put `h=log2||B||_1`. Primitivity and (1) give

    v2(d)>=2U-2e,
    h<=U/4+C_1/2+e,
    v2(B(rho))>=(3/4)U+h-e-C_1/2.                       (2)

The last inequality also holds when B(rho)=0. It follows by using
`v2(d)<=log2 abs(d)<= (5/2)U+C_1-2h` in the value bound (1).
For two such primitive linear polynomials B and D, their integer
coefficient determinant has absolute value at most
`2^(h_B+h_D)` and valuation at least
`(3/4)U+min(h_B,h_D)-e-C_1/2`, by evaluation at rho.
The latter exceeds the former logarithm once U is large, since (2)
leaves a surplus at least U/2-2e-C_1. The determinant is zero.
All the B's, hence all Q's, are proportional. This proves the assertion.

## Persistent factors and rationality

Take any tail of the pairs in the statement. The gcd of that entire
tail is already the gcd of a finite subset: adding polynomials can
strictly reduce its degree only finitely often. If it is not squarefree,
its repeated factor is rational linear by the first pair. If rho is
irrational, that factor does not vanish at rho. The fixed-factor
assertion would then make every sufficiently late pair dependent,
a contradiction. Therefore every tail gcd is squarefree.

Conversely, for rho=r/t rational with t odd, L3285 gives a lower
bound `2^(3U)/(4 max(abs(r),t)^4)` for a polynomial without a
double root at rho. This exceeds `2^((5/2)U+C_0)` for large U.
Thus (tX-r)^2 divides both members of every sufficiently late pair.

This is an exact characterization of persistence, not a proof of
irrationality. In particular, for a hypothetical integer H1 bank M,
the theorem permits precisely the persistent factor (X-M)^2.
The positive-integer exclusion is still missing. Finite compatible
residues of a formal H1 tape do not supply one infinite integer seed.

## Symmetric powers and a positive quadratic alternative

Let Lambda_U be the lattice of integer linear polynomials vanishing
at rho modulo 2^U. If N is the least residue of rho, its basis
`X-N, 2^U` shows that the integer span of all degree-n products of
members of Lambda_U is precisely B_n(rho;nU,U). This is an equality
of integer lattices: the products of those two basis elements are
exactly L3285's Taylor basis. Any other unimodular basis of Lambda_U
has the same symmetric-power span.

Let lambda_U be the shortest nonzero Euclidean length. Choose a
Gauss-reduced basis L_1,L_2 of Lambda_U, with Euclidean
coefficient lengths lambda_U<=mu_U and
`abs(<L_1,L_2>)<=lambda_U^2/2`. Such a basis is obtained by
subtracting the nearest integer multiple of the shorter vector and
swapping whenever necessary; a nontrivial swap strictly reduces its
positive integer squared length, so the process terminates.
The shorter vector is shortest: for a combination with second
coefficient 0 or +1 or -1 this follows from nearest-integer reduction;
for larger second coefficient, the perpendicular component exceeds
lambda_U. The determinant is 2^U and the angle has sine at least
sqrt(3)/2. Consequently

    mu_U <= (2/sqrt(3)) 2^U/lambda_U,
    max(||L_1||_1,||L_2||_1) <= 2 2^U/lambda_U.

For n=2 the defect D is two. Hence

    Q=4(L_1^2+L_2^2) belongs to G,
    ||Q||_1 <= 2^(2U+5)/lambda_U^2.                     (3)

Independent real linear forms have no common zero, so Q is positive
on the real line. Its discriminant is
`-64 det(L_1,L_2)^2=-2^(2U+6)`, so it is squarefree. Its value at
rho is divisible by 2^(2U). No first-jet height estimate is used here.

The lattices Lambda_U are nested. Their shortest length tends to
infinity precisely when rho is irrational: a bounded sequence of
shortest vectors repeats some nonzero integer linear form at unbounded
precisions, making that form vanish at rho. Conversely a rational
rho has a fixed nonzero vanishing linear form in every Lambda_U.
Thus (3) gives a growing value-height surplus for an irrational rho,
along any unbounded sequence of eligible odd-run windows.

The converse also holds for a positive-quadratic supplier, independently
of this construction. At rho=r/t rational in lowest terms, t odd,
`t^2 Q(r/t)` is a nonzero integer for a positive Q. Value divisibility
and the coefficient norm give

    2^(2U) <= abs(t^2 Q(r/t))
              <=||Q||_1 max(abs(r),t)^2.

The value-height surplus is bounded. Therefore the positive-quadratic
supplier is equivalent to irrationality, not a theorem giving that
irrationality. At a hypothetical fixed integer bank M, the vector
X-M bounds lambda_U by sqrt(1+M^2) for all U; H1-specific exclusion
of this persistent vector is still the unresolved arithmetic.
