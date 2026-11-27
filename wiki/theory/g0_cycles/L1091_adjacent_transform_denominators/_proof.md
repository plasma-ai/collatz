---
name: theory/g0_cycles/L1091_adjacent_transform_denominators/_proof
title: "Adjacent transforms recover the original denominator: proof"
desc: "Proof of the stated claim, with its exact scope and inputs."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T00:00:00Z
---

# Adjacent transforms recover the original denominator: proof

***

Use the notation and the actual quotient Q_h from
[[theory/g0_cycles/L1090_full_tail_head_nonvanishing/_index|L1090, which constructs the full-tail transform]].
In the target range K<A<2K, put A=ag,K=kg with gcd(a,k)=1 and k>=2.
For g=1 use the sole h in 1,...,K-1 with ah-ku=1. For g>=2 use
h=h_0, the inverse of a modulo k in 1,...,k-1, and h+k, with their
corresponding u and u+a. A choice of any adjacent pair in this range also
works. Here den denotes positive reduced denominator.

The all-cell multiplier is not automatically a unit. Since U acts as 3
in its conductor quotient, the exact congruence is

    I_h = 2S(1-2^u3^(-h)) rho             modulo Delta.

All denominators in this expression are units modulo Delta. For g=1,
the multiplier is a unit; this is also immediate from
`2(1-M)(1+M+...+M^(K-1))=1`. Thus I_h/Delta is an integer if and only
if rho/Delta is an integer. The reduced denominators are equal.

For g>1 the determinant of 2(1-M), when gcd(h,K)=1, is

    2^(K-g)(2^g-1),

so the coprime argument cannot simply be repeated. There is an exact
positive rational witness to losing a selected conductor factor:

    A=55, K=33, g=11, h=26, u=43,
    q=(0,1,...,31,34),
    Delta=30469736452408445,
    rho=5559064861522819,
    gcd(rho,Delta)=1,
    gcd(2^43-3^26,Delta)=23.

With S=1048576 the actual transformed starting value is

    Q_26=-1160346324254317674496/1324771150104715.

Its reduced denominator is Delta/23. This is a loss of a factor, not
an integer closure and not a counterexample to the nonvanishing lemma.
The transformation has no right to recover original integrality from
this one quotient alone.

There is, however, a complete two-quotient repair. Take consecutive
Bezout choices h,h+k and u,u+a. For g>=2 one can use h=h_0 so that
both lie between 1 and K-1. Define

    F_0=2^u-3^h,           F_1=2^(u+a)-3^(h+k).

Then gcd(F_0,F_1)=1. To prove it, any common divisor is prime to six.
The two equalities modulo that divisor imply `2^a=3^k` as well as
`2^u=3^h`. Raising the first to h and the second to k gives
`2^(ah)=2^(uk)`; since ah-ku=1, this says 2=1. The common divisor is
therefore one.

It follows, prime power by prime power, that

    den(rho/Delta) = lcm(den(Q_h), den(Q_(h+k))),

where den means the positive reduced denominator. In particular,

    original denominator one
      iff both transformed quotients have denominator one.

Each quotient is derived from the **same** actual rational point and
the same word. No finite-state coalescence or global basin hypothesis
is involved. In the displayed example the adjacent h=29,u=48 quotient
has the full denominator Delta and restores the factor lost at h=26.
