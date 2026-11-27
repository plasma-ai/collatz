---
name: theory/g1_tower/L12288_native_dyadic_profile_content/_proof
title: Every tail coefficient pays its degree and its own dyadic valuation
desc: A finite minimum over the complete power coefficients gives a native value divisor, and a supporting affine valuation profile gives an explicit stronger allowance.
tags: []
sources: []
created: 2026-10-29T11:20:00Z
updated: 2026-10-29T11:20:00Z
---

# Every tail coefficient pays its degree and its own dyadic valuation

This proves the [claim](_index.md). Write rho=2/3 and
R(z)=sum_(j=0)^4 Q_j(z)F(z)^j. Contact gives R=O(z^N).
Every coefficient is integral, so evaluation at rho converges in Q_2
and

$$
 J(C)=3^{n-1}\sum_{m\geq N}[z^m]R\,(2/3)^m.
 \tag{1}
$$

Q_0 contributes no term in this tail. A term from q_(j,a)z^a F^j
has l=m-a>=n because a<=n-2 and m>=2n-2. Its valuation in (1)
is at least m+v_2([z^l]F^j). For a fixed l>=n, the smallest
possible m is max(N,l). It is allowed: choose a=N-l when l<=N,
and a=0 when l>=N. Consequently every summand in (1) has
valuation at least mu_n. This proves the divisor, and if mu_n is
infinite the tail is zero.

For a finite certificate, any coefficient whose index l exceeds a
known candidate mu contributes valuation at least l>mu, since
the power coefficients are integers. Coefficients of F through
degree mu therefore suffice to compute all possible competitors.
No later part of the source is replaced by an assumed zero tail.

## An affine valuation profile

Suppose v_2(c_l)>=gamma*l-b whenever c_l is nonzero, with
gamma,b>=0. Every product contributing to [z^l]F^j has
valuation at least gamma*l-jb. Summation can increase that
valuation but cannot decrease it. Thus the term at degree m in
(1), from a<=n-2, has valuation at least

$$
 m+\gamma(m-a)-jb
 \ \geq\ N+\gamma n-4b.
$$

All valuations are integers, which gives the stated ceiling.
Independently, integrality of all the coefficients gives the floor N.

For an infinite nonpolynomial series, let gamma_* be the lower
limit of v_2(c_l)/l along its nonzero coefficients. For any
0<=gamma<gamma_*, finitely many initial coefficients can be
absorbed in b, giving

$$
 v_2(J(C))\geq N+\gamma n-O_{F,\gamma}(1).
 \tag{2}
$$

If gamma_*=0, the basic floor N still applies. The assertion does
not presume that a literal tape has a uniform even density.

## The original absolute value and the integer consumer

For nonnegative c_l, contact at the first n coefficients determines
Q_0=-[sum_(j>=1)Q_jF^j]_(<n). At the positive real number rho,
each truncated power sum is at most max(1,S_(n-1))^4, and
rho^a<=1. For C>=1, C^j<=C^4. Therefore, writing q for all
coefficients of Q_1,...,Q_4,

$$
 |J(C)|\leq 3^{n-1}
 \bigl(C^4+\max(1,S_{n-1})^4\bigr)\,\|q\|_1.
 \tag{3}
$$

The same integer C is used in (1) and (3). If J(C) is nonzero
and the right side of (3) is less than 2^mu_n, an integer with
the proved divisor lies strictly between zero and that divisor,
which is impossible. No content has been divided out of the
original polynomial, and all of Q_0 is paid in (3).

## Controls and limits

For the native positive cycle F=1/(1-2z), one may take gamma=1,
b=0, so the bound is 3n-2. It is attained at n=3,N=4,C=3 by

$$
 \begin{aligned}
 Q_0&=1+3z+4z^2,& Q_1&=-1-z,\\
 Q_2&=-z,& Q_3&=z,& Q_4&=0.
 \end{aligned}
$$

Substitution verifies contact, and the original image is
(43,-15,-6,6,0), with J(3)=-128. This is equality with the
divisor, not an escaping contradiction. Later exact cycle roots
are preserved.

For the negative-source cycle F=1/(1-2z^2), the profile is
gamma=1/2; its source is C=-9, outside the positive-C consumer
as stated. Bounded odd coefficients have only the profile gamma=0
and receive no growing gain. The valuation argument is not
specific to multiplier three. A prospective price of size
2^(gamma*n+o(n)) would leave base margin 2-log2(3) in this
consumer, and 2-log2(5)<0 for the five-map analogue.

The missing price bound is not a consequence of this divisor.
For example, a very large single even block can have small
coefficient valuation but large odd part. Its integral correction
and the choice of an escaping class still require separate control.
