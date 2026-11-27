---
name: theory/g2_divergence/L4540_depth_deletion_minimum_prefix/_proof
title: "Paid depth deletion and its finite-minimum limitation \u2014 argument"
desc: "The half-source joins after a multi-even first gap, while arbitrarily long shallow minimum histories permit an immediate unbounded-depth output burst."
tags: []
sources: []
created: 2026-10-27T18:15:00Z
updated: 2026-10-27T18:15:00Z
---

# Paid depth deletion and its finite-minimum limitation — argument

***

The statement is [[theory/g2_divergence/L4540_depth_deletion_minimum_prefix/_index|L4540]].

Write d(x)=v2(x+1), u(x)=(x+1)/2^d(x), and J_p(x)=2^d(x)u(x)^p.

**Standing: proved.** Write n=2^d u-1, d>=2, and set m=(n-1)/2.
Then m=2^(d-1)u-1 pays the original stable order. After d input
odd steps and d-1 output odd steps respectively, the endpoints are

    X=3^d u-1,          Y=3^(d-1)u-1,          3Y=X-2.

Both endpoints are even. If v2(X)>=2, then X/2 is even while
Y/2 is odd: X=0 mod4 implies 3^(d-1)u=3 mod4. Consequently

    T^2(X)=X/4=(3Y+2)/4=T^2(Y).

Thus T^(d+2)n=T^(d+1)m. A divergent H2 n with such a first gap
would give an actual paid source m with the same future, a valid
contradiction. Every stable minimum must therefore satisfy

    v2(3^d u-1)=1.

This is a necessary minimum restriction, not a classification of the
remaining one-gap case. It does not duplicate an inverse-bank search.

At the next odd endpoint v=(3^d u-1)/2, write v+1=2^a u'.
Then

    2^(a+1) u'=3^d u+1.

Forward minimality gives u'>=u, hence

    2^(a+1) <= 3^d+1/u.

In particular, when d=2, a is one or two. This inequality uses
the first return at the original minimum. It gives no uniform bound
on all subsequent depths after their odd parts have grown.

### A finite minimum history still permits an immediate deep output

**Standing: proved counterexample to a uniform finite-history depth
bound.** For any odd N>=3 choose

    n=8^N-5,          m=2^(3N-1)-3=(n-1)/2,
    u0=2^(3N-2)-1.

These are positive integers, n is divisible by three, d(n)=2,
d(m)=1, and u(m)=u(n)=u0. Divisibility by three means all positive
ancestors of n itself are its successive even predecessors; none
pays the stable order. This says nothing about ancestors of later
endpoints. The input starts with N copies of 110. For 0<=r<N
its return value and odd part are

    x_(3r)=9^r 8^(N-r)-5,
    u_r=9^r 2^(3(N-r)-2)-1.

The three successive (u,d) pairs are exactly

    (u_r,2), (3u_r,1), (9u_r,0).

Here u_r>=u0 and 3 does not divide u_r. Thus all these literal
input states have depth at most two and none has smaller stable
order than the original n. Moreover, remove every factor of three
from each state's odd part and convert those factors to additional
initial odd steps. The resulting joined rough ancestor has order
(u_r,2), also not smaller than the original. At time 3N the endpoint
is 9^N-5, of depth zero and odd part 9^N-4>u0.

The same prefix also has no smaller forward J_p value for any p>=1:
at intermediate phases the factors are 3^p/2 and 9^p/4, and at the
last endpoint 9^N-4>4u0. This is not an assertion about all inverse
words, or about any future beyond this prefix.

In contrast, three literal output steps give

    T^3(m)=3*2^(3N-4)-1,
    d(T^3(m))=3N-4.

The resulting long odd run is contained in the observed time range.
At input time four the exact paired state is

    y_3=(x_4-2)/9,          (A,B)=(1/9,-2/9).

Its pole gap B+1-A=2/3 is positive. The long output run is therefore
consistent with both the original finite minimum history and the
failure of the negative-gap consumer.

This family rules out a fixed depth bound derived only from bounded
input depths plus an arbitrarily long forward minimum history, even
when the history includes the maximal consecutive-odd rough ancestor
of every input endpoint. It does not refute a theorem using the
whole global minimum or a source-dependent transient. In particular
the output burst occurs at time three; it is not a construction of
cofinally deep output returns on one integer.

The 2-adic limit explains the local pattern but supplies no positive
infinite realizer: n tends to -5 on the negative cycle -5,-7,-10,
while m tends to -3, which runs through -4,-2 to the fixed point -1.
The witnesses used above are the ordinary positive finite lifts,
not these negative limiting orbits.

**First tests.** minimum_half.py checks 2500 first-gap mergers among
3<=n<20000, the next-depth inequality in 2097 cases, and the displayed
family at N=3,5,7,11,21,51,101. The last output depth is 299 while
all observed input depths are at most two. As an additional bounded
guard test, at every observed input endpoint it checks the rough
ancestor of 2^a x for every 0<=a<=24. None is cheaper in these seven
examples. This last observation is finite evidence only; it is not
an all-a or all-inverse-word theorem.

**Control.** The merger algebra uses that ternary odd steps multiply
x+1 by 3/2. At n=19,m=9 the stated clocks give the common ternary
positive endpoint 11, but give distinct endpoints (10,28) for 3x-1
and (6,29) for 5x+1. A finite minimum restriction alone does not
exclude either control.

**Post-mortem and remaining input.** The easiest local minimum
restriction gives a valid paid contradiction on the multi-even
first-gap branch. Its one-even complement admits the explicit long
minimum histories above. A repair must use genuinely whole-future
minimum information, another source, or a bound allowing this
source-dependent transient. No invariant carrying the one-even
half-source through its entire future has been proved. The literal
integrality and payment are supplied; divergence and H2 are not.
