---
name: theory/models_computation/L5118_subunit_logarithmic_rebate_failure/_proof
title: "Proof of L5118"
desc: "Quantitative literal-tail installation gives unbounded excess over each logarithmic rebate with coefficient below one."
tags: []
sources: []
created: 2026-10-26T13:05:14Z
updated: 2026-10-26T13:05:14Z
---

# Proof of L5118

All logarithms are to base two. Fix an integer g>=3 and put

    p=g+2, t=g+4.

For each positive integer k, apply
[[theory/models_computation/L5117_literal_unpaid_packets/_index|the quantitative empty-prefix construction of L5117]]
to the finite tail w_g repeated k times. It supplies an integer
h=3 modulo 36 with

    3<=h<36*2^(tk),
    N_h=(85*2^(h+3)-13)/9=(680*2^h-13)/9.          (1)

The actual prefix is w_h followed by those k returns. Its number
of odd steps is

    H=h+2+pk.                                     (2)

The same result shows that every value of this prefix is at least
its original source N_h>=603. Thus it lies entirely before any
visit to 1 or any descent below the source.

Set c=log2(680/9). Since N_h<(680/9)*2^h, equations (1)--(2)
give

    H-log2 N_h > pk-(c-2).                        (3)

For g>=3 and k>=1 we have pk+3<2^(tk). Therefore

    H+1=h+pk+3<37*2^(tk),
    log2(H+1)<tk+log2 37.                         (4)

Also c<7<2^(tk), so

    log2 N_h<h+c<37*2^(tk),
    log2(log2 N_h)<tk+log2 37.                    (5)

Suppose first that 0<=gamma<1. Choose g sufficiently large that

    p/t=(g+2)/(g+4)>gamma.

Using either logarithm L in (4)--(5), equations (3)--(5) imply

    H-log2 N_h-gamma*L
      >(p-gamma*t)k-[(c-2)+gamma*log2 37].         (6)

The coefficient of k is positive. For any prescribed finite real
K, choose k so that the right side exceeds K. The same chosen
prefix then violates both proposed bounds simultaneously.

If gamma<0, choose a prefix from the case gamma=0 with
H-log2 N_h>K. Both log2(H+1) and log2(log2 N_h) are positive,
so subtracting gamma times either only increases that excess.
This completes all real gamma<1.

The source changes with the finite tail. No limit of these sources
is asserted to be an ordinary integer, and no infinite orbit is
inferred. The calculation proves neither failure of all larger
logarithmic corrections nor failure of arbitrary nonuniform bounds.
