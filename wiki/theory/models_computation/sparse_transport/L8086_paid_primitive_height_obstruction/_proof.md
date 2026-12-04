---
name: theory/models_computation/sparse_transport/L8086_paid_primitive_height_obstruction/_proof
title: "Incompatibility of primitive-height forcing and its source budget \u2014 proof"
desc: "Complete author argument with its exact scope."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T23:18:50Z
---

# Incompatibility of primitive-height forcing and its source budget — proof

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

L8083's primitive-source-line lower bound gives the following sufficient condition for forcing a nonzero affine image off its source line:

    Y_t > d H (A^D-B^D)/M                        (10.1)

for a norm-H form with Phi!=0 to detect. This is valid; it needs no
statistical model. But its source cost cannot be omitted.

To get a contradiction from contact w, the same form would need

    H rho^D (Y_t+d) < B^w.                      (10.2)

Combining these two STRICT sufficient inequalities requires

    d H^2 rho^D (A^D-B^D)/M < B^w.              (10.3)

For D>=w and H>=1 the ratio of the left side to B^w is at least

    (d/M) rho^w (rho^w-1).

It exceeds one for every w>=40. This threshold is checked with integers:

    d A^39(A^39-B^39) < M B^78,
    d A^40(A^40-B^40) > M B^80.

Monotonicity proves all larger widths. Hence (10.1) and (10.2) are
INCOMPATIBLE for w>=40,D>=w. Waiting farther along the same orbit cannot
repair this particular bound. The conclusion is an exact obstruction to
these two sufficient tests, not a counterexample to primitive detection
or to every later-window selection rule.

It applies to the L8080 polynomial family even after its allowed
deflation. Starting with width r, its final degree and contact are
D=2r-s-1, w=r+s, with M^s<=4r^2. Since M>256,
4r^2<M^((r-1)/2) for r>=2, and r=1 has s=0. Thus D>=w.
A different detector, extra valuation, or a new degree/contact tradeoff
could avoid this obstruction; merely making Y_t larger does not. This comparison uses the nominal degree bound D=N-1. A better degree after removing trailing zero coefficients is a different tradeoff and is not ruled out.

## Verification scope

The argument is author-recorded. The linked finite evidence checks its retained arithmetic witnesses and controls; it does not establish the missing all-height selector or the full occupation estimate.
