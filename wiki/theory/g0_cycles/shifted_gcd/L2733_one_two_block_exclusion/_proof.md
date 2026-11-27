---
name: theory/g0_cycles/shifted_gcd/L2733_one_two_block_exclusion/_proof
title: "Closing the one- and two-block classes"
desc: "Author-recorded argument for L2733, with its hypotheses and limitations."
tags: []
sources: []
created: 2026-10-27T10:24:13Z
updated: 2026-10-27T10:24:13Z
---

# Closing the one- and two-block classes

***

Write alpha=log_2(3), lambda=E-K alpha and F=1/(1-2^(-lambda)). The elementary
inequality 1/(1-exp(-x))<1+1/x for x>0 gives

    F < 1+1/(lambda ln 2).

The only imported infinite-range input is L328's explicitly qualified bound
|alpha-p/q|>1/(360q^(143/10)). Thus lambda>1/(360K^(133/10)), and ln 2>9/13 gives
F<1+520K^(133/10). The published Rhin input is not re-derived in this argument.

## Exact finite-range logarithm certificate

The evidence evaluates 400 terms of

    ln((1+z)/(1-z))=2 sum_(j>=0) z^(2j+1)/(2j+1)

at z=1/3 and z=1/2. The omitted positive tail is bounded by
2z^801/(801(1-z^2)). Rational division brackets alpha to width less than
10^-240. At each continued-fraction step a quotient is accepted only if both
endpoints have the same floor; reciprocation reverses endpoints. Extraction
continues until a convergent denominator is at least 10^99. Every next partial
quotient required for a smaller denominator is at most 55.

For a convergent p/r the exact complete-quotient error formula gives
|alpha-p/r|>1/((a_next+2)r^2)>=1/(57r^2). The elementary convergent criterion
says a nonconvergent has error at least 1/(2r^2). After reducing E/K, multiplying
by K gives the following unconditional finite-range interface:

    K<10^99  =>  |E-K alpha|>1/(57K),  F<1+83K.

The latter uses 57/ln 2<83. This certificate does not assert a bound on all
partial quotients of alpha.

## One block

For w=1^(K-1),(1+A), exact H=A, T_0=2^(K-1), tau=1 and d=D.
If D<=2^A-1 then

    2^A(2^K-1)<=3^K-1,
    0<lambda<1/((2^K-1)ln 2).

This contradicts the qualified logarithm bound for K>=97. The exact base and
monotonicity comparisons are

    [9(2^97-1)]^10 > (360*13)^10 97^133,
    98^133 < 2^10 97^133.

The left exponential grows by more than a factor two per step; the polynomial
ratio decreases. For K=1,...,96, check the least A>=1 with 2^(K+A)>3^K.
The difference D-(2^A-1)=2^A(2^K-1)-3^K+1 increases strictly with A, so these
96 cases cover every A. Equality occurs only at K=A=1. Applying this arithmetic
to A=E-K gives D>=2^(E-K)-1 for any positive word, independently of its order.

## Two blocks

Let K=a+b and E=K+A+B. Set t_A=(2^A-1)/M, t_B=(2^B-1)/M, and

    U=3^b t_A+2^(b+A)t_B,
    V=3^a t_B+2^(a+B)t_A.

The two block-start T's are 2^(a-1)U and 2^(b-1)V. Direct elimination gives

    2^(a+B)U-3^b V=D t_B,
    2^(b+A)V-3^a U=D t_A.

Since gcd(t_A,t_B)=1 and D is prime to six, gcd(U,V)=tau and d=D/gcd(U,V).
For A=B=H and a!=b, elimination additionally yields
 tau | 3^|a-b|-2^|a-b|; this special relation is not used as a uniform estimate.
L2732 gives rho<2F 2^(-5K/13).

For 36<=K<10^99, the finite-range interface makes 2F<168K. The exact checks
2^180>(336*36)^13 and 37^13<2^5 36^13 prove rho<1/2 throughout this range.
For K>=320 the qualified infinite interface gives 2F<1042K^(133/10). The checks

    2084^130 320^1729 < 2^16000,
    321^1729 < 2^50 320^1729

prove rho<1/2 for this entire tail by the decreasing polynomial ratio. The
ranges overlap. Since M/(2^(H+1)-3)>1/2, this implies the stated d bound for K>=36.

For K<=35 the remaining mean range gives A+B<K. The exact evidence checks all
40,807 quadruples in this finite domain with H>=2 and D>0. Every one has
D/gcd(U,V)>=2^(H+1)-3. The equality quadruples are (3,3,2,2) and (5,5,3,3),
repeated one-block words. The finite enumeration also checks the displayed
elimination identities and the integer-power version of the cyclic bound.

This proves the two-block statement only in its declared mean range. Words of
mean at least two have a phase at most one and cannot refute the global target,
by L2731. The one- and two-block conclusions do not classify arbitrary words.
All new deductions and the finite computations have author standing only.
