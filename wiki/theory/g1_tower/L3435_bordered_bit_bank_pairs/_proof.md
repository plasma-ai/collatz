---
name: theory/g1_tower/L3435_bordered_bit_bank_pairs/_proof
desc: |
  Condensation and polynomial cross identities control both bordered
  evaluations before primitive normalization and the infinite dyadic tail.
tags: []
sources: []
created: 2026-10-26T17:20:00Z
updated: 2026-10-26T17:20:00Z
---

# theory/g1_tower/L3435_bordered_bit_bank_pairs/_proof

***

Use the notation of the
[[theory/g1_tower/L3435_bordered_bit_bank_pairs/_index|statement]].
Set H_(s,0)=D_(s,0)=1, and put X_(s,n)=(A_(s,n),B_(s,n));
for n=0 this means X_(s,0)=(sigma_s,1).

## Normalized Hankel determinants

Both T and U are strictly convex: their successive second differences
are 4+b_(j+1)-b_j, in {3,4,5}. In a Hankel determinant the reverse
matching uniquely minimizes the sum of T indices, and the ordered
matching uniquely maximizes the sum of U indices. To see uniqueness,
interchange two assigned columns. Strict convexity makes the difference
have the strict sign determined by the ordering of those columns.
Repeating interchanges gives the reverse or ordered matching.

Consequently H_(s,n) is nonzero, has dyadic valuation a_(s,n), and has
ternary valuation -e_(s,n). Every term has denominator a power of 3.
Thus D_(s,n) is an integer prime to 6, and D_(s,1)=1.

The Desnanot-Jacobi identity, obtained by a two-by-two Schur complement
and then polynomial continuation, gives

    H_(s,n) H_(s+2,n-2)
      =H_(s,n-1) H_(s+2,n-1)-H_(s+1,n-1)^2.

Substituting the normalizations yields, for n>=2,

    D_(s,n) D_(s+2,n-2)
      =2^A D_(s,n-1) D_(s+2,n-1)-3^C D_(s+1,n-1)^2,
    A=(n-1)(4+b_(s+n)-b_(s+n-1)),
    C=sum_(i=0..n-2)(4+b_(s+2i+2)-b_(s+2i+1)).            (1)

For the first product the relative ternary exponent is zero; for the
second it is the displayed C. The relative dyadic exponents are A and
zero respectively. These follow by subtracting a and e in the identity.

## The actual Padé pair and coupled identities

Let K_j be the signed cofactor of column j of the bottom row of a
border. Define the formal power series F(x)=sum_(k>=0)c_k x^k and

    Q_(s,n)(x)=sum_(j=0..n)K_(n-j)x^j,
    P_(s,n)(x)=[Q_(s,n)(x)F(x)]_(degree<m),  m=s+n.

Then P(1)=A and Q(1)=B. Coefficients m through m+n-1 of QF-P
vanish, since the corresponding last row duplicates a moment row.
The first remaining coefficient is H_(s,n+1), at degree m+n.
Also Q(0)=K_n=H_(s,n). Hence this pair gives the unique normalized
[m-1/n] solution, since the relevant Hankel matrix is nonsingular.

Applying Desnanot-Jacobi to either border gives

    X_(s,n) H_(s+2,n-1)
      =H_(s,n) X_(s+2,n-1)-H_(s+1,n) X_(s+1,n-1).      (2)

Here (2) is an equality of two-component vectors. For the B component
the smaller borders already have the required last rows. For A, the
first smaller border has last row sigma_(s+1+j), one index behind
X_(s+2,n-1). The second has sigma_(s+j), one behind X_(s+1,n-1).
Replacing sigma_j by sigma_(j+1) adds c_j. Moving the added bottom row
to the top contributes respectively (-1)^(n-1)H_(s+1,n) and
(-1)^(n-1)H_(s,n). The two correction products cancel. This argument
also covers n=1, or that case follows by direct two-by-two expansion.

Write det(X,Y)=A_X B_Y-A_Y B_X. The exact cross identities are

    det(X_(s,n),X_(s,n-1))   =H_(s,n)^2,
    det(X_(s,n),X_(s+1,n-1))=H_(s,n) H_(s+1,n),
    det(X_(s,n),X_(s+2,n-1))=H_(s+1,n)^2,
    det(X_(s+1,n),X_(s,n))  =H_(s,n+1) H_(s+1,n).       (3)

