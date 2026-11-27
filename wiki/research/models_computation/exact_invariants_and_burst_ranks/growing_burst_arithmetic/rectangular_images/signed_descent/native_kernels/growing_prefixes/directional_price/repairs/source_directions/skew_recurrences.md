---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/skew_recurrences
title: "Dual skew, shift dependence and rational descriptions"
desc: "A complete conditional binary exclusion with its inverse structural input left open."
tags: []
sources: []
created: "2026-10-28T23:15:00Z"
updated: 2026-10-29T01:40:10Z
---

# Dual skew, shift dependence and rational descriptions

***

Fix p>q>=2 coprime, R=p-q, r=p/q, and one positive integer path
qy_(j+1)=py_j+R epsilon_j. At N,L=floor(alpha N), let
T_(k,i)=epsilon_(N+1+k-i), 0<=k<L,0<=i<=N, Lambda=ker_Z T, and
v_i=y_(N+1-i). The path supplies the whole finite word through N+L.
Logarithms in the exponential rates are natural logarithms.

## The source gives a small dual direction

The exact recurrence gives q^L|Phi(a) for all a in Lambda, where
Phi(a)=sum a_i v_i. There are two disjoint alternatives: Phi=0, or
Phi(Lambda)=GZ with G>0 and q^L|G. In the latter case

    f=pi(v)/G is a nonzero member of Lambda^*,
    ||f||_2<=||v||_2/q^L,
    ||v||_2^2<(y_0+1)^2 r^(2N+2)/(1-r^-2).

Consequently the dual skew 1/lambda_1(Lambda^*) is at least a fixed
source-dependent constant times exp(kappa N), with
kappa=alpha log q-log r. This uses the SAME y_0 for all N.

## The zero-functional and rational-gluing branches

If Phi=0, rational row-space duality gives y_j=H(S)epsilon_j for
1<=j<=N+1, deg H<L. Thus

    [(qX-p)H-R](S)epsilon_j=0, 1<=j<=N.

The polynomial is nonzero because its value at p/q is -R. If its
degree is d, reversing it gives a denominator with nonzero constant
term. For F(X)=sum_(j>=1)epsilon_j X^j one obtains P,Q with
Q(0)!=0, delta=max(deg P,deg Q)<=d<=L and

    F=P/Q mod X^(N+d+1).

Degree zero means the corresponding zero digit tail and is included.
When N>=L+3 this order is at least delta+L+4.

Call a weak jump at (N,L) the existence of such P,Q with delta<=L+2
and order at least delta+L+4. The finite test uses letters through
2L+5 at its largest allowed delta, so it is run only when N-L>=5.
It agrees with direct rational rank tests on all retained boundary cases.

Weak jumps at every sufficiently large consecutive N glue. At adjacent
scales each approximation order strictly exceeds the sum of their degree
bounds, since L_(N+1)<=L_N+1. The cross numerator vanishes identically.
Thus F is rational. A binary rational series is eventually periodic:
an eventual rational recurrence evolves a finite set of consecutive
binary states deterministically.

If h is a period starting at t, put

    C_h=sum_(j=0)^(h-1)epsilon_(t+j)p^(h-1-j)q^j,
    D=(p^h-q^h)y_t+R C_h>0.

After k periods D is multiplied by p^(hk)/q^(hk). Integrality forces
q^(hk)|D for every k, impossible for the fixed positive integer D.
This step uses gcd(p,q)=1 and positive carry; it does not require
gcd(q,R)=1 in the more general recurrence with R>0.

## The missing inverse statement

For fixed alpha and c_0>0, SRD(c_0,alpha) is the following eventual
statement: for all sufficiently large N and every binary word on the
declared window, skew at least exp(c_0 N) implies a weak jump.
If SRD holds for some0<c_0<kappa, the preceding two alternatives yield
weak jumps at every sufficiently large scale of any fixed positive path,
and hence exclude that path. **SRD is unknown.** This is a conditional
consumer, not an equivalence or a strictly weaker keystone classification.

