---
name: theory/g1_tower/L3444_parameter_polynomial_suppliers/_proof
desc: An explicit coefficient count, common-factor contraction and bounded-digit counterexample separate size from root escape.
tags: []
sources: []
created: 2026-10-26T23:45:00Z
updated: 2026-10-26T23:45:00Z
---

# theory/g1_tower/L3444_parameter_polynomial_suppliers/_proof

***

## The same original bank

For d_j=4j+5+(j mod 2), g_j=1, write U_j=S_(j+1)-5. The reset clocks give

    T_(2k)=8k^2+17k,       U_(2k)=8k^2+15k,
    T_(2k+1)=8k^2+25k+11, U_(2k+1)=8k^2+23k+10.

Put f=-243rho=sum_j 2^T_j/3^U_j. Substitution of h=2^8/3^8 shows

    9f=F(h),
    F(X)=sum_(k>=0)6^k(9X^(k^2+2k)+8X^(k^2+3k+1)).

The two exponent sequences are strictly increasing and disjoint. Through
degree L all coefficients are bounded by C_L=17*6^floor(sqrt(L)). They are
integers, so both the formal series and its dyadic evaluation are defined.
The real evaluation also converges, but it is a different use of the same
series; its positivity does not identify its dyadic value as a rational.

## The coefficient count

Let L=floor(9D/5)+1, n=D+1, m=L-D-1=floor(4D/5), and r=n-m. For an
integral polynomial Q of degree at most D, define P to be the degree-D
truncation of QF. The assertion QF-P=O(X^L) is m integral linear equations
in the n coefficients of Q. Every matrix entry has absolute value at most
C_L.

Put A=2nC_L+1 and B=A^4. Map the (B+1)^n coefficient vectors in
{0,...,B}^n to their m constraint values. Each output coordinate lies in
an interval of at most 2nC_L B+1 integers. Since 4r>m,

    (B+1)^n > A^(4n) > A^(5m) >= (2nC_L B+1)^m.

Two vectors have the same image. Their nonzero difference gives Q with
coefficient norm at most B and P with coefficient norm at most
K=nC_L B. In particular

    log2 K=O(sqrt(D)+log D).

This proves the existence of one small coefficient vector only. It gives
no sign, residue class or second independent evaluation.

## Removing a common zero evaluation

If P(h)=Q(h)=0, the primitive polynomial R(X)=6561X-256 divides both
P and Q in Z[X]. This follows from rational polynomial division and the
primitive-factor form of Gauss's lemma, or by successively comparing
coefficients using gcd(6561,256)=1. Divide both polynomials by R, repeating
as needed. Their degrees decrease, so this process ends. The formal order
of QF-P remains at least L because R has nonzero constant term.

For any integral polynomial C, choose a coefficient c_i of maximum absolute
value. The coefficient of X^(i+1) in RC is 6561c_i-256c_(i+1), with the
out-of-range coefficient zero. Hence

    ||RC||_infinity >=6305||C||_infinity.

All divisions decrease the coefficient bound, keep integrality and leave Q
nonzero. The final evaluated pair is nonzero. This operation removes a
common rational zero, not the different relation P(h)=-2187M Q(h).

## Evaluation and full content

Use the original degree bound D also after any division. The integers

    a=6561^D P(h), b=9*6561^D Q(h)

satisfy v2(a-bf)>=8L. The difference can be zero; its valuation is then
infinite. Since 0<h<1,

    H=|a|+243|b|
       <=2188 K*6561^D/(1-h)
       <2^12 K*6561^D.

Thus, with alpha=log2 3,

    8L-log2 H
       >(72/5-8alpha)D-O(sqrt(D)+log D) -> infinity.

The leading coefficient is positive since 3^5<2^8. If g=gcd(a,b), dividing
both entries by g and subtracting v2(g) from the guaranteed precision
increases the margin by log2(g)-v2(g). No odd evaluated content is lost.

More generally the same count works for any integral series whose maximum
coefficient through L has logarithm o(L). For pairs satisfying the same
degree and cancellation conditions and coefficient norms at most 2^D, the
evaluation estimate gives the useful sufficient margin

    8L-log2 H > (72/5-8alpha-1)D-12 >3D/5-12.       (1)

Neither existence statement excludes vanishing at the original bank.

## A bounded positive series on the root line

Set u_0=-2187 and choose c_j as the residue of u_j modulo 256 in
{0,...,255}; let u_(j+1)=6561(u_j-c_j)/256. Every u_j is a negative integer.
With C(X)=sum_j c_j X^j, telescoping gives

    -2187=sum_(j<N)c_j h^j+h^N u_N.

The last term tends to zero in Q_2 because its valuation is at least 8N.
Consequently C(h)=-2187 dyadically. In the real numbers C(h)>0, since its
coefficients are nonnegative and c_0=117.

The formal series C is not rational. Otherwise a reduced rational function
representing it is analytic on the real interval |X|<1 because its Taylor
coefficients are bounded. Its reduced denominator therefore cannot vanish
at h. Evaluation of the formal identity at h in either the real or dyadic
field gives the same rational value, contradicting the two signs.

Apply (1) to any P,Q for C with coefficient norms at most 2^D. The evaluated
integer a+243b equals 6561^D(P(h)+2187Q(h)). It is divisible by 2^(8L),
while its absolute value is at most H<2^(8L) when D>20. Therefore it is zero.
Every such evaluation lies on the bank-one root line, so these evaluations
have rank at most one. The count and common-factor division above provide
nonzero evaluations in this body for all sufficiently large D: its bounded
coefficients give log2 K=O(log D)<D eventually.

The control is a counterexample to a generic analytic nonvanishing
implication. It is not asserted to satisfy any Collatz reset recurrence.
The actual 3x+1, 3x-1 and 5x+1 cyclic controls remain separate requirements
of the whole-target construction.
