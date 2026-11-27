---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/coefficient_sections
title: "Complete weighted coefficient sections"
desc: "A full integer coefficient construction and its finite certificates isolate the open joint degree and height estimate."
tags: []
sources: []
created: "2026-10-30T11:40:00Z"
updated: 2026-10-30T14:06:55Z
---

# Complete weighted coefficient sections

***

Use the conventions and weighted price theorem L12766. The uniform claim
L12767 remains open. The construction here restores the complete integer
coefficient lattice before evaluating or pricing any original.

## Full coefficient lattice

For a weighted cutoff D, use the coefficient slots (j,k) with
0<=j<=D+w_k. A negative cap admits no coefficient in that coordinate.
The equations B_imposed(T)V(T)=0 give an integer matrix K_D on these
slots. Its complete coefficient lattice is ker_Z K_D. The unweighted
control uses 0<=j<=d for every coordinate instead.

One efficient way to find its rational span starts with polynomial graph
rows [I | B_imposed^t] over Q[T]. Put weight -w_k on the first coordinates
and a residual penalty n(max e+1)+1 on the remaining coordinates. Cancel
equal leading positions by exact monomial row operations until the
leading positions are distinct. The zero-residual rows lie in the kernel.
Their allowable monomial shifts through D generate the bounded rational
space whenever the usual predictable-degree property applies. The finite
certificates below independently verify completeness, so their warrant
does not depend on this discovery algorithm or a degree-penalty heuristic.

Let V be r independent integer coefficient rows in that rational kernel,
obtained for example by clearing the graph rows and including their shifts.
Let C be a square column basis for the full image V Z^N in Z^r. Then

    S=C^(-1)V

is integral, since each column of V is in C Z^r, and its columns generate
Z^r. Thus its row lattice is primitive: if x is an integer row in its
rational span, write x=aS and choose an integer right inverse J of S;
then a=xJ is integral. Consequently S is a basis of the saturation of
the original row lattice. If the rational span is ker_Q K_D, it is exactly
ker_Z K_D. This keeps every coefficient prime; reducing a basis over Q[T]
without this step need not preserve a native-unit section.

For each retained coefficient basis, the checker proves:

1. every row is in the exact polynomial kernel;
2. the r rows are independent over Q;
3. K_D has rank N-r modulo the prime 1000003;
4. the full column index of the retained r-by-N coefficient matrix is one.

The first two give rank_Q K_D<=N-r. The modular lower bound gives the
opposite inequality. The primitive-index check then proves that the
retained rows form the complete integer kernel, at all primes. The
modular calculation is a dimension certificate, not an integrality
substitute. Integer LLL within that complete lattice changes its basis
only; every emitted polynomial identity and evaluated original is checked.

## Retained weighted sections

In the table, the local mask convention is
epsilon_(6n+1+j)=bit_j(mask), 0<=j<3n-1, with all other bits zero.
The expensive n10 word has this local block:
11000001000111111111111110011. Exact full prefixes and all coefficient
basis rows are in evidence/assets/weighted_sections.json.

| n and word | cutoff D | complete rank | log2 M_V | log2 F_3 |
| --- | ---: | ---: | ---: | ---: |
| 3, mask54 | 2 | 11 | 2.000 | 3.000 |
| 4, mask204 | 1 | 10 | 2.807 | 3.830 |
| 6, mask21845 | 0 | 23 | 2.585 | 0.700 |
| 10, mask237124727 | 0 | 17 | 33.363 | 28.212 |
| 10, expensive | 2 | 12 | 42.673 | 44.675 |

Each selected row has U(0) prime to 3, hence delta_3=0 and a nonzero
complete original at every 3-integral pin. F is for the primitive evaluated
integer row; the polynomial mass bound also prices the uncleared-content
row, so taking the primitive row cannot invalidate it. Every displayed
row pays the full p=129 original bill. The data also retain cutoffs one
for n3, seven for n6, and one for the expensive n10 word. All thirteen
weighted and unweighted coefficient spaces have a ternary unit.

The expensive word's cutoff-one space has rank one. Its generator has
log2 M_V=429.716... and primitive evaluated log2 F_3=428.115... . Every
nonzero vector in this space gives the same primitive evaluated direction.
The cutoff-two row improves the price by a factor exceeding 2^300, checked
by an exact rational inequality. A minimal degree choice is therefore
not a minimizer of actual useful-original price. Both rows still pay
their particular finite original bill; the example does not refute a
uniform quadratic price with a sufficiently generous constant.

The unweighted controls retain complete spaces at degrees 5,8,18,42,43
for these same five words. Their selected native-unit primitive F values
have logarithms 13.799...,9.510...,0,79.415...,92.802... . The coefficient
spaces, rather than just selected output rows, are retained so completeness
and coefficient primes can be checked independently of the constructor.

## Integral polynomial image test

A stronger sufficient identity is

    B(T)V(T)=product_(j=1)^(2n)(T^j-1) e_n.

The two retained integer polynomial vectors establish this at n3 mask54
and n4 mask204, at degrees 30 and 53. Their primitive evaluated F values
have logarithms 93.821... and 170.883...; the full original p=129 bills
are paid. These are identities over Z[T], so the characteristic-five
defect of the n4 deletion module has not been discarded. No general
annihilator theorem follows from the two instances.

## Controls and next structural input

For every word in both coefficient families, the checker rebuilds a
native-five unit from the full retained space at a tested cutoff. It uses
25^D and 5^E and checks a negative direct original credit. The expensive
cutoff-one rank-one space itself has no literal native-five unit; its
cutoff-two space supplies that control. It also toggles epsilon_(6n)
to one: the imposed equations stay fixed, but row zero changes, so a
unit must be selected against the changed row. Positive pin 129, signed
pin -127 and pin zero are checked on complete originals. None of these
formal rows acquires an ordinary integer orbit or a fixed positive pin.

The open task is a uniform bound on log2 M_V+D log2 9 while retaining a
native unit. A sufficient budget is D<=3n^2+2n and
log2 M_V<=4n^2+C n log2(n+1), with one constant C for all words.
It would give leading cost 13.509775... below the full ternary credit
13.892475... . The even-column cofactor circuit supplies a native unit
with coefficient mass at most (n+1)!, but its direct degree bound is cubic.
A generic coefficient-matrix Hadamard estimate likewise gives cubic
height. A useful proof must exploit the shared exponent structure inside
the complete module, including columns that remove the noncyclotomic
local-chart obstruction. No such uniform bound is proved here.


[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/conventions|The conventions specify all profiles and original factors]]; [[theory/models_computation/burst_compression/L12766_weighted_polynomial_native_certificate/_index|L12766 proves the weighted price]]; [[theory/models_computation/burst_compression/L12767_uniform_weighted_native_certificate/_index|L12767 states the unresolved uniform estimate]]; [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/evidence/_index|the evidence checks the complete finite spaces]].


## Complete-module geometry

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/polynomial_geometry|Integral constant fibres and conditional rational height bounds]] separate algebraic lifting from its price. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/relative_initial|Relative native initial forms and signed path matchings]] provide a weaker escape criterion. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/fibre_obstructions|Exact prescribed fibres, degree jumps and circuit quotients]] delimit the live complete-module repair. The uniform supplier and unchanged-source admission remain open.
