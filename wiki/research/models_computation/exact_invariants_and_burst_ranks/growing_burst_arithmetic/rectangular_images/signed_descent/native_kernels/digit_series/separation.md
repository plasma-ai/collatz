---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/digit_series/separation
title: "Useful directions and failed closures"
desc: "Exact short-basis and equal-value counterexamples, finite useful-row tests, and the remaining source-conditioned separation problem."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T08:30:00Z
---

# Useful directions and failed closures

Use P=243, Q=128, R=115 and lambda=Q/P as in the
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/digit_series/_index|paid digit-series sketch]].
All counterexamples and computations below are author-recorded. Finite
changing sources are never treated as one infinite ordinary source.

## A short vector does not give a short basis

At N=5(t+1), M=6(t+1), set only epsilon_(N+1), epsilon_(N-1),
epsilon_(N-2) equal to one. The Toeplitz constraints reduce to

    a_h+a_(h+2)+a_(h+3)=0,       0<=h<t.

All columns t+3,...,N are zero. The elementary norm argument in
[[theory/models_computation/growing_burst_arithmetic/L8193_binary_toeplitz_height_obstruction/_index|L8193]]
shows that any integral row nonzero on the recurrence component has

    H^3>(7/5)^t/43.

Thus every integral spanning family needs an exponentially tall row.
Exact HNF kernels, with LLL changes checked to preserve their integer
span, give the following heights on the three-dimensional component:

| t | Three heights |
| --- | --- |
| 8 | 2, 2, 2 |
| 16 | 5, 5, 6 |
| 32 | 28, 41, 54 |
| 64 | 1879, 1879, 2745 |
| 128 | 7792744, 8407925, 8461737 |

The result is stronger than an unfavorable HNF output: it lower-bounds
every nonzero integral vector on that component. It refutes a uniform
polynomial-height basis assertion for binary Toeplitz systems at fixed
aspect. It does not refute a restriction conditional on one infinite
positive source, and the zero columns still give cheap useful rows.

For comparison, d variables and t<d binary equations have a nonzero
integer kernel vector of polynomial height at fixed t/d<1. Compare
(H+1)^d vectors with coordinates in {0,...,H} against at most
(dH+1)^t images. The sufficient inequality H^(d-t)>(2d)^t gives
two equal images. Their difference has height at most H. This proves
existence of one short vector, without a useful-evaluation guarantee.
Even a short spanning family would need a conditioning bound before
its individual evaluation estimates implied a whole-space angle bound.

## Determinants and shifts do not pay the gap

For an independent set of Toeplitz rows T, put G=T T^T and
w=(1,lambda,...,lambda^N). Exact rational projection gives

    dist(w,rowspace T)^2=integer/(P^(2N)det G).

If nonzero, the distance is at least P^(-N)/sqrt(det G), and binary
rows give det G<=(N+1)^rank(T). This is an integer-minor floor,
not an assertion that the bound is sharp for every word. Nor does
P_theta imply the needed whole-space upper bound through a polynomial
short-basis assertion: that assertion is false.

There is an exact obstruction to using just the rational-root floor.
Write t=M-N-1 and delta=log2(P/Q). Even granting a row of degree at
most t with A(lambda) nonzero, its generic floor |A(lambda)|>=P^(-t)
would imply useful separation only under the sufficient condition

    delta(N+1)-7t>log2 H+log2(N+1).                 (L)

The sufficient price condition (Z) is

    7t-delta N+7>log2 H+K,
    K=log2((P/R)(P y_0+R(N+1))).                    (U)

The left sides sum to log2 P, while the right sides sum to at least
log2 P+2log2(N+1), since H>=1 and y_0>=1. These sufficient bounds
cannot overlap. Stronger bounds on the actual evaluation numerator
remain possible. Multiplying A by x scales its evaluation and tail by
lambda and shifts (N,M) to (N+1,M+1); this supplies no extra gain.

## Finite first tests of the single-row repair

The finite replay uses complete integer kernels from unimodular HNF
transforms and verifies that LLL preserves their integer span. It
computes the exact projection and, for each basis row, the ratio

    |A(lambda)|/((N+1)H lambda^M).

Two seeded binary words, Thue-Morse and the periodic word 01, each
of length 80, are tested at N=8,12,20,30,40 and theta=1/5,1/2:
forty banks. Six further banks use the least native realizers at
J=8,12,14, stopping at their actual lengths. All forty-six banks
have a separating basis row before source payment. The native originals
are 17460369449073319, 105146315335394367771739 and
355984186755536391139562587, respectively. Their y_0 bit sizes are
about 55.6305, 78.1523 and 89.8775. None of the tested native basis
rows satisfies (Z), so no contradiction to the consumer occurs.

An exhaustive first test of the useful-direction repair gives:

| N,M | Words | Words without a separating basis row |
| --- | --- | --- |
| 4,6 | 64 | 0 |
| 6,9 | 512 | 0 |
| 8,12 | 4096 | 0 |

The worst returned maximum ratios are, respectively,

    19487638017189/4398046511104,
    50031545098999707/3940649673949184,
    328256967394537077627/9223372036854775808.

