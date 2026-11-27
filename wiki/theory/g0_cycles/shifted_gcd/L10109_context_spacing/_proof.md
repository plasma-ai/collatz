---
name: theory/g0_cycles/shifted_gcd/L10109_context_spacing/_proof
title: "Context spacing for ordinary cyclic phases \u2014 proof"
desc: "Exact scope and argument for the author-recorded claim."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Context spacing for ordinary cyclic phases — proof

***

Write M=2^delta-1 and c_e=(2^(e-1)-1)/M. Subtracting two rows
2^e U'=3U+d c_e gives U'-V'=3(U-V)/2^e. Induction over a common
prefix proves divisibility by 2^(sum e). When e-1>=r, c_e=-1/M
modulo 2^r, so all such next exponents give one capped input residue.
The identity 3M U-d=2^(e-1)(2M U'-d), with the last factor odd,
also proves that the exact next exponent is unique for an ordinary input.

For the return map, its ordinary domain is

    u=2^(t+5)z, z odd, 3^t z=-1 modulo eight.

It fixes u modulo 2^(t+8). Common return letters therefore give the
sum of t+8 bits. If t+5>=r, every such input is zero modulo 2^r,
so all remaining letters form one capped leaf. Define f_A(0)=1.
At depth r>0, each t in A with t+5<r contributes one leaf when
r<=t+8, and f_A(r-t-8) otherwise. If any t in A has t+5>=r,
all of them together contribute one further leaf. This finite recursive
description defines f_A and covers all allowed futures.

Two distinct positive integers in [1,2^r] cannot be congruent modulo
2^r. Distinct phases of a least-period cycle are distinct because the
exact map is deterministic. Thus N(2^r)<=f_A(r). If every phase is at
least an integer F>=2, order them increasingly and place each available
rank at the earliest permitted dyadic shell. This yields

    sum_i 1/(8u_i-1) <= f_A(1)/(8F-1) + sum_(r>=2) a_r/b_r,
    a_r=f_A(r)-f_A(r-1), b_r=8*max(F,2^(r-1)+1)-1.

The proof uses cumulative counts, not separate simultaneous saturation
of all shells. In the full alphabet, f(r)=1 for r<=16, f(17)=2,
f(18)=3 and f(r)=4+sum_(w=19)^(r-1)f(r-w) for r>=19. For the binary
alphabet, f(r)=1 for r<=18 and the stated capped recursion applies;
from r>=23 it is f(r-21)+f(r-22). Both are bounded by
16*(6/5)^r. For the full alphabet the missing geometric tail absorbs
the constant four, since sum_(w>=19)(5/6)^w<1 and
16*(6/5)/((6/5)-1)>4. The binary recurrence is smaller.
Consequently truncating the reciprocal sum through r=800 leaves at
most 4*(3/5)^801/(1-3/5).

The shifted q5, q13 and q47 cyclic controls are respectively
(4,6,9), (16,24,36,54,81), and (8,12,18,27), with exponent words
(1,1,3), (1,1,1,1,4), and (1,1,1,4). Their first adjacent pairs
attain common-prefix spacings 2, 8 and 4. Subtracting rows for any odd
multiplier gives the same dyadic congruence, so the sign-changed and
multiplier-five cycles are preserved. Spacing alone excludes no such
cycle; the more specific logarithmic estimates use the stated positive
return maps.
