---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/digit_series
title: "Paid digit-series separation"
desc: "An exact Padé consumer retains the original source, while a binary Toeplitz obstruction defeats the short-basis closure."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T08:30:00Z
---

# Paid digit-series separation

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/digit_series/separation|separation]]: Exact short-basis and equal-value counterexamples, finite useful-row tests, and the remaining source-conditioned separation problem.

***

The target is L529 on one unchanged positive integer. The paired binary
calibration has an exact two-place consumer, but no estimate supplies an
affordable useful row at unbounded dimensions. A uniform short-basis
closure is false. The useful-row repair remains open and survives its
finite first tests. All statements here have author standing; no
independent verification or strictly weaker keystone classification is
claimed.

## The calibration and its source

Put P=243, Q=128, R=P-Q=115, lambda=Q/P and rho=P/Q. The guarded
recurrence is

    Q y_(j+1)=P y_j+R epsilon_j,       epsilon_j in {0,1},
    y_0 positive integral,           y_0=106 mod115.

The original Collatz source is x_0=(36y_0-251)/115. Digit zero is
the complete-burst pair (k,e)=(3,1),(2,1), and digit one is
(2,1),(3,1). Every intermediate valuation remains imposed. This is
only a paired subcase: even arbitrary unpaired tapes with k in {2,3}
and e=1 require an additional argument.

For f(x)=sum_(j>=0)epsilon_j x^j on an infinite integral path, iteration
of the recurrence gives

    C=y_0+(R/P)f(lambda)_infinity,       y_0<=C<=y_0+1,
    f(lambda)_2=-P y_0/R,
    f(lambda)_infinity=P(C-y_0)/R.

Indeed v2(lambda^J y_J)>=7J, so the normalized integral source tends
to zero 2-adically. The real normalization tends to C>=1. The two
values of f differ by PC/R>0. An eventually periodic word defines
a rational function with the same rational value at lambda in both
places, and therefore cannot be this positive infinite path. A purely
periodic word has rational source in [-1,0]. This elementary exclusion
does not cover aperiodic binary words.

## The exact consumer and the unfilled input

For a length-J prefix, take J>=M>N>=0 and a nonzero integer polynomial
A(x)=sum_(i=0)^N a_i x^i of height H=max|a_i|. Require

    [Af]_m=0 for N<m<M,
    B(x)=sum_(m=0)^N [Af]_m x^m.

The [[theory/models_computation/growing_burst_arithmetic/L8194_paid_digit_series_consumer/_index|paid consumer L8194]] proves that

    I=R P^N(-P y_0 A(lambda)/R-B(lambda))
     =-Q^(N+1)sum_(i=0)^N a_i y_(N+1-i)

is an ordinary integer divisible by Q^M. It has the complete bound

    |I|<=P^N H(P/R)(P y_0+R(N+1)).

Thus the strict price condition

    Q^M>P^N H(P/R)(P y_0+R(N+1))                    (Z)

forces I=0 and, for C_J=lambda^J y_J,

    |A(lambda)|<=(N+1)H lambda^M/C_J.               (NEC)

For an infinite path the same inequality holds with C by passing to
the real limit with A,N,M fixed. The source-coordinate identity shows
that this is a reversed signed native row consumer. Its Q^(N+1)
factor is evaluation divisibility on the guarded source, not primitive
content of an original affine row. Clearing rational coordinates still
requires the full gcd of both original affine coefficients and their
integer lift.

For M=ceil((1+theta)N), theta in (0,1), put

    theta_0=log2(P)/7-1,
    c=7(1+theta)-log2(P).

When theta>theta_0, the cutoff H<=2^(cN)/N^2 makes (Z) true for
every sufficiently large N on each fixed y_0. The remaining source
factor is O_(y_0)(N); the onset depends on that source. A necessary
condition is therefore

    |A(lambda)|<=(N+1)H lambda^M                    (P_theta)

for every row below the cutoff at all sufficiently large N. This is
not a converse. In particular, a violation at one finite N without
payment of (Z) contradicts nothing.

[GAP 1] Find one row satisfying (Z) and violating (NEC) on a
suitable prefix of every putative positive infinite path. A sufficient
route is an actual evaluation-numerator bound producing rows below
the cutoff that violate P_theta at arbitrarily large N. A short
nonzero vector need not have the required evaluation. Requiring all
short vectors to span the kernel is too strong: the
[[theory/models_computation/growing_burst_arithmetic/L8193_binary_toeplitz_height_obstruction/_index|exponential Toeplitz obstruction L8193]]
refutes that uniform assertion. The
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/digit_series/separation|separation tests and repairs]]
keep the single-row question distinct from this false basis claim.

## Full-target standing

The native all-conductor chart remains

    z_i=n_i+1, p_i=3^k_i, q_i=2^(k_i+e_i), b_i=2^k_i(2^e_i-1),
    Pi_i=product_(j<i)p_j/q_j,
    D_i=sum_(j<i)(b_j/q_j)/Pi_(j+1),
    z_i=Pi_i(z_0+D_i),       D_(i+1)-D_i=b_i/(p_i Pi_i).

These increments are not binary coefficients times a fixed geometric
weight. Forcing a fixed rho introduces the rational diagonal Pi_i/rho^i
and its denominator and integer-lift costs. The
[[theory/models_computation/growing_burst_arithmetic/L8191_native_twisted_kernel_divisibility/_index|native twisted kernel L8191]]
preserves those costs, but does not bound its useful direction at
growing dimensions. [GAP 2] Neither that quantitative estimate nor a
frequency theorem extending the paired calibration to all conductors is
proved.

For the full burst argument, write a=log2(3), A_r=sum k_i and
E_r=sum e_i. The exact drift identity and the author-standing
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|distinct-prefix carry bound]]
reduce the sufficient contradiction to

    A_r<=(1+epsilon)H_0+C_r,
    (a-1)C_r-E_r bounded above cofinally.

Since E_r>=r, C_r<=r/(a-1)+O(1) suffices. Strict subcritical slope
is unnecessary, whereas an unbounded positive critical residual need
not suffice. Fixed-dimensional exceptional-subspace bounds supply no
rate for C_r, exceptional coefficients or exceptional points. The
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/sources_and_controls|published scopes and literal controls]]
remain unchanged. No theorem is transported from this positive finite
ternary anchor to the signed or quinary controls.

Complete affine rows and content bookkeeping are available to other
form constructions, but delayed-bank membership and cofinal primitive
gain are not. There is no cheaper original, bounded complete envelope,
common future, or arrival/occupation estimate. Primitive-chain and
repeated-word prices remain exact, with the least positive source atom
and sourcewise occurrence still uncontrolled. The full sufficient source
estimate is L529-equivalent under the reciprocal premise; a calibration
success alone would leave the target open.
