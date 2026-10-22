---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/dyadic_contact
title: Finite dyadic contact and the sign exception
desc: |
  Symmetric-square propagation gives a quadratic sign criterion.
  Two coprime periodic pulses disprove linear exact-continuation
  criteria, while a proper short approximant can have the wrong sign.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T00:00:00Z
---

# Finite dyadic contact and the sign exception

This is an author-recorded test by Plasma AI of the equality exception
in [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/_index|primitive
interval approximation]]. The consumed prefix coefficients have
c_0=1 and c_(i+1)/c_i in {1,2}. A proper rational function matching
such a prefix need not continue it indefinitely and need not have
positive value throughout (1/8,1/4).

## Quadratic contact suffices for positivity

Let F=P/Q be a reduced rational function over Q with
Q(0) nonzero, deg Q=r>=1 and deg P<r. Write F=sum a_n z^n
formally at zero and set R=r(r+1)/2. If

```text
a_0=1,   a_(n+1)/a_n in {1,2} for 0<=n<R,           (1)
```

then these relations hold for every n>=0. In particular
Q(z) is nonzero and F(z)>0 on 0<z<1/2.

Here is a direct proof with no classification theorem for recurrence
sequences. The vector v_n=(a_n,...,a_(n+r-1)) evolves by a fixed
r by r companion matrix T for all n>=0; properness ensures the
recurrence already holds from this first state. Its quadratic
monomials form an R-dimensional vector w_n with
w_(n+1)=S w_n for a fixed matrix S.

The quantity

```text
E_n=(a_(n+1)-a_n)(a_(n+1)-2a_n)
```

is a linear functional of w_n. This includes r=1, since a_(n+1)
is itself a linear functional of v_n. The characteristic-polynomial
identity for S gives a monic recurrence of order R for E_n.
Condition (1) says E_0,...,E_(R-1) are zero, so every E_n is zero.
Starting from a_0=1, each next term is the previous term or twice it.
All are positive and a_n<=2^n.

The resulting series converges for |z|<1/2 and is positive on
the positive part of that interval. Multiplying it by Q gives P
there. A zero of the reduced Q in that disk would also be a zero
of P, a contradiction. This proves the sign assertion.

Applied to an order-K polynomial row, first cancel its polynomial
gcd. Since Q(0) is nonzero, this preserves contact order over Q.
If its reduced proper denominator degree r satisfies K>=R+1,
the approximation in the main page is negative and cannot equal
a positive realizer. The statement supplies no height bound by
itself; height and formal order must still be checked after any
integer normalization.

## A quadratic delay that defeats linear continuation

For coprime integers p,q>=2, put t=2z^2 and define

```text
F_(p,q)(z)
  =(1+z)/(1-t)
    +z t^(p-1)/(1-t^p)
    +z t^(q-1)/(1-t^q).                             (2)
```

This is a proper rational function of reduced denominator degree

```text
r=2(p+q-1).                                        (3)
```

Its Taylor coefficients have the exact formula

```text
a_(2n)=2^n,
a_(2n+1)=2^n[1+1_(n=-1 mod p)+1_(n=-1 mod q)].       (4)
```

Before n=pq-1, the two indicators never both equal one.
Consequently all successive quotients through coefficient
index 2pq-2 are 1 or 2. At index 2pq-1 the quotient from the
preceding even coefficient is 3. The number of valid initial
coefficients is exactly

```text
K=2pq-1.                                          (5)
```

For completeness, the unreduced common denominator is
(1-t^p)(1-t^q)/(1-t). At a nontrivial p-th root of unity in t,
only the second term of (2) has a pole; coprimality excludes a
q-th root there. Its numerator is nonzero. The same argument
works with p and q interchanged. At t=1, multiply (2) by 1-t.
The remaining value at z=+/-1/sqrt(2) is
1+z(1+1/p+1/q), which is nonzero because 1+1/p+1/q is rational
and sqrt(2) is irrational. All these poles therefore survive,
proving (3). Each summand is proper, so their sum is proper.

Taking p=m, q=m+1 gives

```text
r=4m,    K=r^2/8+r/2-1.
```

Thus no universal linear number of initial dyadic quotients
forces the entire rational continuation to stay in that class.
This directly refutes that proposed equality-classification link.
It does not refute the positivity conclusion at shorter contact:
every summand of (2) is positive for 0<z<1/sqrt(2).

The counterfamily explains why exact continuation is too strong
a replacement for the needed sign test. It also shows that the
quadratic scale of the elementary propagation argument is real,
up to a constant factor. It is not a realizer of the infinite
residual Collatz word.

## Properness alone does not supply the sign

An exact short control is

```text
P=1-9z+16z^2-10z^3+30z^4,
Q=1-10z+24z^2-16z^3+16z^4-16z^5,
H=1+z+2z^2+2z^3+2z^4+4z^5
    +8z^6+16z^7+32z^8+32z^9.
```

The polynomials P,Q are coprime, and QH-P is divisible by z^10.
The coefficients of H have precisely the required successive
quotients, but P/Q has negative value at an actual plateau point:

```text
d=1990028,   a=3154117=floor(d log_2 3)-2,
q_d=2^a/3^d,       P(q_d)<0<Q(q_d).                 (6)
```

The evidence checks these strict signs with integers, without
floating-point logarithms or root estimates. Thus a proper row can
produce a positive approximant xi at an allowed depth, not only
at a generic real point of (1/8,1/4).
This ten-coefficient prefix is much shorter than k/d at that
depth. It refutes the unqualified properness-to-sign inference,
not a selector with the additional target-scale hypotheses.

It does not follow that xi is a literal realizer. Here the leading
coefficients of P and Q have 3-valuations 1 and 0. Formula (14)
on the main page gives v_3(xi)=1, whereas a literal integer seed
after any positive-depth run is a unit at 3. The preceding-run
arithmetic excludes equality in this wrong-sign example.

The evidence also retains a degree-eight control with eighteen
valid coefficients and a negative value. Even twice the denominator
degree is not a sufficient contact hypothesis for a uniform sign
statement on that interval.

## Consequence for the approximation sketch

The quadratic criterion certifies the low-degree equality exceptions.
It does not cover the degree scale at which the uniform window-kernel
height construction operates. In a plateau of length comparable to k,
the integer-form inequality needs a degree deficit of order k/d.
Its difficult possible rational exceptions can have degree of that
order, whereas the available contact is only O(k). A required
contact of order (k/d)^2 is unavailable when d is logarithmic in k.

The next distinction is therefore between a shorter **sign** criterion
and arithmetic selection using the literal preceding run. A linear
sign criterion would be a different statement from the refuted
linear continuation assertion; it is unproved here. The negative
controls must remain in its test set. Even a proof of that sign
criterion would still need composition with a height-controlled
selection of low-degree exceptions or two distinct evaluated rows.
It is not, on its own, the missing arbitrary-choice theorem.

The coefficients and the exact rational sign-test points for both
controls are retained in the sibling evidence's `assets/witnesses.json`.
All arguments and finite controls on this page are author-recorded.
No independent review or formalization is claimed.
