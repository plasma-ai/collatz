---
name: theory/models_computation/annular_gluing/L9293_bounded_digit_descent/_refutation
title: "A parameterized digit-descent counterfamily"
desc: "The positive residues of -8/17 have unbounded admitted lengths while all fifteen divided and shifted children exit in at most one step."
tags: []
sources: []
created: 2026-10-28T05:27:32Z
updated: 2026-10-28T05:27:32Z
---

# A parameterized digit-descent counterfamily

***

For the partial map in the statement, the rational point c=-8/17 has
the admitted period 01: its next point is -9/17, and the following point
is c. A word of R admitted steps is determined by the initial residue
modulo 8^R. Let y_k be the least nonnegative residue of c modulo
8^(2k). It is positive and divisible by 8; it follows (01)^k, so
R(y_k)>=2k.

For k>=2 its rounded children floor(y_k/8) and ceil(y_k/8) coincide
at z_k. Modulo 8^(2k-1), z_k=-1/17. This has residue 7, and
(9*(-1/17)+1)/8=1/17 has residue 1. Thus R(z_k)=1.
Even this single division cannot have a constant additive loss.
The numerical bound with loss 3 already fails at y=1927: its length
is 5 and the children 240,241 have maximum length 1.

For the fifteen operations in the claim, let r_h be the residue of c
modulo 8^h and form c_(h,d)=(c-r_h)/8^h+d. The exact finite table is

| h | c_(h,-2) | c_(h,-1) | c_(h,0) | c_(h,1) | c_(h,2) | admitted lengths in that order |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | -35/17 | -18/17 | -1/17 | 16/17 | 33/17 | 0,0,1,1,0 |
| 2 | -49/17 | -32/17 | -15/17 | 2/17 | 19/17 | 1,1,0,0,0 |
| 3 | -38/17 | -21/17 | -4/17 | 13/17 | 30/17 | 0,0,0,0,0 |

For k>=3 the integer children floor(y_k/8^h)+d agree with these
rational images modulo at least 8^2, and therefore have exactly the
displayed lengths. They are positive and y_k>=1536: indeed
17y_k+8 is a positive multiple of 8^(2k), so
y_k>=(8^(2k)-8)/17. For any proposed K choose k>=3 with 2k>K+1.
Then R(y_k)>K+max R(child), refuting the statement.

These are finite actual positive integer words. The rational center is
used to construct their residues, not as a substitute orbit. The original
odd Collatz sources are m_k=2y_k-5. This does not refute every digit
operation or settle arbitrary mixed-block survival. Retaining the lost
carry gives the open coupled recursion in the
[[research/models_computation/annular_gluing/coupled_payment/return_interactions|interaction analysis]].
