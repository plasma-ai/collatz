---
name: theory/models_computation/L12892_reset_padding_bound/_proof
title: "Proof of L12892"
desc: "Signed inverse paths bound the triadic valuation and reduce all outer padding."
tags: []
sources: []
created: 2026-10-30T00:29:22Z
updated: 2026-10-30T00:29:22Z
---

# Proof of L12892

***

**Verification record.** This is an author-recorded proof. Its exact finite arithmetic is checked by the adjacent evidence entry point. No independent review, external theorem or formal verification is asserted.

## Word numerator and unique decoder

For a positive word w define N(w) by

    L_a(u)=(3u+2^a-2)/2^a,
    L_w(u)=(3^len(w)*u+N(w))/2^sum(w).

Then N(PQ)=3^len(Q)N(P)+2^sum(P)N(Q), N(1w)=2N(w),
N(w1)=3N(w), and N(w)>0 when w contains a letter other than 1.
[[theory/models_computation/L12891_reset_core_suppliers/_index|L12891's reset identity]]
gives N(b)=kappa*N(w) for a same-type loop.

Given length m, total E and N(b), put c=N(b)+3^m-2^E. A positive
word has odd c>0. For r=m-1 down to 1 require c>3^r, set

    a=v2(c-3^r)>=1, c=(c-3^r)/2^a,

and require enough total exponent to leave a positive final letter. End
with c=1; the last exponent is E minus the sum already peeled. This is
necessary by the first-term decomposition of c(w), and conversely its
recursion reconstructs that decomposition. It therefore decides existence
uniquely and does not accept an integral numerator without an admissible word.

## Leading padding is exactly removable in a decoder test

For a fixed smooth positive kappa and a core w containing a non-low letter,
put R=kappa*N(w)*3^k. A realization of 1^j w 1^k needs N(b)=2^j R to be an
even integer. Choose the least j>=0 satisfying this. Its candidate ordinary
numerator is

    c_j=2^j R+3^(j+|w|+k)-2^(j+sum(w)+k).

For every larger j, c_(j+1)=2*c_j+3^(j+|w|+k). The candidate c_j is odd,
so positive-word peeling at j+1 first peels exponent 1 and returns c_j.
If c_j<=0 that step or its eventual remainder fails positivity instead.
Hence larger leading padding adds no new decoder success. Trailing padding
is different and cannot be dropped by this argument.


## An exact bound for trailing padding

For a positive word b with excess e=sum(b)-len(b)>0 whose last letter is
not 1, put h=v_3(N(b)). Then

    3*9^(h-1)<=2^e*7^(h-1)  whenever h>=1.

Proof: prepend enough ones that the length is at least h; this preserves e
and h. The last h inverse steps, starting at the endpoint u=0, are integral
because N(b)=0 modulo 3^h. Indeed, for each suffix Q of length j<=h,
N(b)=3^j N(P)+2^sum(P)N(Q), so 3^j divides N(Q); its inverse input
is u=-N(Q)/3^j. N(Q) is even, so each integral t=1-u is odd. In the coordinate t=1-u they are

    t_prev=(2^a*t+1)/3,

starting at t=1. Since the final word letter is not 1, the first integral
inverse step has a>=3, yields an odd integer t>=3, and has t<=2^(a-1).
An integral inverse step cannot return to 1 after leaving it: the equation
2^a*t+1=3 forces a=1 and t=1. Every later
step therefore has t>=3 and

    t_prev/t <= (2^a+1/3)/3 <= (7/9)*2^(a-1).

Multiplication over h steps gives 3<=t_h<=2^e*(7/9)^(h-1), as asserted.
The excess used in those h steps is at most the word's total excess.
This is a finite signed inverse-path bound, not an exclusion of signed
cycles; repeated signed cycles spend increasing excess.

Let B_e be the greatest h>=1 satisfying the displayed integer inequality,
or zero when no h does. Exact integer comparisons give
B_4=7, B_8=18, B_12=29 and B_16=40.

For a fixed smooth kappa and a core w of excess e, put
v=v_3(kappa*N(w)). A same-type reset target of 1^j w 1^k has
v_3(N(b))=k+v. If k>B_e-v, the target must end in 1. Remove that letter
and one trailing source 1; the same reset identity remains. Repeating gives

    max(0,-v)<=k<=max(0,B_e-v).

Together with the leading-padding argument, this is a finite and complete
existence test for the word decoder at fixed kappa and w. Removing padding
does not preserve a particular local height comparison, so a failed height
test alone is not upgraded to a universal failure.

In particular exact numerator peeling on the following complete finite
reductions finds no positive target word:

| kappa | Core | Least j | Complete k interval |
| --- | --- | --- | --- |
| 2029/3888 | 55 | 4 | 4..22 |
| 49/72 | 5 | 3 | 1..8 |
| 167/96 | 555 | 5 | 0..29 |
| 379/648 | 5 | 3 | 3..10 |
| 379/648 | 55 | 3 | 3..21 |

Each failure holds for every nonnegative leading and trailing padding,
within a same-type single-core reset loop at that fixed slope. It says
nothing against a joint core, another slope or level-changing construction.
The complete tests on 5^r for 4<=r<=16 also give no decoder for each of
these four slopes. No assertion for every r>=4 is made.

## Joint-gap decoder classification

For w=5 1^g 555, the excess is 16. For 0<=g<=64 the complete
padding reduction at 49/72 decodes exactly g in {2,3,4,6,7}. At
95/144 and 95/96 it decodes exactly g=3, and at 683/864 it decodes
none. The evidence computes the least leading exponent and the complete
suffix interval from N(w), using integer arithmetic for B_16=40.
All positive rows are checked by reconstructing the word; every rejected
row exhausts that reduced interval. This is not a statement about g>64,
other slopes, or different joint cores.

## Limits

The finite domains above use decoder failure, not height failure. Removing
outer padding can remove a useful source-height comparator, so a failed
local height inequality cannot be promoted by this reduction. The result
also does not exclude level-changing reset transitions or state interfaces
with nonzero additive carry. It is a decision tool for a fixed core and
slope, not an ordinary-source selector.