## A necessary threshold from the infinite ceiling control

The auxiliary recurrence 2y_next=3y+(y mod2), y_0=1, defines a positive
integer at every step and satisfies y_next>y. The positive-period numerator
argument proves its digit sequence is not eventually periodic. Thus the
gluing argument shows that it has infinitely many scales without a weak
jump. At any such scale Phi cannot vanish, and the dual bound gives

    skew >= exp((alpha log2-log(3/2)-o(1))N).

Consequently universal SRD(c_0,alpha) is false whenever
0<c_0<alpha log2-log(3/2). This is an analytic obstruction from one
infinite positive integer ceiling source, not an extrapolation from the
finite skew table. It does not construct an ordinary Collatz orbit.

At alpha=3/4, [[theory/models_computation/growing_burst_arithmetic/L8219_binary_nonjump_skew_family/_index|the unbounded delayed binary family]]
raises the necessary lower threshold to(log(7/4))/4, about0.139904.
It refutes the proposed calibration about0.114395. A useful SRD rate
between that lower threshold and the9/8 upper threshold about1.441798
remains unknown. The family changes its source with the scale; the
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/alphabet_and_moments/binary_family|source-charge calculation]] keeps source-restricted
inverse statements distinct from universal ones.

## Shift dependence and its exact loss

Write W_s(j)=epsilon_(j+s), V=span(W_0,...,W_(L-1)) on1<=j<=N+1,
and let w be an integer vector outside V with delta=dist(w,V). For an
integer r>=1 with L+3r<=N, restrict to1<=j<=N+1-r. If

    W_0,...,W_(L+r-1),w,Sw,...,S^r w

are independent, their integer exterior product has norm at least one.
Subtracting the shifted approximation to w leaves every shifted error
of norm at most delta. The digit vectors have norm at most sqrt(N+1).
Therefore

    1<=(N+1)^((L+r)/2) delta^(r+1).

This is polynomial in N only when the exponent is bounded; fixed r does
not give a uniform polynomial estimate. A choice r of order log N gives
an exponential estimate, and r proportional to N gives a polynomial one.

If independence fails, dependent digit windows give a recurrence of
degree at most L+r-1. Otherwise there is B(S)w=C(S)epsilon, with B
nonzero, deg B<=r and deg C<=L+r-1. This does not bound C's height,
support, sign or span. For the primitive source class,
[[theory/models_computation/growing_burst_arithmetic/L8214_source_filter_content_charge/_index|the native operator and its
content charge remain unavoidable under the additional extended rank]].

The recurrence branch can use enlarged jumps delta<=L+r and order
delta+L+r+4. If r>=1 grows with increments at most one, such jumps at
all sufficiently large scales still glue. The finite window dependence
supplies the needed order when N-L>=3r+2; r=O(log N) satisfies this
eventually. This repairs the indices, not the inverse statement or the
availability of a gluing chain.

## First tests and precise scope

For periods t=L+3 the retained examples at N=40,80,120,160,200 have no
weak jump; their exhibited nonzero dual vectors give lower bounds on
log(skew)/N of0.262462,0.262262,0.354876,0.347203,0.371625.
Periods L+4 and L+6 are also retained. Those finite period tests establish no unbounded counterfamily or
eventual threshold violation; L8219 is a separate analytic construction. In particular a finite
example, even at a much larger rate, would not refute eventual SRD.

At N=40 and80 the L+3 examples have relations found with shift allowance
r=2 and full filters. Their last operator coefficient is zero; the
remaining coefficient pairs are
(-47357535,-25173281) and
(257517577502239739,-213475875889198736). They are not native chart
operators. Two-period tests with(11,13) and(17,19) instead have weak
jumps; some relations have constant B and long filters. Order alone
does not produce a new positive expanding source path. The
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/evidence/_index|retained words and exact relation checks]] preserve
these tests without interpreting LLL basis vectors as shortest vectors.
