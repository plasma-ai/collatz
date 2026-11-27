---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements
title: "Paid periodic windows and the polynomial pair-height gap"
desc: "A periodic subclass is excluded, one polynomial relation is uniformly small, and the remaining cofinal source-avoidance bound is explicit."
tags: []
sources: []
created: 2026-10-28T01:32:00Z
updated: 2026-10-28T12:22:50Z
---

# Paid periodic windows and the polynomial pair-height gap

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/evidence/_index|evidence/]]: Periodic Gaussian forms, all small polynomial words, degree filtrations, unit-elimination families and full source prices are reconstructed.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/periodic_limits|periodic_limits]]: The sparse Gaussian sufficient estimate fails beyond period nine; its failure leaves a paid polynomial family available on tested period-ten inputs.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/selection_limits|selection_limits]]: The explicit remainder survives a failed cone observation; generic real and lattice estimates do not bound the required integral escape.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/_index|terminal_lifts/]]: An inhabited odd class and a bounded forward recurrence isolate the remaining cofinal height problem; exact lifting and pricing failures constrain repairs.

***

The target is L528, through the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/_index|whole arithmetic sketch]]. This refinement
addresses only binary ramps $m_j=j+1+\epsilon_j$. Every closed claim here
is author-recorded at tier zero. No solution of the general binary-ramp
problem, arbitrary no-33 separation or L528 is claimed.

## What the complete chain holds

| Link | Standing |
| --- | --- |
| Full original-source rectangular prices and one nonzero pair | L4470 |
| Full-kernel evaluation rank two for $n\ge2$ | L4471; this places no bound on the price of escape |
| An explicit rational real-gap sufficient condition | [[theory/models_computation/burst_compression/L4474_real_gap_source_avoidance/_index|L4474]]; its cofinal paid supplier remains open |
| Cofinal local periodic windows of period at most nine | [[theory/models_computation/burst_compression/L4475_periodic_binary_ramp_windows/_index|L4475 excludes ordinary integer values]], retaining the original prefix |
| One integral polynomial relation of degree $n^2$ and coefficient height $(2n+1)^7$ | [[theory/models_computation/burst_compression/L4476_short_polynomial_relation/_index|L4476]]; not a spanning or source-avoiding family |
| Full specialization at degree $n^2$ for every word and order | [[theory/models_computation/burst_compression/L4477_degree_square_full_span/_index|False by L4477]] at $n=3$ and local $001000000$ |
| A family with two evaluated directions within a paid quadratic budget | [[theory/models_computation/burst_compression/L4478_paid_polynomial_pair_supplier/_index|L4478 is open]]; its integer-divisibility consumer is proved |
| Six independent integer kernel directions at every $n\ge400$ | [[theory/models_computation/burst_compression/L4492_six_paid_kernel_directions/_index|L4492]]; a useful source subspace still needs selection |
| Arbitrary no-33 runs and a reduction covering all H2 sources | Open, separate from the binary-ramp selection problem |

One remaining sufficient supplier asks for pair rank two at $M=18n$:
polynomial degrees at most $n^2$, coefficients at most $2^{16n^2}$, and
cofinally many orders for each fixed infinite word. Its complete margin is
larger than $n^2/2$ for $n\ge25$. The word and proposed ordinary integer
stay fixed. Full local-kernel rank is sufficient but unnecessary.

## Integral unit elimination and its finite test

The normalized polynomial matrix is exactly

$$A_{ik}(Y)=Y^{u_{i-k}},\qquad
u_h=\binom h2+C_{M+h}-C_M,\qquad
\frac{|h|(|h|-1)}2\le u_h\le\frac{|h|(|h|+1)}2.$$

Expanding $A(Y)R(Y)=0$ by coefficients gives an integer zero/one matrix.
A row with a unit coefficient solves one variable by an integral substitution.
Record that substitution, remove the row and column, and repeat. This is
invertible on the integer solution module. It often leaves a nonunit residual;
the central three possible degree-zero diagonals do not prove full unit
elimination. The checker lifts every residual solution through all recorded
substitutions and verifies every original coefficient identity.

