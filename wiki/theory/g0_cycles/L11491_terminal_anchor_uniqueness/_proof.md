---
name: theory/g0_cycles/L11491_terminal_anchor_uniqueness/_proof
title: "All-scale uniqueness of a terminal input anchor \u2014 argument"
desc: "Author-recorded argument, precise premises, and exact computational reduction."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# All-scale uniqueness of a terminal input anchor — argument

***

## Reduction to two powers

Use `P,S` in the statement. Two distinct qualifying anchors give

    x+a=G*s*2^e*3^f,  x+b=G*t*2^u*3^v,

where `s,t in S`, `G` is 2,3-smooth, `G` divides `|a-b|<=135`, and
`min(e,u)=min(f,v)=0`. If all remaining exponents are on one side, or
one of the two opposed exponents vanishes, one side is at most `135*137`;
in particular `x<=18630`. Otherwise exchange the sides to obtain

    s*2^e-t*3^f=c, e,f>=1, 0<|c|<=135, gcd(c,6)=1.

## Published input and exponent bound

[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Bugeaud–Laurent's
Theorem 3 supplies the p-adic bound]]. The source is the published 1996
J. Number Theory paper, Theorem 3, page 4 of its held author rendering.
The statement and setting on pages 2–4, including the printed theorem page,
have been checked; its published proof is imported, not rederived here.

Specialize to `p=3`, `alpha_1=2`, `alpha_2=c/s`, `b_1=e`, `b_2=1`, field
constant `D=1`, and principal-unit exponent `g=2`. Both numbers are 3-adic
units; the residue order of 2 makes `g` exactly 2. Take
`log A_1=log 3`, `log A_2=log 137`. These dominate the required heights.
The numbers are multiplicatively independent unless `c=+s` or `c=-s`:
`c/s` is an odd rational, so no nonzero power can equal a nontrivial power
of 2. The dependent cases give `f<=1+v3(e)` by LTE.

In the independent case the specialization is

    f <= 72*log(137)/(log(3))^3 *
      max(log b' + log log 3 + 0.4, 10 log 3, 10)^2,
    b'=e/log 137+1/log 3.

Use `0.69<log 2<0.70`, `1.09<log 3<1.10`, `4<log 137<5`.
At `e=60000`, `b'<15001`, `log b'<10`, and `log log 3<0.1`, so the maximum
is less than 11 and the prefactor is less than 278. Thus `f<33638`.
On the other hand, for `e>=11`, the defining equation implies

    f >= (e log 2-log 137-0.1)/log 3,

using `-log(1-135/2^e)<0.1`. At 60000 this exceeds 37631.
The lower expression divided by `e` increases thereafter. Each constant
branch of the upper bound divided by `e` decreases. For its nonconstant
branch `m(e)=log(Ae+B)+constant>2`, `e*m'(e)<1`, so
`(m(e)^2/e)'<0`. The same comparison works for the LTE bound, which is less
than 13 at 60000 and whose ratio to `e` decreases. Hence `e<60000`, and

    x < 135*137*2^59999 < 2^60014.

The rational checks in `exact_anchor_cap.py` enclose the few logarithms by
an atanh series with a positive geometric remainder; no floating-point
comparison supplies the cap.

## Exact finite end

The shared evidence helper `anchors.py` merges each pair of increasing
sequences `s*2^e` and `t*3^f`, for all 144 ordered core pairs. Whenever their
difference has magnitude at most 135, it checks every smooth multiplier
`G<=135` and every pair of anchors with the required difference. Once both
sequence values exceed 135, their respective successive gaps exceed 135;
therefore every pair this close is encountered by the two-pointer merge.
The small range `x<=18630` is checked directly. The merge is also compared
with an independent direct scan on `(18630,2^16]`.

The full run through `2^60015` uses 14093928 comparisons and finds exactly
1313 ambiguous positive rows, the largest 181439. Its upper limit exceeds
the proved cap. The two displayed factorizations show sharpness. This
finite end plus the published bound proves the statement, without a cycle
hypothesis or a Collatz basin assumption.


## Verification record

Author-recorded. The accompanying exact evidence checks the stated finite
obligations; the mathematical reduction and any published input have not
received independent review here.
