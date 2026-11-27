---
name: theory/g0_cycles/nonlinear_supported_generation/L9112_bounded_changed_clock_exclusion/_proof
desc: "Exact carry extrema bound the forced source value; direct descent checks close the stated finite domain."
tags: []
sources: []
created: 2026-10-28T17:30:58Z
updated: 2026-10-28T17:30:58Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9112_bounded_changed_clock_exclusion/_proof

***

Write T_u(x)=(3^l x+C_u)/2^A and T_v(z)=(3^h z+C_v)/2^B.
The matching equality in the statement gives E x=F, where

    E=2^A 3^h-2^B 3^l,
    F=2^B C_u-Q 2^A C_v+2^(A+B)t-2^A 3^h s.            (1)

All positive words of length l and total A have exact carry extrema

    c_min(l,A)=3^l-2^l,
    c_max(l,A)=(1+2^(A-l+1))3^(l-1)-2^A.               (2)

Indeed the carry is the sum of 3^(l-1-i)2^(prefix_i). Each prefix is
between i and A-l+i for i>=1. Putting all excess exponent in the last
letter attains all lower bounds simultaneously; putting it in the first
attains all upper bounds simultaneously. Summing the geometric series
gives (2), including length one.

The first two terms of F are monotone in the two carries. Hence their
maximum absolute value occurs at one of the two opposite corners of
the rectangle of extrema. The remaining terms have maximum absolute
sum (Q-1)(2^(A+B)+2^A 3^h), with the signs chosen independently. Thus

    |F| <= max(|2^B c_min(l,A)-Q 2^A c_max(h,B)|,
               |2^B c_max(l,A)-Q 2^A c_min(h,B)|)
            +(Q-1)(2^(A+B)+2^A 3^h).                  (3)

The bound is exact over the unrestricted word and offset domain, though
only its upper-bound direction is needed. Restricting to actual branch
validity or odd integer boundaries can only reduce that domain.

The retained checker enumerates every 1<=A<=39, 1<=B<=40-A,
1<=l<=A, 1<=h<=B, omitting E=0. For each j there are 111720 parameter
quadruples. Applying (3)/|E| gives maxima

| j | Maximum bound for |x| | Strict integer ceiling |
| --- | --- | --- |
| 1 | 138779331509/21459 | 6467186 |
| 2 | 278097652541/21459 | 12959488 |
| 3 | 556734294605/21459 | 25944094 |

Each maximum is at (l,A,h,B)=(1,10,13,29). These are exact rational
calculations. They prove the claimed uniform height bound through the
complete finite reduction, not through sampling words.

For every odd n from 3 through 25944093, the checker directly follows
ordinary odd iterates until the first value below n. All 12972046 starts
pass, using 45295329 odd steps. The longest initial descent takes 184
steps, from 20638335; the largest intermediate odd integer is
102098975067917, reached while testing 19638399. Python integers avoid
overflow. A guard that fails after 10000 steps prevents an uncompleted
trajectory from being booked as success. No cached descent table is read.

Strong induction, with base 1, now proves that all positive odd integers
below the ceiling reach 1. A state of a nontrivial ordinary positive cycle
cannot do so. Combining this with (1)-(3) proves the exclusion. The
argument is specific to the literal ordinary iteration used in the
descent check; word algebra alone would also apply to other multipliers
and does not exclude their retained cycles.
