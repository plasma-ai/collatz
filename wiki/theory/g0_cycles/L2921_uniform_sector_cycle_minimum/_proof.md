---
name: theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_proof
desc: "An explicit threshold-free sector bound, including unreduced fractions, and its ordinary-cycle minimum consequence."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-31T21:28:12Z
---

# theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_proof

***

All logarithms without a subscript are natural. Put alpha=log_2(3).
It is irrational, since a positive power of two cannot equal a positive
power of three. Also log2>2/3, for example from the positive series
log2=2 sum_(j>=0) 1/((2j+1)3^(2j+1)).

## The infinite range

For n>=2^65536,
[[theory/g0_cycles/L2919_explicit_one_sided_log_bound/_index|L2919]] gives

    Lambda>(37/42) exp(-12288) n^(-14/3).

Since 18432 log2>12288 and 37/42>1/2, this is strictly greater than
2^(-18433)n^(-14/3). Every hypothesis of L2919 is in the present
statement; no unspecified effective threshold is used.

## The finite range, without coprimality

Suppose 1<=n<2^65536. Define

    A=3n+2c, K=2n+c, g=gcd(A,K), p=A/g, q=K/g.

Then p/q is reduced, K<5n/2, and

    Lambda=A log2-K log3=K log2 (p/q-alpha)>0.

In particular q<=K<(5/2)2^65536. The
[[theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/_index|digit clause
of L2920]], proved by its finite continued-fraction certificate, covers
every denominator through (5/2)2^327680 and the successor digit of the
last admitted convergent. All its certified partial quotients are below
2^32; the largest is 698813. The retained checker reconstructs the
rational logarithm intervals and every digit, so a finite prefix without
the stated denominator coverage is not being used as an infinite
assertion.

If p/q is not a convergent, the contrapositive of the elementary
Legendre criterion gives p/q-alpha>=1/(2q^2). Hence

    Lambda>=g^2 log2/(2K).

If p/q is a convergent, it is an upper convergent because Lambda>0.
Writing a_next for its next partial quotient, the complete quotient
formula gives

    p/q-alpha>1/((a_next+2)q^2),
    Lambda>g^2 log2/((2^32+2)K).

Indeed its next complete quotient is less than a_next+1, and its
preceding convergent denominator is less than q. The first case implies
the second, weaker strict lower bound as well. Since g>=1, K<5n/2
and log2>2/3, both cases imply

    Lambda>4/(15(2^32+2)n)>2^(-35)/n
          >=2^(-18433)n^(-14/3).

The middle strict inequality is the exact integer comparison
4*2^35>15(2^32+2). The last one follows from n>=1. Reduction of A/K
introduces the favorable factor g^2; it does not require g=1.
Together with the infinite range this proves the first assertion.

## The minimum of an ordinary positive cycle

Let x_0,...,x_(K-1) be the odd states of a nontrivial positive integer
cycle, and let e_i>=1 be their exact valuations, with A=sum e_i.
Its minimum m is an odd integer. If it contains 1 it is the trivial
odd fixed cycle. For every other odd start from 3 through 31, exact
iteration of x->oddpart(3x+1) falls strictly below the start; the
longest such first descent takes 37 odd steps. The [evidence](evidence/_index.md)
recomputes all fifteen trajectories. A minimum of a cycle cannot have
such a descent, so m>=33.

Multiplying the K literal rows yields

    A/K=(1/K) sum_i log_2(3+1/x_i).

Consequently

    3/2<log_2(3)<A/K<=log_2(3+1/m)
       <=log_2(100/33)<8/5.

The endpoint comparisons use 2^3<3^2 and
100^5<2^8*33^5. Define the integer coordinates

    n=2K-A, c=2A-3K.

The preceding strict slope bounds give n>=1 and 0<c<n/2. They
also give n<K. The corresponding positive logarithm is

    Lambda=A log2-K log3
          =sum_i log(1+1/(3x_i))<K/(3m).

The first assertion therefore gives

    2^(-18433)K^(-14/3)
      <2^(-18433)n^(-14/3)<K/(3m),

which rearranges to m<(2^18433/3)K^(17/3). Primitivity or coprimality
of the totals is unnecessary for this implication.

## Integrality, controls and scope

The logarithm estimate is an arithmetic statement about integer
coefficients. In the cycle consequence, one actual closed orbit supplies
both the product identity and its minimum. Ordinary integrality enters
when the finite descents force m>=33; a positive rational cycle need not
have that minimum restriction. The rational cycle (5,11)/7, with word
(1,3), illustrates the difference.

For positive 3x-1 cycles the corresponding defect is
sum log(1-1/(3x_i))<0, outside the one-sided hypothesis. Multiplier five
requires log5 in place of log3. The literal controls through 5 and 17
for 3x-1, and through 13 and 17 for 5x+1, are preserved by the
evidence. Negative 3x+1 cycles are outside the positive-source premise.
No cycle exclusion, period bound or global maximum estimate follows
from the minimum bound alone.

**Verification record.** Complete author argument with exact executable
finite certificates. It inherits the author standing of L2919 and the
finite certificate of L2920; no external effective-measure theorem,
independent review or Lean verification is a premise.
