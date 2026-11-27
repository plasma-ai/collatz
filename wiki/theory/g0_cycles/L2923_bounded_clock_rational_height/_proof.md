---
name: theory/g0_cycles/L2923_bounded_clock_rational_height/_proof
desc: "An irrational-rotation choice of two run counts gives closed rational cycles with tiny reset, bounded clocks and exponential height."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2923_bounded_clock_rational_height/_proof

Write P=(1,2), E=(2), p=(9/8)^r, q0=(3/4)^t and
Lambda=t log(4/3)-r log(9/8)>0. The rational fixed point is

    m=6(1-q0)/(1-exp(-Lambda))-5.                  (1)

When m>1, P strictly increases its boundary value and E strictly
decreases it. Each P's intermediate exponent-one state exceeds
both of that P's boundary values. Thus m is the global minimum,
and the last P's intermediate state is the global maximum

    M=(3/2)(9/8)^(r-1)(m+5)-7.                   (2)

The positive word formula gives an odd numerator over the odd
conductor 2^(3r+2t)-3^(2r+t) at every phase. Its literal equations
therefore have exactly the displayed two-adic valuations. The
unique cyclic run of at least two twos has length t+1; its unique
location proves primitivity for r,t>=1.

## Choosing an infinite family

Choose an integer L>=max(B,33) with 1/L<epsilon. The number

    theta=log(9/8)/log(4/3)

is irrational: a rational equality theta=a/b would give
3^(2b+a)=2^(3b+2a), impossible for positive a,b. Also theta<1/2,
by 243<256.

The fractional parts of r theta meet every open subinterval of
(0,1) at arbitrarily large positive r. For completeness, the
pigeonhole argument supplies a positive multiple with distance
less than any prescribed eta from an integer. Its successive
multiples run around the circle in one direction with mesh below
eta. Applying this to the circle translated by any starting
r0 theta gives a hit after r0 in the specified interval. Taking
arbitrarily large r0 proves the assertion.

Consequently there are arbitrarily large r with t=ceil(r theta)
and

    1/(2L)<Lambda<1/L.

Take them sufficiently large that q0<1/4, t<r/2 and r>=6.
For 0<Lambda<1, the elementary inequalities
Lambda/2<1-exp(-Lambda)<Lambda imply from (1)

    L<(9/2)L-5<m<24L-5<24L.                       (3)

The initial L in (3) uses L>=33. Thus C=24L works independently
of r. Formula (2) gives M/m>(9/8)^(r-1). Since
K=2r+t<(5/2)r and r>=6, one has r-1>K/3. This proves the
exponential height assertion. Exponential growth in K with m in
the fixed interval (3) exceeds every polynomial in K and m.

## Clocks and the complete reset

For any descent state x, the next exponent is two. With
v=3(x+1)/2 and l=(v-1)/2^q, the identity
3x+1=2(v-1) forces q=1. The word has no consecutive ones,
so s=v2(l+1) is one or two. Its next descent coordinate is

    v'=3^s t0,   t0=(l+1)/2^s,
    v'=3^s(v+2^q-1)/2^(q+s).                     (4)

Here l is the next physical odd state. By (3),
t0>=(m+1)/4>1. Thus even the archimedean lower bound on the
terminal clock quotient is satisfied.

Multiplying (4) over the closed cycle telescopes v'/v. The physical
word on one segment is (q+1,1^(s-1)), hence sum s=K and
sum(q+s)=A. Therefore

    product_resets (v+2^q-1)/v=2^A/3^K=exp(Lambda).

This is the raw reset ratio; dyadic normalization does not alter
it before the possible normalization division is accounted for.
Its total logarithm is less than epsilon.

## Where ordinary integrality fails

If the beginning and end of the P^r run were ordinary odd integers,

    8^r(x_end+5)=9^r(m+5)

would force 2*8^r to divide m+5. For sufficiently large r this
contradicts m+5<24L from (3). Retain only these r in the infinite
family. Thus none is an ordinary cycle. This argument uses no
effective logarithm estimate and no imported cycle exclusion.

The failure concerns replacing ordinary arithmetic by positive
rational closure, small reset and bounded clocks. It does not
refute a theorem using actual integer endpoint spacing, integral
run quotients or a full source conductor. The signed and
multiplier-five controls in the evidence remain intact.

**Verification record.** Complete author derivation with exact
finite controls. The finite tests illustrate (1)-(4); the
irrational-rotation argument proves the infinite quantifier.
No independent or Lean standing is asserted.