For the first, P_(s,n)Q_(s,n-1)-P_(s,n-1)Q_(s,n) has degree at
most s+2n-2, and the two approximation errors make it vanish to that
order at zero. Its coefficient there is H_(s,n)^2. For the second,
the same argument uses degree s+2n-1. For the third, both errors
contribute at degree s+2n, giving coefficient

    H_(s,n)H_(s+2,n)-H_(s,n+1)H_(s+2,n-1)=H_(s+1,n)^2.

The equality is the unbordered determinant identity. For the fourth,
P_(s+1,n)Q_(s,n)-P_(s,n)Q_(s+1,n) has degree at most s+2n and
vanishes to that order. Its coefficient there is
H_(s,n+1)H_(s+1,n). Evaluation at 1 proves (3), with all signs fixed.

## Exact normalization and the infinite error

The unique minimal dyadic matching in K_j has valuation

    j T_(s+n-1)+(n-j)T_(s+n).

This decreases strictly as j increases. Thus K_n is the unique least
term in B. Each sigma_(s+j) is odd, so K_n sigma_(s+n) is also the
unique least term in A. Both borders have dyadic valuation a_(s,n).

For the ternary denominator, the largest exponent in K_j is

    e_j=sum_(i<j)U_(s+2i)+sum_(j<=i<n)U_(s+2i+1).

It decreases strictly with j. Thus B has ternary valuation
-e_0=-e_(s+1,n). The largest exponent in K_j sigma_(s+j) is
e_j+U_(s+j-1). Its decrease from j to j+1 is

    U_(s+2j+1)-U_(s+2j)-[U_(s+j)-U_(s+j-1)]>0.

Strict convexity makes the inequality strict, including j=0. Each
individual maximizing term is unique. Therefore A has ternary
valuation -e_(s+1,n)-U_(s-1). This proves that I_A,I_B are integers,
are both odd, and I_A is prime to 3. Their content C is prime to 6,
and the primitive b has v3(b)=U_(s-1).

The coefficient of degree m+n+l in QF-P is an augmented determinant
with moment rows indexed s,...,s+n-1 and one final row indexed s+n+l.
Its unique reverse matching has dyadic valuation

    nT_m+T_(m+l).

For l=0 this is (n+1)T_m; for l>0 it is strictly greater. These
valuations tend to infinity, so evaluation of the error at x=1 is
legitimate in Q_2 and has the first coefficient's valuation. Scaling
by 3^(e_(s+1,n)+U_(s-1))/2^a_(s,n), then removing the odd content C,
gives exactly

    v2(b f_b-a)=(n+1)T_m-nT_(m-1).                      (4)

The argument resolves the whole infinite tail, not just a finite
residue, and proves the error is nonzero.

## The pair-content bound

Work in R=Z[1/6]. Every normalization factor used above is a unit in R.
Since C divides both normalized evaluations, it divides every cross
determinant with X_(s,n) in R. The first and third identities of (3)
show that C divides both H_(s,n)^2 and H_(s+1,n)^2 in R. Removing
their powers of 2 and 3 gives the integer divisibility

    C divides gcd(D_(s,n),D_(s+1,n))^2.                 (5)

There is no localization ambiguity: all three integers in (5) are
prime to 6. The content shared by all normalized coefficient cofactors
divides C, since A and B are their R-linear combinations. Extra content
can arise upon evaluation. Formula (5) bounds the full evaluated content.
It does not assert equality or an asymptotic size estimate for it.

## Quantitative window cutoff

Put alpha=log_2(3) and U_j^0=2j^2+7j. Because b is a nonzero integer
with the exact valuation above,

    log_2(max(|a|,|b|))>=alpha U_(m-n-1)^0.

Equation (4) and the binary bounds give

    E_(m,n)<=2m^2+4mn+9m+7n=:E_max.

Indeed its bit correction is B_(m-1)+(n+1)b_m, at most m+n.
The exact integer inequality 3^12>2^19 implies alpha>19/12, and

    19U_(m-n-1)^0-12E_max
      =14m^2-124mn+38n^2-51m-141n-95=:R(m,n).

For m>=9n+5 this polynomial is increasing in m, and

    R(9n+5,n)=56n^2+40n>0.

Thus the margin is strictly less than -R(m,n)/12 and is negative.
At m=10n+5 the stronger bound is

    R(10n+5,n)=198n^2+129n.

This quantitative tail bound can certify a negative finite-order
maximum after enumerating m<=10n+4, provided that maximum exceeds
-(198n^2+129n)/12. Merely proving that the untested tail is negative
would not certify a negative maximum. Nothing here bounds all orders n.
