---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/quantitative_scope
desc: "The large-Q product charge, a small-Q quantifier counterexample and an elementary finite cover."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T16:31:59Z
---

# research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/quantitative_scope

The source is
[[../library/evertse_ferretti_2013_quantitative_subspace/_index|Evertse--Ferretti (2013)]],
Theorems 2.1--2.2. This page does not assume uniformity absent from those
statements or import their entire proof. The following calculations are
local necessary conditions and an elementary small-Q replacement.

## Large Q costs at least d log_2(d) product bits

For this application fix S={infinity,2,3}, take all twisting weights zero
outside S, and use coordinate forms at those other places. Let P be the
product of form values over S. Primitivity makes every twisted-height factor
outside S equal one. For d independent forms at each place in S and weights
with zero sum at each place, the maximum is at least the geometric mean.
Thus for a primitive integer point

\[
H_Q(z)^d\ge P(z).
\]

The ordinary coordinate/total-sum systems have determinant product Delta=1
and joint determinant height H_L=1. The latter holds because every nonzero
full minor selected from the coordinate rows and the total-sum row is 1
or -1. Theorem 2.1's large-Q hypothesis therefore includes Q>=d^{1/delta};
its small-height hypothesis is H_Q(z)<=Q^{-delta}. Together they require

\[
P(z)\le d^{-d}. \tag{1}
\]

This is necessary for that application for any admissible weights supported
on S, not a barrier to every Subspace method. Nonzero twisting at additional
prime places is outside this calculation. Weights balanced for an individual point
with P(z)=Y^{-epsilon}, Y=||z||>1 give

\[
\delta=\frac{\epsilon}{d+\epsilon},\qquad
Q=Y^{1+\epsilon/d},\qquad H_Q(z)=P(z)^{1/d}.
\]

For clarity, if ell_iv=log_Y |L_iv(z)|_v, take
c_iv=(ell_iv-(sum_j ell_jv)/d)/(1+epsilon/d). Their sum is zero locally.
Their summed maxima equal one because the untwisted local maxima multiply
to Y for our primitive points and local unimodular systems. Zero form
values would require a separate treatment; the positive burst vectors have
none in these forms. This balancing is a single-point normalization, not
a fixed family of weights across dimensions.

LTE gives sigma(e)<=1+log_2(3)+log_2(e): for odd e the ternary valuation
vanishes, and for even e it is 1+v_3(e). Equation (1) of the research
sketch and kappa_r<r give E_r<=H_0+(alpha-1)A_r+r. Apply AM--GM to the
e_i in its product formula. If A_r=o(r log r) on a fixed source, then
-log_2 P_r=o(r log r). Primitive normalization adds at most r log_2(w_0),
since the common factor prime to six divides the fixed w_0. Therefore the
ungrouped system eventually fails (1) throughout this regime. Faster burst
growth remains untreated; passing (1) would still leave the exceptions.

There is a stronger conditional statement for positive grouping. If a fixed
divergent source had e_i=1 and k_i<=K, put G=K+1. L8171's first partition
bound and g<=v_0 imply (1) can hold only if d<=2^G v_0. Its second bound
then tends to infinity uniformly over those bounded dimensions: its exponent
is (alpha-1)A_r-r up to bounded endpoint and dimension errors, and this tends
to infinity by the distinct-prefix carry argument. Thus eventually no
positive partition at any dimension meets this large-Q condition. This
leaves small-Q and other form systems available.

## Small Q: preserve the finite union, not a single-space quantifier

[[theory/models_computation/growing_burst_arithmetic/L8173_small_twisted_height_full_rank_example/_index|L8173]]
gives two independent points at Q=2, delta=1/4 with twisted height
2^{-1/2}. All normalization and determinant hypotheses hold. They refute
the literal assertion that all small points at each fixed small Q lie in
one proper space. The source's Theorem 2.2 and Proposition 4.4 print that
stronger quantifier; their proof partitions points into finitely many
archimedean classes and supports dependence within each class. A finite
union remains compatible with this test. This is an author qualification,
not a published correction or a claim about the large-Q theorem.

For the present forms an elementary finite cover avoids that issue entirely.
Every finite-place matrix is unimodular over Z_p, and the infinity forms
are coordinates. With theta_v=max_i c_iv and sum_v theta_v<=1,

\[
H_Q(z)\ge H(z)Q^{-\sum_v\theta_v}\ge H(z)/Q.
\]

Thus H_Q(z)<=Q^{-delta}, 1<=Q<C_0 and 0<delta<=1 imply

\[
H(z)\le C_0^{1-\delta}. \tag{2}
\]

Primitive integer representatives lie in a finite box. Their individual
rational lines are a valid proper-space cover for d>=2. With
C_0=d^{1/delta}, a crude count is
(2 floor(d^{1/delta-1})+1)^d-1. Balanced weights allow line height as large
as d^{d/epsilon}; this does not remove the existing primitive orbit line.
The fixed-source restriction on compatible exceptions remains open.

## Exact diagnostic inputs

The checks use integer comparison numerator(P)*d^d<=denominator(P), not
rounded logarithms, for (1). For the retained large original advanced 86
literal steps and then followed for 1668 bursts, A=7436, total complete
E=3331, and intervening E=3330. The old product has about 5221.15 bits
of smallness, the two-prime-prefix product about 5276.63, while d log_2(d)
is about 17854.11. These diagnostics decide no asymptotic claim. Other
checks include 27 through and beyond its transient, the Mersenne original
2^501-1, and the primitive short-chain families with their full conductors.
