---
name: theory/models_computation/L10905_nonnegative_binary_window_selection/_refutation
title: "Nonnegative selection at every normal binary window \u2014 refutation"
desc: "Strict positive separators rule out every fixed linear width, even on finite noncolliding words; signed filters survive the examples."
tags: []
sources: []
created: 2026-10-29T02:03:08Z
updated: 2026-10-29T02:16:28Z
---

# Nonnegative selection at every normal binary window — refutation

An exact small certificate already defeats C=2. Take L=12,T=24 and

```text
epsilon=100001001001011000110100101101101110,
alpha=(-24,-30,-37,-26,-15,2,20,26,33,39,29).
```

The normal Hankel determinant is 36. Each of the 25 integers
sum_(j=1)^11 alpha_j(epsilon_(i+j)-epsilon_i) is positive, with
minimum one. A nonzero nonnegative constant-column vector would have
scalar product with these margins both zero and positive. Its one
native original is

```text
t_0=3295957740108638407059456002653538275273504514313104182186373408189752586840.
```

The evidence part `positive_selection` verifies the exact integer
certificate and all 36 native macro steps. Its numerical discovery
requires no numerical premise in the retained check.

## A family excluding every fixed linear width

Let a>=8 be even, b=a+1, L=a+b and B=ab. For 0<=n<B put

```text
u_n=#{(j,k) in Z_(>=0)^2:aj+bk=n},
epsilon_n=u_n-1_(n=2L),       T=B-L.
```

Representations below ab are unique because gcd(a,b)=1. Also u_(2L)=1,
from (j,k)=(2,2), so epsilon is binary. The full generating function of
u is 1/((1-z^a)(1-z^b)), with minimum forward recurrence degree L.
Its L by L principal Hankel matrix is nonsingular: a dependence gives
a lower-degree filter with its first L values zero; the order-L
recurrence propagates those zeros forever, contradicting the minimum
degree. Its next Hankel determinant is zero. The defect at 2L changes
only the bottom-right entry of that next matrix, by -1. Thus epsilon
is normal at L.

The complement is normal as well. The generating function of 1-u has
denominator D=(1-z^a)(1-z^b) and numerator D/(1-z)-1. The numerator
is nonzero at every root of D, including 1, so the fraction is reduced
and has the same minimum recurrence degree. Its next Hankel matrix
changes in the bottom-right entry by +1 when the defect is applied.

Define a zero-sum polynomial of degree L-1 by

```text
F_0(X)=(X^b-1)(1+X+...+X^(a-1)).
```

The identity u_(n+b)-u_n=1_(a divides n+b) gives F_0(S)u_n=1.
On epsilon its values are 0,1,2, and the zero positions are exactly
n=L+1,...,L+a. We correct those zeros without losing positivity elsewhere.

Let I={1,...,a}. The map k->k-2a modulo b is a single b-cycle, since
b is odd and gcd(a,b)=1. Let ell(k) be the number of its steps until
first leaving I; define ell(0)=0. Then ell(k)<=a. Set

```text
H_k=-ell(k),   H(X)=sum_(k=0)^(b-1) H_k X^k,
G(X)=(X^a-1)H(X),
M=2 sum |H_k|+1,   F(X)=M F_0(X)+G(X).
```

For k in I, H_(k-2a mod b)-H_k=1. At a zero n of F_0(S)epsilon put
j=2L-n and k=j-a in I. From u_(n+a)-u_n=1_(b divides n+a), including
the changed digit at 2L, direct coefficient evaluation gives

```text
G(S)epsilon_n=H_(j-3a mod b)-H_(j-a)=1.
```

At every other start F_0(S)epsilon>=1, while
|G(S)epsilon|<=||G||_1<=2 sum |H_k|<M. Consequently
F(S)epsilon_n>=1 for every 0<=n<=T. Also F(1)=0 and deg F<=L-1.
For a nonzero real c>=0 supported on 0,...,T this gives

```text
sum_i c_i F(S)epsilon_i>0.
```

If c had constant column sums on L windows, this expression would equal
the constant times F(1)=0. Hence such a vector does not exist, even
over the reals. Since

```text
T/L=(a^2-a-1)/(2a+1) -> infinity,
```

for each fixed C one can take CL<=T and truncate the prefix at
(C+1)L. The same strict separator and normality remain. This refutes
the stated existence of C.

## Noncollision, one finite original and the signed repair

Write F=(X-1)V. The linear V-potential on length-(L-1) windows is
strictly increasing at every available transition. All B-L+2 such
windows are distinct. In particular, for L-1<=n<=floor(2B/17), the
length-n windows at starts through floor(15n/2) are distinct.

Each finite prefix also admits an aperiodic extension satisfying that
eventual noncollision condition: condition fair digits on the prefix.
A specified length-n collision then has probability at most 2^(B-n),
and there are O(n^2) pairs of relevant starts. The union bound over
sufficiently large n is less than one. This does not arrange infinitely
many obstruction indices on one word, and says nothing about an infinite
ordinary source realizing the extension. It therefore does not refute
the liminf in L10901.

Each of a=8,12,20,32,40,64 is checked on one complete finite native
original and all of its endpoints. Its earlier inverse history, if any,
is included in the clock. The family is not spliced into a single source.

The mixed-sign filter P=(X^a-1)(X^b-1) fits the first L zero residual
columns, all before the defect. It has signed mass two and
H_lambda(P)=(lambda^a+1)(lambda^b+1)<=64^L. Its evaluation at the
actual positive source is positive. To prove this without assuming an
infinite integral extension, extend only the finite digits arbitrarily
as real recurrence data. Then y_i=beta lambda^i-tau_i, beta>=y_0>0,
0<=tau_i<=1, on the retained prefix. Hence

```text
P(S)y_0>=y_0(lambda^a-1)(lambda^b-1)-2>0.
```

The shifted filter X^(2L+1)P similarly fits all residual positions after
the defect and has positive evaluation. Both are checked with the
entire original-coordinate primitive content and precision retained.
The source is too large to give a nonzero value below its dyadic divisor;
no useful form at that original is claimed. Thus the family defeats
positivity as a supplier while preserving the live signed repair.
