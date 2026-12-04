---
name: theory/models_computation/sparse_transport/L8084_repeated_window_source_budget/_proof
title: "Repeated binary windows pay the original source height \u2014 proof"
desc: "Complete author argument with its exact scope."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T23:18:50Z
---

# Repeated binary windows pay the original source height — proof

## Conventions

Use A=3^40, B=2^63, M=A-B, d=3^19, c0=8d+2^33,
rho=A/B and q=B/A. The native balanced pair orders are (10,9) and
(9,10), with B y_next=A y+c0+d epsilon and epsilon in {0,1}.
Put Y=M y+c0. An actual source retains n, R=n+1, companion
m=(3n+11)/4 and weight 4/R^2. Its actual guards give positive integers
Y_i, Y_i+d<=rho^i(Y0+d), and Y0+d<7MR. An abstract recurrence is
not asserted to have a complete original-source lift. For an actual
native source and t>=1 set v_t=Y_t/d; this is an integer coprime to M. Indeed d divides A,
gcd(B,d)=1, Y_t=M y_t+c0 and gcd(c0,M)=gcd(d,M)=1.

For c=(c_0,...,c_D), write Z_t=sum c_i Y_(t+i), H=sum |c_i| and
H_+=sum max(c_i,0), H_-=sum max(-c_i,0). K(N,w,t) consists of
integer vectors with N coefficients satisfying sum c_i epsilon_(t+i+j)=0
for 0<=j<w. All specified digits and states must be available. Degree
bounds may use zero padding, but all displayed affine images use the same
declared D. No result here pays a fresh source atom at a later section.
Identify c with C(X)=sum c_i X^i. Its affine image is Phi(c)=(U,V),
where U=sum c_i A^i B^(D-i) and
V=sum c_i sum_(j<i) A^(i-1-j)B^(D-i+j)epsilon_(t+j).
It satisfies B^D Z_t=U Y_t+Md V by finite iteration of the recurrence.

Group L actual pairs. For a binary block u define

    T(u)=Md sum_(r<L) u_r A^(L-1-r)B^r.

At block boundaries,

    B^L Y_(i+1)=A^L Y_i+T(u_i).                   (6.1)

The original source is unchanged. If the entire continuing block code
takes just two values u,v, with first different position j, then

    v2(T(v)-T(u))=63j.

For a coefficient-sum-zero form the baseline T(u) cancels. A zero form
propagates when each signed coefficient mass is less than

    T_eff=B^(L-j).                               (6.2)

This is a genuine conditional improvement over B.

The corresponding collision construction can be made exact. Some
coordinate-sum layer of {0,...,K}^n has at least (K+1)^n/(nK+1) vectors.
A difference of two vectors in that layer has coefficient sum zero and
each signed mass at most nK/2. For n>=2, the conditions

    nK<2T_eff,
    (K+1)^n/(nK+1)>nK rho^(L(n-1))(Y0+d)+1        (6.3)

supply an annihilator. The finite binary-closure argument of L8082,
applied to the two block labels and multipliers A^L,B^L, excludes a long
enough actual continuation: the translation at either label is nonnegative,
the coefficient sum cancels the fixed translation, and the leading
coefficient is smaller than B^L. For K=ceil(2rho^L) and
n=floor((T_eff-1)/K), the simpler sufficient count is

    2^n>(nK+1)^2(Y0+d+1).

The program verifies exact grouped maps, first-difference valuations and
parameter inequalities on the same originals. A condition at arbitrarily
large L with early differences could exceed every fixed source height.

This is not a supplier for arbitrary codes. Moreover its two-letter
consequence is already covered by a cheaper existing window mechanism.

### Positive repeated windows

If length-w digit windows beginning at i<j coincide, subtraction of their
actual equations gives

    B^w | Y_j-Y_i,
    0<Y_j-Y_i<rho^j(Y0+d).

Therefore

    B^(w+j) < A^j(Y0+d).                         (6.4)

This is a positive detecting form with coefficients -1,+1, a cheap case
of the retained relative-window method. An alphabet of at most k aligned
length-L blocks forces a repeat among the first k+1 blocks, with j<=kL.
The exact inequality A^158<B^159 consequently excludes an infinite
positive source having at most 158 aligned length-L blocks at arbitrarily
large L: (6.4) would force its fixed source height to grow exponentially
in L. Consequently the two-letter class in (6.2)-(6.3) is already
excluded by repeated-window payment.

More generally, a hypothetical infinite positive code has no repeated
length-w window among positions 0,...,J whenever

    rho^J(Y0+d)<B^w.

Its global length-w subword complexity is at least
(63/log2 rho)w-O_source(1), with coefficient about 158.0928.
This necessary condition does not exclude high-complexity binary codes.

The same-source first tests have two aligned block types at
L=1,2,4,8,16 for the retained Thue--Morse prefix. The random prefix has
four at L=2 and nine at L=4; other prefixes also leave the two-letter class.
Every tested repeated-window height bound is satisfied. A short observed
prefix with few blocks is not a claim about its unknown infinite continuation.

### Full-dictionary failure

The full dictionary contains 0^L and 0^(L-1)1. Their translation difference
is Md B^(L-1). Multiplication by B gives a NONZERO multiple of B^L at
signed coefficient mass only B. Thus arbitrary blocking keeps the old
carry threshold; a longer denominator alone supplies no growing threshold.
The exact first test covers L=2,...,16. This is a dictionary obstruction,
not an assertion that a particular original visits these blocks in a
paying configuration.

A repair must retain which words occur together, their overlapping
positions and their actual source. Small dictionaries are already paid by
(6.4); the full dictionary has the explicit cheap carry. Neither proves
source-line escape on high-complexity actual windows. That occurrence-and-cost
step remains OPEN. A larger fixed block catalogue would not resolve it.

## Verification scope

The argument is author-recorded. The linked finite evidence checks its retained arithmetic witnesses and controls; it does not establish the missing all-height selector or the full occupation estimate.
