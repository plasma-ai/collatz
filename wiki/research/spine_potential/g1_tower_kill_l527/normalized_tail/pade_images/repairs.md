---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/pade_images/repairs
desc: |
  Exact nonvanishing repairs, failed paid-height tests, and countermodels
  delimit the remaining arithmetic gap without asserting a universal ceiling.
tags: []
sources: []
created: 2026-10-27T02:30:00Z
updated: 2026-10-27T02:30:00Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/pade_images/repairs

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/pade_images/_index|..]]

***

All finite tables here are reconstructed by the
[evidence](evidence/_index.md). V is the exact modular value order
of the fully primitive original-bank form; H is the bit length of
its complete coefficient 1-norm. A finite negative margin is a failed
test of that family, not an asymptotic lower bound on every supplier.

## Monic and freed-coefficient tests

[[theory/g1_tower/L3294_phase_kink_pade/_index|L3294]] removes the
delayed-nonvanishing issue for monic denominators at K divisible by h.
For h=5,K=n, all shifts from -K/h-2 through 3n/h+3 are allowed
and tested, paying the inverse functional pullback at negative shifts.

| n | best k | V | H | V-H |
|---|---|---|---|---|
| 10 | 2 | 147 | 149 | -2 |
| 15 | 2 | 228 | 294 | -66 |
| 20 | 4 | 459 | 703 | -244 |
| 30 | 5 | 830 | 1793 | -963 |

The monic covariance relates K+h to a shift of the argument, without
giving a new primitive family. The nonmonic normalizations Q(0)=1,
with numerator cutoffs ell=n,n+h,2n and shifts 0,...,3n/h+3,
give best margins 5,-63,-231,-956 at these four n. All scalar
normalizations include the original-bank prefix.

Freeing r cancellation equations gives the exact integer source
Gamma(n,r) used in L3295. Reduce that kernel with a checked unimodular
LLL transform and test each returned row at k=0,...,n-r+h+1.
The best primitive single-row margins at h=5 are 21,22,21,23,6
for (n,r)=(10,5),(20,10),(20,15),(30,15),(30,20). This gives no
growing-margin law. The four-coordinate image construction keeps the
entire joint source and tests the relevant image norm instead.

## Adjacent functional determinant

For any nonzero Q and P of degrees at most n with
F=QH-P of order at least sigma=n+r+1, put

    Delta(w)=Q(w/q)P(w)-R(w)Q(w)Q(w/q)
                    -(w/q)^h Q(w)P(w/q).

This is a nonzero polynomial. Otherwise G=P/Q would satisfy
G(w)=R(w)+(w/q)^h G(w/q). A nonzero finite pole would propagate
indefinitely along the q-orbit, impossible for a rational function.
A pole at zero is impossible since multiplying by w^h raises its
order. Therefore G would be a polynomial. If nonzero, the highest
right-hand degree is deg(G)+h, exceeding both deg(G) and deg(R);
G=0 also fails. There is no rational solution.

Moreover Delta=Q(w)(w/q)^h F(w/q)-Q(w/q)F(w). It has order at
least sigma and degree at most 2n+h. At most n-r+h-1 distinct
nonzero points can be roots. Hence among any n-r+h consecutive
nonzero q-orbit points, one has Delta nonzero and supplies independent
adjacent affine forms. This controls an escape interval, but not the
paid height of its selected forms.

## Explicit product denominator

For m>=1 and ell>=hm, define

    B(t)=product_(s=ell+1)^(ell+m)(1-q^(-s)t),
    Q_(hi)=q^(h i(i-1)/2)[t^i]B(t),    Q_j=0 if h does not divide j,
    P=[QH]_(<=ell).

For j>=ell, the block identity
phi(j-hi)=phi(j)-ij+h i(i-1)/2 gives

    [w^j](QH)=q^(-phi(j)) product_(s=ell+1)^(ell+m)(1-q^(j-s)).

Thus F has exact order T=ell+m+1, and for j>=T its coefficient
order is phi(j)-mj+m ell+m(m+1)/2. At w_k the successive term
orders differ by ceil((j+1)/h)+2+k-m. Consequently the first term
is uniquely least whenever

    k>=m-1-ceil((T+1)/h).

This proves an all-tail nonvanishing statement, including the admitted
negative shifts. It uses v2(q)=-1 and applies to every odd c>=3.

The finite height test runs from that lower k through 3m+3:

| h | m | ell | best k | V | H | V-H |
|---|---|---|---|---|---|---|
| 5 | 2 | 10 | 0 | 47 | 48 | -1 |
| 5 | 4 | 20 | 0 | 115 | 125 | -10 |
| 5 | 6 | 30 | -3 | 83 | 108 | -25 |
| 5 | 8 | 40 | -3 | 165 | 213 | -48 |
| 5 | 10 | 50 | -4 | 216 | 297 | -81 |
| 3 | 4 | 12 | 0 | 81 | 83 | -2 |
| 1 | 4 | 4 | 4 | 107 | 86 | 21 |

