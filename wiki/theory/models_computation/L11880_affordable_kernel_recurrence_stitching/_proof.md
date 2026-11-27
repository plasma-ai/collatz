---
name: theory/models_computation/L11880_affordable_kernel_recurrence_stitching/_proof
desc: "Affordable complete native kernels yield rational continuations that coincide across paid overlapping prefix scales."
tags: []
sources: []
created: 2026-10-29T18:14:19Z
updated: 2026-10-29T18:14:19Z
---

# theory/models_computation/L11880_affordable_kernel_recurrence_stitching/_proof

***

Fix one positive integer g_0 and an infinite native path

    8 g_(j+1) = 9 g_j + e_j,   e_j in {0,1},   r=9/8.

At a prefix scale (m,n), put N=m+n, delta_j=e_(j+1)-e_j, and

    Q_(i,j)=delta_(i+j),  0<=i<m, 0<=j<n,
    Lambda=ker(Q) intersect Z^n,  d=n-rank(Q).

A set of d independent integer kernel vectors is called complete here when
it spans ker(Q) over Q. It need not be a Z-basis. Its height is the largest
absolute coefficient. This distinction permits successive-minimum bounds;
an explicitly saturated reduced basis gives a sufficient upper certificate.

## Exact affordable height

Let

    B_(m,n)(g_0) = 8^m / ((r^n-1)(g_0+1)+2n).

Every c in Lambda with height H < B has zero entrance difference

    c(E) f_0=0,  where f_j=g_(j+1)-g_j.

Indeed Qc=0 says c(E)e_i is constant for i=0,...,m. The native recurrence
implies 8^m divides c(E)f_0. The uniform bound in L11873, whose signed tail
and all retained states are used, gives

    |c(E)f_0| < H(r^n-1)(g_0+1)+2nH < 8^m

if the difference is nonzero. This is impossible. Its shifts through m
also vanish, by the exact homogeneous recurrence for the differences.
This is propagation on the retained word; it is not an assertion that
x^j c remains an n-coordinate member of Lambda.

The strict largest integer admissible height is ceil(B)-1. No new source
representative has been chosen. If n=ceil(A m), then Bernoulli gives
r^n-1>=n/8, and therefore

    (r^n-1)(g_0+1)+2n <= (r^n-1)(g_0+17)
                               < r^n(g_0+17).

Consequently, for a fixed original source, height below

    r^(-1) (8/r^A)^m / (g_0+17)

is certainly affordable. This is exponential when
1<A<log(8)/log(9/8). The stronger exact threshold is used in the tests.
For digits 0,...,K, replace the denominator of B by
(r^n-1)(g_0+K)+2Kn. The affordability argument itself is not binary-specific.

## A complete affordable kernel supplies a finite rational continuation

Suppose d independent kernel vectors are affordable. The vector
(f_0,...,f_(n-1)) annihilates all of ker(Q), hence lies in its rational
row space. There are rational y_0,...,y_(m-1) such that

    f_j = sum_(i<m) y_i delta_(i+j),  0<=j<n.

Only these n coordinates are asserted. In particular the representation
has not been extended past its retained window.

Put y(x)=sum_i y_i x^i and

    zeta(x)=(8x-9)y(x)-1.

For 0<=j<n-1, the identity
8 f_(j+1)-9 f_j=delta_j proves zeta(E)delta_j=0. Furthermore
zeta(r)=-1, so zeta is nonzero. Let q=deg(zeta)<=m. The recurrence holds
for the first

    L=n+q-1

digits of delta. If q=0 these digits are zero. If q>0, reversing zeta and
dividing by its leading coefficient gives a polynomial Qstar(z) with
constant coefficient 1 and degree at most q. The first q initial differences give
Pstar(z) of degree <q such that the rational series

    F_(m,n)(z)=Pstar(z)/Qstar(z)

agrees with sum delta_j z^j through degree L-1. This is an identity over
Q in formal power series; no convergence or evaluation at a pole is used.
The choice of y need not be unique. The overlap argument below identifies
the resulting rational functions, when its length condition holds.

Positivity only yields the lower bound

    sum_i |y_i| >= f_(n-1) >= (g_0/8) r^(n-1).

There is no proved contradictory upper bound. A large dual vector is not
itself an obstruction or an exclusion.

## Exact stitching lemma

Take two such continuations, of orders q<=m and q'<=m', agreeing with the
same delta sequence for n+q-1 and n'+q'-1 terms. If

    n>m'  and  n'>m,

then both agreement lengths are at least q+q'. Their cross numerator
Pstar Qstar' - Pstar' Qstar has degree at most q+q'-1. Its first q+q'
coefficients vanish. Thus it is identically zero, and the two rational
functions are equal.

The strict inequalities are sufficient, not claimed necessary. Their
endpoints cannot simply be weakened. The zero series and

    z^(q-1)/(1+z+...+z^q)

have orders 0 and q and agree on q-1 initial zero differences, but are
different. The latter is precisely the difference series of the binary
periodic sequence (0^q 1)^infinity. Thus binarity does not remove the
missing coefficient at this boundary.

## Infinite-chain exclusion

Assume there is a sequence of original prefix scales (m_i,n_i) with
unbounded agreement lengths, complete affordable kernels at every scale,
and, for consecutive terms,

    n_i>m_(i+1),  n_(i+1)>m_i.

All the rational continuations coincide by the stitching lemma. Their
unbounded agreements show that the entire delta sequence is rational.
A rational recurrence of order q determines its next value from the prior
q values. Since delta takes only the values -1,0,1, its finite state space
forces eventual periodicity. Since e is bounded and delta is its first
difference, the sum of delta over the eventual period is zero. Thus e
itself is eventually periodic.

This contradicts a positive native integer source. For a period p beginning
at t, one full period has the form

    8^p g_(t+p) = 9^p g_t + C,  C>=0.

The first period difference D=g_(t+p)-g_t is a strictly positive integer.
Subsequent period differences are (9/8)^(pj) D. Their integrality would
force 8^(pj) to divide D for every j, which is impossible. Hence the chain
hypothesis cannot hold on an eternal positive native integer tape.

This proof also works for any fixed nonnegative bounded digit alphabet,
using its correct affordable height. The binary-specific missing input is
construction of the chain; the exclusion implication does not supply it.

## Verification record

Author-recorded proof, tier 0. The divisibility and signed-tail estimate
are the explicit premises supplied by
[[theory/models_computation/L11873_overlap_native_filter_family/_index|L11873's finite native-filter price]].
The rest is rational linear algebra, formal-series uniqueness and ordinary
integer divisibility. No independent review or Lean verification is claimed.
Finite calibration and the missing universal supplier are described by the
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/_index|completion research owner]].