These tests do not minimize over all rows or establish an asymptotic
bound. The surviving question is one useful row below the fully paid
cutoff at unbounded dimensions, on the same original. It does not
require a short basis.

## Shared rational values are not functional identities

For Padé pairs (A,B),(A',B') of degrees at most N and order M,
the determinant D=AB'-A'B has ord_0 D>=M. If both have exact
source-zero value, then D(lambda)=0. Thus D=0 or x^M(Px-Q)
divides D. Since deg D<=2N, functional uniqueness is forced when
M>=2N. At the useful aspect theta<1 there is room for nonzero D.

A literal native counterexample uses word 011010011001, N=8, M=12,

    y_0=63821928085901753219015296,
    x_0=19979038357325766225083047.

The coefficients of A, in ascending order, are

    [-72983997293,275942597881,-564303295521,-219955740903,
     985471596940,833482993266,636849473306,-692531858744,147409563118].

Take A'=A+128-243x-128x^4+243x^5, and form B,B' by truncating
Af,A'f through degree eight. Both evaluations A(lambda),A'(lambda)
are nonzero and both pairs have exact source-zero value. Nevertheless,

    D=x^12(277673312500736-375853042777320x
             -394731641848812x^2+222974189591570x^3-35820523837674x^4)

is nonzero and vanishes at lambda. The finite checker reconstructs
the two rows, determinant, rational values and all native conductors.
It pays their maximum height 985471596940. Equal rational values
therefore do not imply a common rational function or periodic digits.
A stronger cross-window height/order estimate is still unknown.

## Real forcing labels are automatic

Every infinite binary word, without an integer-source hypothesis, has

    u_j=(1-lambda)sum_(k>=0)epsilon_(j+k)lambda^k,
    0<=u_j<=1,
    u_j=(1-lambda)epsilon_j+lambda u_(j+1).

Hence u_j<115/243 forces epsilon_j=0 and u_j>128/243 forces
epsilon_j=1. The overlap window has width 13/243. At equality with
128/243 the formal word 0111... has first digit zero; replacing the
strict upper inequality by a weak one needs exclusion of that tail.
It is excluded on a positive infinite integral path by eventual
periodicity, but not on all formal words.

The forty-six banks are also tested with exact finite zero tails.
The two random words have free fractions 7/80 and 8/80; the native
words have 1/8, 2/12 and 2/14. Selecting rows indexed by forced
positions never raises the Toeplitz rank. These classifications concern
only those finite tails. The forcing identities hold for every code,
so they supply no independent restriction.

Requiring the shared integer part C rho^j=y_j+u_j is a valid repair.
Substitution returns the native recurrence and the source price (Z),
or equivalently the necessary projected scale of
[[theory/models_computation/growing_burst_arithmetic/L8192_scaled_native_dual_condition/_index|L8192]].
It leaves the useful-row separation estimate open.

## Finite vacuity is not proved

An estimate y_min(J) comparable to 64^J is an empirical counting scale,
not a proved lower bound for the least positive native survivor. Even
y_min(J) tending to infinity would exclude every fixed positive infinite
calibration path. Counting 2^J residue classes modulo Q^J does not
control their least positive atom and cannot be used to assume this
conclusion.

The separate implication M>2N+1 implies trivial kernel is false.
For the all-zero six-digit word, N=2 and M=6, every constraint is
zero and the kernel is Z^3. The positive native finite realizer
y_0=347445674377216 is 106 modulo 115 and passes all conductors.
The checked absence of affordable rows on the selected native banks
is a finite observation, with no universal finite-vacuity theorem.

## Arbitrary-conductor tests and consequence

Seven twelve-burst native banks retain original sources 27, 703,
2^61-1, 2^127-1, and the primitive short-chain sources for r=4,8,32.
The short chains replay the original and companion acquisition clocks
86 and 78, full primitive gcd one, and the grouped coefficient
9^(r-1)-8^(r-1). Exact l1 image-coset minimization at 27 and 703
gives price ratios (2^45+27)/2^45 and (2^45+705)/2^45, both
strictly above one. Their retained integer lifts have about 98.45
and 117.16 bits. The two Mersenne sources require initial ternary
tolls 57 and 124; no tested signed row is dominant, and some image
lifts have hundreds of bits. None of these finite prices refutes
eventual amortization on a fixed source.

The actual return triples (p,Q,B) in Qx'=px+B are (9,8,-5) and
(2187,2048,-2363) for 3x-1 at 5 and 17, and (125,128,39) and
(125,128,51) for 5x+1 at 13 and 17. Their full fixed defects are
zero. In the general chart z=(q-2)x+c, these signed cycles have
zero normalized real anchor, and these quinary cycles have unbounded
normalized anchor on repetition. The positive finite place-value gap
used in the calibration is absent. The finite kernel identities alone
exclude neither control and imply no quinary divergence statement.

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/evidence/_index|durable finite replay]]
contains every stated input. The strongest live repair seeks a bound on
one actual geometric evaluation numerator with its original-source
cutoff, then retains the variable diagonal and integer lifts when
extending it to arbitrary conductors. The basis obstruction leaves
that repair open precisely because its expensive recurrence component
coexists with cheap useful directions. No sourcewise estimate or
full-target bridge is proved.
