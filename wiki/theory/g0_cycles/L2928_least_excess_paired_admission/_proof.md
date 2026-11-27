---
name: theory/g0_cycles/L2928_least_excess_paired_admission/_proof
desc: "Excess and block rank, the two-primary normalizer criterion, and the constant-height bound."
tags: []
sources: []
created: 2026-10-27T12:03:02Z
updated: 2026-10-27T12:03:02Z
---

# theory/g0_cycles/L2928_least_excess_paired_admission/_proof

***

Let E=A-K and let m count the exponents above one in the primitive
odd word. A positive cycle has 2^A>3^K, so E is a positive integer.
The pairs (E,m) are well ordered lexicographically. Thus if any
nontrivial positive ordinary cycles exist, one has globally least rank.

A literal target presented with the same K,A either has those primitive
totals or repeats a primitive word d>=2 times. In the first case a
strict block loss lowers the second coordinate. In the second case
the primitive excess is E/d<E. Consequently the same-count block
fold lowers the rank in both cases.

An ordinary target presented in the half cell has primitive excess
E/(2d)<E for some d>=1. It is nontrivial: the source is nontrivial,
so all its odd values exceed one and

    2^A = product_i (3+1/x_i) < 4^K.

Hence A<2K. A half target equal to the fixed point one would have
all its exponents equal to two, giving A/2=K, a contradiction.
This argument requires no bound on its block count and no assumption
that the source is globally least by period.

## The paired normalizer

For n source macros put S=sum s and R=sum r. Their totals are

    K=S+R+2n,
    A=S+(2k-1)R+2kn,
    A-K=2(k-1)(R+n),
    A-kK=(k-1)(R-S).                              (1)

By L2927, a source with gcd(q,Delta)=1, where q=2^k+3 and
Delta=2^A-3^K, supplies a positive nontrivial ordinary target with
the same counts and n fewer blocks. The rank comparison contradicts
leastness. Therefore gcd(q,Delta)>1. The same contradiction applies
whenever the fold's numerator cancels its entire normalizer; this
stronger cancellation is not assumed below.

Let p be any prime dividing both q and Delta. It is odd and different
from three. Modulo p, 3=-2^k, and so

    2^((k-1)(R-S)) = (-1)^K.                      (2)

Write T=ord_p(2). If v2(T)<=v2(k-1), the order of 2^(k-1) is
T/gcd(T,k-1), which is odd. Its cyclic subgroup cannot contain -1.
Equation (2) therefore forces K even. Equation (1) then forces A
even as well. Negative R-S causes no issue because powers are in
the multiplicative group modulo p. All prime powers remain in the
ordinary fold's denominator condition; only the parity deduction
uses a prime divisor.

The following complete factorizations and exact orders establish
the assertion for the seven stated parameters:

| k | q | p and ord_p(2) | v2(k-1) |
| --- | --- | --- | --- |
| 2 | 7 | 7:3 | 0 |
| 3 | 11 | 11:10 | 1 |
| 5 | 5*7 | 5:4, 7:3 | 2 |
| 7 | 131 | 131:130 | 1 |
| 9 | 5*103 | 5:4, 103:51 | 3 |
| 13 | 5*11*149 | 5:4, 11:10, 149:148 | 2 |
| 17 | 5^2*7^2*107 | 5:4, 7:3, 107:106 | 4 |

Each row can be checked by trial division and successive multiplication
modulo its listed primes. This finite calculation evaluates a proved
criterion; it is not a census of cycle words.

## Admission to changing height

Put K=2t and A=2a and define
h_i=sum_(j=0)^(t-1)e_(i+j)-a. Then

    h_(i+t)=-h_i,
    h_(i+1)-h_i=e_(i+t)-e_i.                      (3)

If |h_i| is constantly zero, (3) makes the exponent word invariant
under the half shift, contradicting its primitive period 2t.
If |h_i| is the positive constant H, antiperiodicity forces an
adjacent change from H to -H or the reverse. Every source exponent
is between one and 2k-1. Thus (3) gives

    2H<=2k-2, and hence H<=k-1.                   (4)

For the seven k values this is H<=16. An ordinary source satisfies
the plus-conductor premise of L1082, which excludes every such
constant height. The remaining source has nonconstant absolute
half discrepancy and both ordinary half coordinates from the same
literal unit-forcing cycle. An occupied half cell would lower the
first rank coordinate. Occupancy itself is precisely the missing
construction; admission does not assert it.

## Why the parameter qualification is needed

For k=4, q=19 and ord_19(2)=18, so v2(ord_19(2))=1 exceeds
v2(k-1)=0. Use four macros (1^s,4,4) with

    s=(8,8,8,9).

The primitive positive rational word has K=41,A=65 and

    Delta=420491770248316829,
    gcd(Delta,rho)=19,
    den(x)=22131145802542991,
    min(x)=6927169842301357169/22131145802542991.

Its minimum lies between 313 and 314. The boundary x is twelve
modulo nineteen in the localization there, and H(x)=(18x-1)/19
has reduced denominator Delta. Thus its normalizer survives while
gcd(K,A)=1. This is a rational scope guard, not an ordinary
countercycle or a disproof of an ordinary-only additional argument.

The positive 5x+1 control (1,3,3) through seventeen maps to the
cycle (1,1,5) through thirteen with unchanged excess and fewer
blocks. It is consistent with the rank: the source is not least
when that target is available. The order criterion and L1082 use
multiplier three and forcing +1. Negative 3x+1 cycles fail positivity;
positive 3x-1 cycles have the opposite forcing. None is excluded.
