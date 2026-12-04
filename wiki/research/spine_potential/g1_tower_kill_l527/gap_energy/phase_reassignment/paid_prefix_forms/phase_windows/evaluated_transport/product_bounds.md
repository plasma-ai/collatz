---
name: research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/product_bounds
desc: Exact two-channel product cancellations and a sufficient clearing bound, with no primitive-height ceiling.
tags: []
sources: []
created: 2026-10-28T21:07:58Z
updated: 2026-10-28T21:12:46Z
---

# research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/product_bounds

***

Put t=2/q, q in {3,5}, e(s)=floor(s^2/4), and c_s=t^e(s).
For A(Y)=sum a_j Y^j define

    Q_j=a_j t^(-floor(j^2/4)),
    tau A(Y)=sum a_j t^(-floor(j/2))Y^j.

For s>=deg Q, subtraction of exponents gives

    sum_j Q_j c_(2i-j)=c_(2i) A(t^(-i)),
    sum_j Q_j c_(2i+1-j)=c_(2i+1) tau A(t^(-i)).

The valid multiplication rule is
tau(E(Y^2)B)=E(Y^2/t) tau B. Fixing linear polynomials does not make
them multiplicative factors: tau((1-Y)^2)=1-2Y+t^(-1)Y^2.
The exact exponent identities, rather than a finite sample, prove these
statements. The evidence checks 264 instances with rational signed
coefficients at q=3 and 5.

## An explicit product family

Set r=2L, m=2a, a>=ceil(3L/2), and

    A(Y)=prod_(i=a..a+L-1)(1-t^i Y)
         *prod_(i=a..a+L-1)(1-t^(2i+1)Y^2).

Its degree is 3L<=m. The first product vanishes at the even convolution
nodes. Passing the second product through tau divides its quadratic
argument by t, so it vanishes at the odd nodes. Hence QF cancels
degrees m,...,m+r-1. Let P be its part below degree m.

A raw subset monomial selecting p linear and b quadratic factors, of
degree j=p+2b, has minimum and maximum exponents in Q

    E_min=a j+p(p-1)/2+b^2-floor(j^2/4),
    E_max=(a+L)j-p(p+1)/2-b^2-floor(j^2/4).

They are nonnegative in this range. To bound a raw monomial of P,
the greatest coefficient index is s=m-1. Its maximum exponent and
those of Q are at most

    E=e(m-1)+3L(L+1)/2-floor(L/2).

At s=2a-1, each selected linear index i contributes i-a+1, each
quadratic index contributes 2(i-a+1), and an additional floor(p/2)
is subtracted. Increasing p by one raises the expression by at least
one before this possible unit subtraction; increasing b raises it.
Taking all indices therefore bounds it. If j=m, that P term is absent.
The raw-envelope check covers 5,352 choices, including this boundary.
Cancellation can reduce a denominator, so no equality is inferred.

For fixed h>=1, z=2t^h and H=E+h(m-1), the multiplier q^H clears
both coefficients of

    q^h Q(z) u_0+sigma P(z).

The factor q^h is included when bounding Q's evaluated denominator.
For j>0, the raw Q exponent is at least j(a-3L/4).
Thus its absolute evaluated coefficient sum is bounded by two
binomial products with exponentially small parameters as L grows.
The P sum is bounded by that sum times the convergent positive F(z).
After enlarging a constant for the finitely many small values, the
unprimitive coefficient height is at most C_h q^(H+h).

## Exact residual price and the gap in a ceiling inference

At N=m+r=2(a+L) the first infinite residual has exact valuation

    V=e(N)-(3L^2+L)/2+(h+1)N.

For an even residual index 2i, i>=a+L, the product factor has valuation
3L(a-i)+(3L^2-L)/2. At the following odd index it has valuation
3L(a-i)+(3L^2-3L)/2-floor(L/2); the highest-degree term of the
transformed linear factor is uniquely least. The consecutive evaluated
valuation increments are

    i-L-floor(L/2)+h+1,
    i-2L+floor(L/2)+h+2,

both positive. Also Q(z) is a binary unit. The omitted infinite tail
and complete finite endpoint have valuation
K_N=e(N)+(h+1)N>V. The finite source form therefore has valuation
exactly V for either sign.

With kappa=a/L, the quadratic ratio V/H is

    (kappa^2+2kappa-1/2)/(kappa^2+3/2).

Its stationary maximum occurs at kappa=1+sqrt(5/2), approximately
1.3874. An exact comparison needs no decimal: three halves of the
denominator minus the numerator is (kappa-2)^2/2+3/4>0,
and 3/2<log2(3) follows from 8<9. This concerns
the displayed sufficient clearing and height upper bound. It cannot
give an upper bound on primitive gain: if g is the full gcd after
clearing, it is odd, and division improves the gain by log2(g).
An adequate upper bound on this refund, or a lower bound on actual
primitive height, is missing.

At h=16, m=5r/2 and even r through 64 the finite audit prices this
family and the two product variants in the evidence helper. For r=64,
the displayed family has V=14800, log2 M approximately 16519.520726,
and a clearing-gcd refund of approximately 38.582519 bits. These
values do not establish an asymptotic ceiling. The same qualification
applies to a claimed required cancellation density or to poor box
bounds for an arbitrary evaluated form.

The [evidence](evidence/main.py) uses full finite prefixes, denominator
clearing, gcd refunds, endpoints and residuals. These products remain
one tested subfamily, not a classification of signed source polynomials.