Changing ell from 20 to 30 at h=5,m=4, or from 30 to 45 at
h=5,m=6, reproduces the same best paid values at shifts -2 and -6.
The displayed h=5 forms have no positive root, but their norm already
prevents the desired small-value contradiction. Nonvanishing is held;
cofinal paid height is the missing input for this particular family.

## Interpolation determinant

Take the 2r functions w^b and w^b H(w), 0<=b<r, at
w_k=w_0 q^(-k), 0<=k<2r. Express every H(w_k) through its full
affine function of the original M. The first r polynomial columns
have an invertible Vandermonde block. Its Schur complement gives an
r by r affine pencil. Its determinant is a polynomial in M of degree
at most r. Clear every denominator and divide the full scalar content.

| h | r | primitive V | H | V-H |
|---|---|---|---|---|
| 1 | 3 | 100 | 53 | 47 |
| 3 | 3 | 201 | 188 | 13 |
| 5 | 3 | 325 | 317 | 8 |
| 5 | 5 | 1200 | 1317 | -117 |
| 5 | 8 | 4345 | 5029 | -684 |
| 5 | 10 | 8075 | 9566 | -1491 |
| 5 | 12 | 13502 | 16251 | -2749 |

Each displayed dyadic value is nonzero by exact modular evaluation.
These are failed larger h=5 tests for this two-block interpolation
family. No upper valuation estimate or lower primitive-height bound
for all interpolation methods is obtained from them.

## Capacity is sufficient, without a converse

For any rho in Z_2 the value lattice
D_(n,V)={Q in Z[X]_(<=n):Q(rho)=0 mod 2^V} has index 2^V,
because evaluation modulo 2^V is onto on constants. A short vector
from this lattice is not necessarily in a smaller structured source,
and has none of its additional jet conditions merely by containment.

Suppose a source has Hasse bounds v2(Hasse_j Q(rho))>=V-Gamma_j,
with Gamma_j nondecreasing. If rho=M is an integer and

    log2 ||Q||_1 < V-Gamma_(k-1)-n-n log2 max(1,abs(M)),

then all Hasse coefficients of order less than k vanish: their
ordinary magnitudes are at most 2^n ||Q||_1 max(1,abs(M))^n.
Such polynomials lie in (X-M)^k and span dimension at most n+1-k.
An additional independent vector below this height would contradict
M. This is a sufficient capacity criterion.

It excludes every rational rho=a/b with b odd as well, if its cofinal
margin is omega(n)*n: multiply each Hasse value by b^n, an extra
ordinary logarithmic cost only O_(a,b)(n). Hence nonintegrality alone
does not imply the criterion. An explicit counterexample to that
generic converse is rho=1/3 in the value lattice. Every full independent
family contains Q with Q(1/3)!=0, and then

    2^V <= abs(3^n Q(1/3)) <= 3^n ||Q||_1.

The last minimum cannot have a V-omega(n)*n saving, although rho is
not an integer. This makes no claim that an actual ramp bank is
rational. Nor does it remove the arithmetic of a structured subfamily
inside a generic evaluation lattice.

For a deep-root intersection, any determinant bound after division by
(X-M)^k is an index in the resulting integral quotient coordinates.
It is not automatically its Euclidean covolume in the original
coefficient space. Multiplication back by (X-M)^k has a norm cost.
Such index consistency calculations do not supply an escaping vector.

## A specific general q-difference window

For the m=1 specialization of Amou--Matala-aho--Vaananen (2007),
Theorem 5.1, the retained
[[../library/amou_matala_aho_vaananen_2007_siegel_shidlovskii_qdifference/_index|source card]]
states the parameter window. Its section 5 formulas reduce to

    A(t)=s t^2/2+t+K,
    B(t)=s t^2/2+(2-delta)t,
    K=1/2+((2-delta)^3-1)/(6delta),   s>=1, 0<delta<1, t>0.

The present q'=2/3, dyadic-place specialization would require
B/A>log2(3). But K>=1/2 and B-A<=t, so

    B/A <= 1+2t/(t+1)^2 <= 3/2 < log2(3).

This proves failure of that specific window for every parameter.
It uses only the displayed formulas; the source theorem is not a
positive premise in any result here. This comparison has been checked
against the retained section 5 transcription, without a new visual
audit of the print. It is not a barrier to sharper staircase-specific
coefficient estimates or to a different q-difference construction.

Likewise the exact decomposition

    H(w)=sum_(s<h)(w/q)^s T_(q^h)(w^h q^(-s)),
    T_Q(v)=sum_(b>=0)Q^(-b(b+1)/2)v^b,

has h distinct q^h-orbit classes. It establishes a property of that
decomposition, not a necessity for every method. The identity
h phi(j)=j(j+1)/2+(h-1)j/2+s(h-s)/2, j=hb+s,
can move the twist to an algebraic base, with half-powers or a doubled
period retained. It proves no all-extension phase-count ceiling.
