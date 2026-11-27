---
name: theory/models_computation/source_elimination/L12447_thin_positive_two_wait_envelope/_proof
title: "Proof of L12447"
desc: "An exact necessary price yields a small positive guard envelope, without refuting coverage of all ordinary parameters."
tags: []
sources: []
created: 2026-10-30T02:00:00Z
updated: 2026-10-30T02:00:00Z
---

# Proof of L12447

***

Write D=3^23, C0=452462283127, N0=181549864782, P=188286357654,
N=N0+Pj, A=2N/3+2 and R=(2^(N+36)-C0)/D+1 for ordinary j>=0.
L12433 supplies the native packet, its canonical original and
2^(N-1)<R<2^N. The low cut is H0=2^(N+2)-4 at source clock 34;
the exit is 3^A-10 at source clock N+36.

## Necessary price without logarithmic separation

Set X=H0-1. Exactly

    R=(2^34/D)X+(5*2^34+D-C0)/D < (2^34/D)X.

For a two-wait payer whose middle state h2>=R, the endpoint satisfies

    Q0 >= [2^(r+s+u+v)/3^(u+v)] X (1-1/R).

Since R>=64 and 5*2^40<63D, its multiplier M is less than 1/5.
This is necessary only. No unproved separation of powers 2 and 3 is
used. L12446 supplies s<v and u=v3(2^r X+1)-v3(2^s-1).

Let qdagger(T) be the least q with 5*2^(T+q)<3^q. For fixed r,u,s,
admission at qmin=max(qdagger(r+s),u+1) is a necessary envelope for
some final run. The elementary binomial identity gives

    v3(2^P-1)=24,
    v3(2^(N0+2+Pj)-2^(N0+2+Pj'))=24+v3(j-j').

Thus a compatible condition at qmin>24 is one j-ball of measure
3^(24-qmin). This defines a 3-adic envelope; no real price is assigned
to a general 3-adic parameter.

## Complete finite head and certified infinite tail

The envelope is the union of first-block guards
3^qdagger(r) dividing 2^r X(j)+1 for r>1500, and two-wait guards
3^qmin dividing F(j) for T>1500, 0<=r<T, s=T-r and u>=1.
It is a countable union of 3-adic balls. The finite exclusion below
shows that these tail guards cover every ordinary payer. No equality
between this envelope and the ordinary paying set is asserted.

The exact checker enumerates 0<=r<=1500 modulo 3^24. All first
valuations are at most 7 and are independent of j. Every first-block
endpoint has leading multiplier at least 2^34/D and positive additive
constant, so cannot pay. For each r+s<=1500, direct guards below depth
24 and the forced value u=lambda(r)-v3(2^s-1) at larger depth all fail.
The checker tests the entire finite domain, not a sample. Extra final
O normalization is already included by allowing every v.

For T>1500, sum over at most T+1 splits and every u>=1. The resulting
upper envelope mass is at most

    (T+1)(qdagger(T)+1/2)*3^(24-qdagger(T)).

Indeed the u<qdagger(T) terms share that depth and the remaining
geometric tail is 1/2 of one such term. We deliberately overcount.
Here qdagger(1501)=2570 and qdagger(T+1)-qdagger(T) is 1 or 2.
The first 32 terms are summed exactly. For the rest, use an upper
quadratic polynomial times 3^-n and the exact sums

    sum 3^-n=3/2, sum n*3^-n=3/4, sum n^2*3^-n=3/2.

If the first block already paid, its first wait is >1500; its extra
one-wait envelope is bounded by (3/2)*3^(24-2570). The resulting
exact rational bound, including this case, is less than 10^-1208.
The displayed decimal diagnostic is about 7.71503162612*10^-1209;
only integer comparisons certify the inequality.

## Positive deep guard

The least r with 2^(r+2)(2^(N0+2)-5)+1=0 modulo 3^24 is 2715579052.
Set q=2r+20, u=s=1 and v=q-1. Then F=2^(r+2)X+1 and

    M=2*(8/9)^r*(2/3)^20 < 1/16.

The fixed-trit congruence and the exponent isometry supply one nonempty
j-cylinder modulo 3^(q-24), with the stated positive measure. For every
ordinary j there, all inverse divisions are native and

    0<Q0=2^(q-1)F/3^q < X/16+1 < 2^(N-1)<R.

If w=v3(Q0)>0, take Q=(2/3)^w Q0. This is positive, even and 3-free,
and adds w literal donor O letters. Full clocks are 34 and r+q+1+w.
On two of the three next ternary subcylinders Q0 is already canonical.
Every ordinary parameter in this cylinder also fails all total waits
through 1500. Thus the failed-total-wait stopping inference fails inside
the packet as well as at the small ordinary counterexample.
No enormous power needs to be materialized: the congruence is finite
and the uniform price margin follows from 2*(2/3)^20<1/16.

## What the measure does not say

An open subset of Z_3 of arbitrarily small positive measure can contain
all nonnegative integers: enumerate them and cover the nth by a ball of
measure less than epsilon/2^(n+1). Hence even this small envelope is not
an ordinary noncoverage theorem. The explicit positive cylinder also
refutes a zero-measure interpretation. Native acquisition at one fixed
ordinary original and its full price remain separate obligations.
