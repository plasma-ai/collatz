---
name: theory/models_computation/sparse_transport/L8083_primitive_zero_carry_cost/_proof
title: "Primitive source-line lower bounds and carry growth \u2014 proof"
desc: "Complete author argument with its exact scope."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T23:18:50Z
---

# Primitive source-line lower bounds and carry growth — proof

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

Fix the offset t and write Z_j=sum c_m Y_(t+j+m) and
b_j=sum c_m epsilon_(t+j+m). The recurrence gives
B Z_(j+1)=A Z_j+Md b_j. If Z0=0, then k_j=Z_j/(Md)
is integral: start at zero and use gcd(B,Md)=1. Thus

    B k_(j+1)=A k_j+b_j, k0=0, |b_j|<=H.          (4.1)

These carries need not be bounded. If |k_j|>H/M, its sign cannot change
and |k_(j+1)|>|k_j|; an indefinite continuation grows exponentially.
The small binary control in the signed-propagation proof already has this behavior with
2<=H<2^2. More significantly, actual primitive zero forms on all four
retained native finite paths leave this region, though their norms exceed
B^2. This defeats bounded carry for arbitrary native annihilators, not
the conjecture or an infinite native continuation.

For a fixed c on an infinite native path,

    eta=lim Y_(t+j)/rho^j > 0,
    lim Z_j/rho^j=C(rho) eta.

If the carry is bounded, C(rho)=0; together with Z0=0, the affine identity
below gives Phi(c)=0. Conversely Phi(c)=0 implies C=(BX-A)h, and at every
shift Z_j=Md sum h_m epsilon_(t+j+m), a bounded carry. Thus bounded
carry on an infinite path is exactly the source-independent case already
deflated by L8080. A nonzero source-line image necessarily leaves it.
Existence of this limit supplies neither a contradiction nor exit payment.

### A complete lower bound, not an empty search

At a native t>=1 put v_t=Y_t/d, with gcd(v_t,M)=1. For D>=1,

    B^D Z0=U Y_t+Md V,
    U=sum c_m A^m B^(D-m),
    V=sum c_m sum_(j<m) A^(m-1-j)B^(D-m+j)epsilon_(t+j).

If Z0=0 and Phi=(U,V)!=0, then U=kM,V=-k v_t with k nonzero.
Each binary coefficient of V has absolute value at most (A^D-B^D)/M.
Every such form therefore satisfies

    H >= M v_t/(A^D-B^D).                         (4.2)

This bounds EVERY representative, not just a selected lattice vector. It
is weakest at the largest available D. At t=1 and that D, on the unchanged
native fixtures, it gives:

| Original | Bitlength of ceiling of (4.2) | 40-coordinate retained primitive norm bits | Carry passes H/M on this finite path |
| --- | ---: | ---: | --- |
| random | 253 | 1537 | yes |
| Thue--Morse | 250 | 1535 | yes |
| increasing runs | 253 | 1537 | yes |
| negative-2/3 code | 252 | 1474 | yes |

Since B^2=2^126, NO form in the H<B^2 band on any available
window of these sources tests the nonzero source line. A retained basis of the full integer annihilator lattice at t=1,N=40 is verified against unimodular HNF: its 38 vectors in the band have Phi=0, while its remaining vector has the nonzero image and expanding carry recorded above. The complete lower bound, not absence of an LLL hit, proves the
first statement. A basis was not mistaken for all short vectors.

**Remaining carry-selection input.** A finite automaton needs a bounded state set
for primitive source-line carries, or a paid consequence of leaving it.
Boundedness fails on native finite primitive forms at larger norm. The
tested low-norm band contains no primitive forms on these fixtures.
No all-height theorem here turns a carry-box exit into a new affordable
detecting window. That implication is OPEN, not refuted by source-free
examples or the different-ratio control.

## Two prime divisibilities at different boundaries

At Z_t=0, the forward equation gives B|b_t. Backward it gives

    A Z_(t-1)=-Md b_(t-1), so 3^21|b_(t-1).       (5.1)

These are different integers. Their moduli cannot be multiplied to bound
either one. The backward small-mass threshold 3^21 is actually smaller
than the forward threshold.

A native same-source witness comes from the retained Thue--Morse code,
whose initial digits in the assets' complement convention are 1,0,0,1.
At t=1 set

    h=1-X, c=(BX-A)h=(-A,A+B,-B).

Then Z_t=Md(epsilon_t-epsilon_(t+1))=0, but

    Z_(t-1)=Md, Z_(t+1)=-Md,
    b_(t-1)=-A, b_t=-B.

Both separate congruences hold. The forward boundary -B is not divisible
by B*3^21, although ||c||_1=2(A+B)<B*3^21. Each retained original has a
checked witness of the same kind. Thus automatic product propagation is
FALSE on actual positive native sections.

Its exact scope matters: Phi(c)=0 and L8080 removes it. It does not
refute a future two-place theorem on primitive forms. L8079/L8081 are
the substantive repair already available: prescribe an actual past
residue and pay both quotient distance and full integer lift. Their
fixed-period obstruction and finite costs remain. A new adaptive rate
does not follow from (5.1); that rate remains OPEN.

## Verification scope

The argument is author-recorded. The linked finite evidence checks its retained arithmetic witnesses and controls; it does not establish the missing all-height selector or the full occupation estimate.
