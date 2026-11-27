---
name: theory/spine_potential/L1549_finite_uniform_filter_budget/_proof
desc: Complete author argument with exact integer guards and stated scope.
tags: []
sources: []
created: 2026-10-26T16:17:00Z
updated: 2026-10-26T16:17:00Z
---

# theory/spine_potential/L1549_finite_uniform_filter_budget/_proof

***

Let a and b be distinct binary blocks of the same length ell. Let X(a,b)
contain EVERY one-sided concatenation of a and b, with each block choice
independent. A finite integer polynomial G is universally admissible if
G(S)epsilon is binary at every index for every epsilon in X(a,b).
An additional fixed prefix does not change the necessary tail conditions.

**Theorem.** Fix any nonintegral rational r>1 and R>0. There are only
finitely many universally admissible G with |G(r)|<=R. In particular,
among the admissible G with G(1)=1 and 0<G(r)<=1 there is a positive
minimum, when this set is nonempty. Arbitrarily small positive
completion multipliers cannot be obtained uniformly on this fixed
independent block family by increasing the filter degree.

Write d_j=b_j-a_j and

    D(X)=sum_(j=0)^(ell-1) d_j X^(ell-1-j),
    P(X)=G(X)D(X).

Represent a tape as epsilon_(ell*k+j)=a_j+sigma_k d_j, with independent
sigma_k in {0,1}. For output phase s in {0,...,ell-1}, the coefficient
of sigma_k in G(S)epsilon_s is

    q_(s,k)=sum_(i-j=ell*k-s) c_i d_j,

where G(X)=sum c_i X^i. Its integer affine function of the independent
bits has range width sum_k |q_(s,k)|. Binary output forces this sum to
be at most one. Thus at each phase there is at most one nonzero q,
and it is +1 or -1. The coefficients of G(X)sum_j d_j X^(-j),
partitioned by exponent modulo ell, are exactly these q's. Consequently
P has at most ell nonzero coefficients, all in {-1,1}.

The following elementary sparse-polynomial fact completes the proof.
For fixed k and nonintegral rational r>1, the integer polynomials Q
with at most k nonzero coefficients, each +1 or -1, and |Q(r)|<=B
form a finite set for every B. Otherwise choose a sequence of unbounded
degrees M. Pass to a subsequence with a fixed number of terms and fixed
signs. For each term, its distance below M can then be assumed either
constant or tending to infinity. Dividing Q(r) by r^M has a limit equal
to a nonempty finite sum of signed powers r^(-j), with leading term
+1 or -1. This limit is nonzero: after clearing negative powers it is
a monic integer polynomial, up to sign, evaluated at a nonintegral
rational. The rational-root theorem forbids zero. But bounded Q(r)
would make the normalized limit zero, a contradiction. Bounded degree
and coefficients give finitely many Q.

Apply this fact to P with k=ell and B=R|D(r)|. D is nonzero and has
leading coefficient +1 or -1, so D(r) is nonzero. Multiplication by D
is injective on Z[X], proving the theorem. The same argument shows
that a nonzero admissible G cannot have G(r)=0. The proof is qualitative;
it is not an efficient degree bound or a recommended census.

## The concrete block family and the repaired route's failure point

For a concrete independent block family take a=AB and b=BA, where

    A=0101010,
    B=1101010100101010.

Both combined blocks have length 23. Taking a=AB and b=BA gives

    D(X)=X^22-X^14.

For F(X)=-1-X^2+X^4+X^5+X^6+X^7-X^8, the product F(X)D(X)
has twelve nonzero coefficients, each +1 or -1. At r=243/128,
F(r)=804341908383071/2^56 is strictly between zero and one.
All 23 independent-bit phase ranges are contained in {0,1}; this is a
finite exact certificate for every concatenation, not a sample of tapes.
Already the constant selector aaaa produces a second-filter defect -1
at output position 1. This agrees with the failure of automatic iteration.

The theorem rules out the proposed repair of finding universally
admissible G_j on this SAME block family with G_j(r) decreasing to zero.
It also rules out any sequence of universally applied polynomial
operations whose cumulative products are binary on the entire original
family and whose cumulative scale tends to zero: every cumulative
product is itself one of the G's in the theorem. It does not rule out
filters selected separately for one actual tape, a reduction of the input
family using additional arithmetic, nonlinear operations, or operations
changing the macro profile. Those are the remaining possible repairs.

The independent block choices are essential. On the singleton all-zero
tape G_j(X)=(2-X)^j always has binary output, G_j(1)=1, and
G_j(243/128)=(13/128)^j tends to zero through positive values.
Binary output is also essential:
allowing unrestricted integer outputs removes the coefficient bound on P;
128X-243 then vanishes at r. The rationality restriction in the proof
cannot just be dropped: at the golden ratio, X^j(X^2-X-1) gives infinitely
many three-term zero evaluations.


## Controls

This theorem is a binary-language statement, independent of Collatz.
It is used only to obstruct a proposed universal filter repair. It does
not establish convergence for 3x+1, 3x-1 or 5x+1. A formal independent
block language is not the orbit of one positive integer. Any application
to such an orbit must prove its membership in the selected language and
pay its original entry clock separately.
