---
name: theory/spine_potential/paid_excursion/L12961_bounded_rational_tail_shadow/_proof
title: "L12961: A bounded rational literal tail with nonrational carry series"
desc: "A bounded rational literal tail with nonrational carry series."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# L12961: A bounded rational literal tail with nonrational carry series

***

## The correct offset recurrence

For x_(u+1)=x_u/2 at an even letter and (3x_u+1)/2 at an odd letter,
direct substitution in c_u=Gamma lambda_u-x_u gives c'=c/2 and
c'=(3c-1)/2 respectively. The shifted normalization is also exact:

    (x_u+1)/lambda_u=m+1+sum_(v<u, even)1/lambda_v.

On a survivor whose coefficients tend to infinity and whose normalized
limit is Gamma, this yields

    c_u=1+lambda_u sum_(v>=u, even)1/lambda_v>=1.

An even step requires c_u>=2. This agrees with
[[theory/spine_potential/paid_excursion/L8999_survivor_future_tail_bound/_index|L8999's shifted future-tail formula]];
its shifted offset is c-1. The formulas themselves do not impose integer
parity on a freely chosen real path.

## Infinite explicit construction

The two threshold branches preserve (1,5/2). If c has odd numerator
over 2^(u+2), either branch has odd numerator over 2^(u+3). Thus the
denominator doubles exactly and the values 1 and 2 cannot occur. After
an even letter the new value is below 5/4, so no two evens are adjacent.

At every odd letter c_u<2. Iterating the multiplicative form gives

    c_N=c_0 lambda_N product_(u<N, odd)(1-1/(3c_u)),
    lambda_N>(4/5)(6/5)^o_N,  o_N>=floor(N/2).

This proves exponential growth and lambda_N>1 for N>=4. The first four
letters are odd, so the earlier prefixes also survive. With Gamma=113/4,
x_u=Gamma lambda_u-c_u is positive, starts at 27, and follows exactly the
prescribed affine branches. Since c_u/lambda_u tends to zero,
x_u/lambda_u tends to Gamma. Telescoping the two normalized expressions
gives

    sum_(u odd)1/(3lambda_u)=5/4,
    sum_(u even)1/lambda_u=1/4.

The associated four-block h_n=16^n b_n/3^O_(n+1) is nonnegative and
summable with total 5/4.

## Nonrationality from two evaluations

All coefficients g_n=b_n/3^O_(n+1) are rational and 2-adically integral.
The real sum G(16)=sum h_n is 5/4. In Q_2 the same series at 16
converges to an element of Z_2, since 16^n g_n tends to zero. If G were
rational, real finiteness at 16 would make it regular there: its power
series converges absolutely up to that point, so its real limit cannot
be a pole. Multiplying its power series identity by a polynomial
denominator evaluates the same rational value at 16 in both places.
But 5/4 is not in Z_2. Hence G is nonrational. Rationality of the
generating series of h is equivalent under z to 16z, so
[[theory/spine_potential/paid_excursion/L12958_critical_energy_divergence/_index|L12958 forces divergent critical source energy]]
for this formal data.

## Exact admission failure and scope

The actual ordinary orbit starts 27,41,62. The real threshold word
begins 1111, so at time 2 it selects an odd branch at the even integer
62; its next formal state is 187/2. Thus no ordinary-source hypothesis
for m=27 has been established. No assertion about admission of the
whole word by another ordinary original is needed or made.

The first four fractional parts of c are 1/4,3/8,9/16,27/32. Their
shortest containing circular arc has length 19/32. Bounded real offset
therefore does not itself give narrow fractional confinement here.
The exact evidence checks 256 steps, both tail remainders, the doubling
denominators and the admission failure. The argument above proves the
infinite statements. A native upper supplier would have to exploit
arithmetic admission beyond these strengthened real properties.