There are two explicit residual constructions. Hermite transformations compute
the saturated integer residual kernel before lattice reduction and lifting.
Rational row reduction instead clears each free column's full denominator;
it gives a rational spanning family and makes **no saturation claim**. Both
specialize with all of $9^L$ paid, then take full coordinate content and
retain the complete resulting prices. A primitive vector need not be part of
a saturated family. Index one is unnecessary for the pair consumer.

At $L=n^2$, saturated coefficient kernels give these exact diagnostic profiles:

| Word | n | Maximum polynomial coefficient | Largest selected specialized vector, bits | Minimum complete margin, bits |
| --- | ---: | ---: | ---: | ---: |
| Center defect | 8 | 66 | 207 | 597 |
| Thue--Morse | 8 | 110 | 207 | 596 |
| Period ten, 1010010100 | 8 | 68 | 207 | 597 |

The first two are different finite inputs; the center defect moves with the
anchor and is not an infinite witness. The Thue--Morse and periodic inputs
are each taken from one fixed infinite word. The complete profile check also
covers the same three classes at $n=4,6$.

For the alternative $M=18n$ profile, rational free columns on the same infinite
Thue--Morse word give:

| n | Maximum polynomial coefficient, bits | Last selected specialized height, bits | Minimum complete margin, bits |
| ---: | ---: | ---: | ---: |
| 8 | 356 | 553 | 676 |
| 10 | 892 | 1194 | 744 |
| 12 | 1793 | 2231 | 577 |

All local ranks are $n+1$, so their paired ranks are two. The rank proof of
L4471 works at these anchors without change: its prohibited zero block
starts strictly after degree $n$. The coefficient maxima are below
$2^{16n^2}$, but no asymptotic height estimate follows from these three orders.
The margins are conservative integer lower bounds using the full uniform
original denominator, after dividing complete coordinate content. The full
raw polynomial coefficient price is also checked.

## The degree counterexample and its tested repair

The exact local word $001000000$ at $n=3$ has polynomial basis degrees
$2,4,5,10$. Degree nine supplies only three specialized directions, whereas
the full local kernel has four. Yet the degree-nine family already has pair
rank two, coefficient height one and at least $104$ bits of complete margin.
At degree ten full spanning is restored with coefficient height one and last
selected height $33$ bits. This repairs the failure by asking for the quantity
used by the consumer, rather than assuming a full-span theorem.

All $584$ local words at $n=1,2,3$ are checked. There are $26$ failures
of degree-$n^2$ full spanning, all at $n=3$; all are repaired at the pair
level without increasing the degree. All $576$ words at $n=2,3$ have paid
pair rank two. The rank-one words $010$ and $110$ at $n=1$ are retained.
These exact finite facts refute the all-order spanning claim and test the
paired repair; they do not prove cofinal selection.

## The unresolved estimate and the next test

The degree-sum bound and coefficient-cube fibers now give
[[theory/models_computation/burst_compression/L4492_six_paid_kernel_directions/_index|six paid independent integer kernel directions]]
through primitive exterior specialization. This does not bound a second
independent **source pair**. Exact rank-one planes show the distinction,
and scalar Padé primitivity alone does not force a weighted certificate.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/selection|remaining subspace selector]]
has a tested companion-and-saturation repair but no cofinal theorem.
Generic determinant bounds still cost order $n^3\log n$ for a full
coefficient basis; the fixed-rank construction avoids needing that basis.

A concrete continuation is to exploit the Toeplitz symbol and quadratic degree
envelope to bound only the residual directions needed for pair rank two. The
unit-elimination, shortened-degree, period-ten and Thue--Morse tests above are
its first tests. A uniform inequality on that residual, or a direct paid
real-gap selector, is the missing mathematical input. More sampled success
alone cannot provide it. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/selection_limits|tested alternative
estimates]] and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/periodic_limits|periodic boundary]] state what
failed and what remains available.
