---
name: theory/g1_tower/L3347_uniform_curved_band_budget/_proof
desc: A positive cubic inequality controls every phase of the curved source and pays the wider-band precision and height constants.
tags: []
sources: []
created: 2026-10-27T01:30:00Z
updated: 2026-10-27T01:53:11Z
---

# theory/g1_tower/L3347_uniform_curved_band_budget/_proof

***

All source terms, including the initial prefix, are retained. The
word is formal; a compatible integer is assumed only in the final
conditional contradiction.

Let S_d,J_d count odd and even steps before block d. For d=xR,
1<=x<=2 and R a power of two, summing the floors gives uniformly

    J_d=R^2(3x^3+4)/36+O(R),
    S_d=R^2(3x^3+18x^2+4)/36+O(R).                 (1)

Indeed, on a dyadic block the sum of d^2/(4R) differs from its
integral by O(R), and the floors and the extra one even per block
also cost O(R). Earlier dyadic blocks sum as a geometric series;
their accumulated errors are O(R). The same formulas hold at any
source point in block d with O(R) error, since that block has O(R)
steps. In particular R is comparable to the square root of the
source's odd ordinal.

Write G(x)=(3x^3+18x^2+4)/36 and
H(x)=(7x^2-3x^3-4)/50. At lambda=7/25, (1) gives
j-lambda*s=-R^2 H(x)+O(R). On [1,2], H is nonnegative.
The uniform inequality H(x)<(2/85)G(x) follows from

    474x^3-981x^2+632
      =(x-109/79)^2(474x+327)+59225/6241 > 0.       (2)

Consequently every source point with s<N obeys

    -(2/85)N-O(sqrt N) <= j-lambda*s <= O(sqrt N).

This proves the claimed global, and hence rolling, oscillation
bound. If N lies between source points, their gap is O(sqrt N);
thus E-lambda*N obeys the same lower bound, where E is the
number of source points below N. This proves the gamma bound.
No dyadic-boundary restriction remains.

The formal H1 assertion also retains the shallow points. At deep
anchors the score B=3a-2t decreases. The difference to the next
deep anchor is 1-2d-4r_d. That next anchor exceeds all intervening
depth-one anchor scores, since 3d-4r_d>=d. A point in the deep
run with remaining odd depth b is present-dominated exactly when

    5b >= Q_d:=3d+1-4r_d >= d+1.

Scores during even steps are smaller still. Scores tend to minus
infinity, so present-dominated times recur, and their depths tend
to infinity. This is H1 of the formal word, without an integer bank.

Take N=floor(9n/5), D=ceil(17n/200), and q-degree at most
n-1. There are at least 2Dn coefficients. L3345's row bound
and (2) give

    v >= (1445/8500)n^2+O(n),
    m <= (1444/8500)n^2+O(n^(3/2)),
    v-m >= n^2/8500-O(n^(3/2)).                   (3)

In the first inequality the O(n) can be replaced by zero; only
the leading constant is used. Since limsup m/(v-m)<=1444,
B=(E+1)^1445 satisfies the pigeonhole
inequality for all sufficiently large n. Here E=O(n), so the
nonzero vector has ||A||_1<=vB, a polynomial bound. This is a
homogeneous vector; no root character has been prescribed.

At every source point j<=s_j/2. On one block this follows from
1+r_d<=(d+r_d)/2, and during its filler run the inequality is
preserved. There is at most one source term at each odd ordinal.
Thus S_n<=sum_(s>=1)(sqrt(8)/3)^s<20.

The complete-source precision from L3345, even after a common
factor of order r has been divided out, is

    V=ceil((32/25)N+(7/25)r+gamma)
      >= (4806/2125)n-O(sqrt n).                  (4)

The universal bound binom(n,r)/6^r<=(7/6)^n and (3) give
height at most (7/2)^n 2^(2D) times a polynomial. Its logarithmic
margin is therefore at least
(4806/2125-log2(7/2)-17/100)n-o(n), a positive constant
times n. Its exact alternative is still that the bank value is
zero. The homogeneous conclusion does not exclude any bank.

For the conditional character statement put P=A(2,q) and
C=[P f_2]_(<=n). The source has minimum 3-order zero. Since
deg P<n, alpha=3^n P(2/3) is divisible by 3, while
beta=3^n C(2/3) is 2^n chi(A) modulo 3. Thus chi!=0
ensures 3 divides the primitive slope and not its intercept;
there is no integer root, including for a negative bank. No
common rational-point deflation is needed in this case.

If g=gcd(alpha,beta), the complete image height is at most
3^n 2^(2D)||A||_1(1+S_n)/g, and the compatible full bank
has primitive precision at least V-v2(g). Their difference
is at least

    V-n log2 3-2D-log2(||A||_1/odd(g))-log2(1+S_n).

Under the stated norm hypothesis, use 3^200<2^317 to obtain

    4806/2125-317/200-17/100-1/2 = 113/17000 > 0.

The gain tends to infinity on any such cofinal sequence. A fixed
integer Y obeys 2^v2(F(Y))<=max(1,abs(Y))||F||_1 whenever
F(Y)!=0, giving the conditional contradiction. For an original
odd bank M with Y=2^d M the fixed factor is charged; the seed
seven convention still has M=1 and Delta(s)=9(s-7)/4096.

Changing the sign of the source leaves these coefficient bounds
unchanged. The character argument transports to multiplier five
with its own source normalization, but this height budget does
not: 4806/2125-17/100<9/4<log2 5. The last inequality follows
from 5^4>2^9. No cycle or multiplier-five orbit is excluded by
the conditional numerical margin proved here.
