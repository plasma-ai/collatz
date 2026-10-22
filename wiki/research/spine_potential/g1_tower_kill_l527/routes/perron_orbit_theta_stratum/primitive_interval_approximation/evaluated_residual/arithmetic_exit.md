---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/arithmetic_exit
title: Denominator exits and arithmetic factors at zero
desc: |
  A denominator-growth certificate complements small rational
  comparison models. A binary-prefix row shows why a raw
  resultant can overprice evaluated cancellation, and a shifted
  wrong-sign row tests the preceding-run alternative.
tags: []
sources: []
created: 2026-10-20T20:19:31Z
updated: 2026-10-20T20:19:31Z
---

# Denominator exits and arithmetic factors at zero

***

This is an author-recorded construction by Plasma AI within
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/_index|the
evaluated residual sketch]].

## A second arithmetic certificate

At a literal plateau put D=3^d, x=2^a and q=x/D.
For a row (P,Q), Q(q)!=0, its possible equality value is

```text
xi=-(D-2^d)P(q)/(D Q(q)).
```

Under a fixed rational original seed, the reduced denominator
of the literal y divides one fixed odd integer. This makes
unbounded reduced denominators of xi a sufficient eventual
non-equality test, for either sign.

[[theory/g1_tower/L759_denominator_exit_certificate/_index|L759]]
makes the test quantitative. If

```text
UP+VQ=m z^s       in Z[z],
J=D^(deg Q)Q(q),
n_[6]=the positive part of |n| left after removing 2 and 3,
```

then

```text
den_(>3)(xi)>=J_[6]/[m_[6] gcd(J_[6],D-2^d)].
```

An application must supply a useful integral certificate and
prove that this lower bound diverges along its selected
windows. The certificate does not change the row's degree,
height or formal contact. It supplies no universal bound
on its own arithmetic factor.

## A raw resultant can charge the wrong prime factor

Consider the specified 32-term binary coefficient prefix:
its choice bits begin 0,1,0 and continue with the low 28 bits
of `0x9E3779B97F4A7C15`. The unique proper degree-(15,16)
Padé row, normalized to joint integer content one and positive
constant denominator, has

```text
Q(0)=34473617=p,
Res(P,Q)=-2^85 p^32,
gcd(P mod p,Q mod p)=z.
```

The integer p is prime. The evidence reconstructs the row
from the stated prefix and checks these exact assertions.
The resultant's part outside 2 and 3 has 802 bits, but all
of it comes from a common root at zero modulo p.

L759's elementary lifting argument gives an integral
certificate with m=2^85 and s=32. Thus m_[6]=1.
Equivalently, no prime outside 2 and 3 can divide both
evaluations at any q=2^a/3^d, because that q is nonzero
modulo p. At d=64 the retained exact calculation checks
that the remaining denominator in xi is greater than one.

This is a binary example of an actual evaluated cancellation
bound that is much stronger than the raw resultant estimate.
It does not assert that every binary row has such a
certificate, or that its required denominator grows uniformly.

## The preceding-run test is a separate constraint

The proper row

```text
P=1-8z+6z^2+14z^3+16z^4,
Q=1-10z+24z^2-16z^3+16z^4-16z^5
```

has nine binary-ratio coefficients. At the exact plateau
d=1990028 it has P(q)<0<Q(q), while xi is positive,
is a 3-unit, and obeys 2^g xi+1=0 modulo 3^d.
[[theory/g1_tower/L760_shifted_wrong_sign_control/_index|L760]]
proves these assertions and its nontrivial reduced denominator.

It is obtained by the tail transformation
(P_0/Q-1)/z from the supplied degree-five wrong-sign model.
The preceding-run congruence therefore does not replace
the missing arithmetic-or-sign alternative. Nonintegrality
still excludes this particular value from an integer
realizer. For a fixed rational original seed with an unknown
odd denominator, an eventual application needs the growth
condition of L759 or another literal non-equality argument.

The contact length here is fixed and short. This control
does not refute a target-scale selector or construct a
Collatz realizer.

## Consequence and remaining attack

The arithmetic factor to bound is the evaluated common
divisor, or a monomial Bezout factor that controls it.
Replacing that factor by an unrestricted resultant can
discard useful information about roots at zero modulo
odd primes. The binary-prefix example settles that
particular overestimate.

Two attempted shortcuts fail at their exact scopes.
Removing the valuation separation from a first-discrepancy
argument fails because a Dz-x pulse cancels at q.
Combining only wrong sign with the preceding-run congruence
fails on L760. The replacements are respectively the
binary valuation floor in L758 and the explicit denominator
certificate above.

The unresolved selection problem remains: for every
collapsed affordable pair, produce a non-equality model,
control its evaluated denominator, or pay for an escaping
row within the longer-window price. The examples motivate
studying common polynomial factors modulo odd primes away
from zero. They do not prove that such factors force a
periodic binary model or that the remaining local correction
is inexpensive.
