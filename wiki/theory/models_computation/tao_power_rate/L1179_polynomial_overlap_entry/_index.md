---
name: theory/models_computation/tao_power_rate/L1179_polynomial_overlap_entry
title: "L1179: overlapping long triangles with polynomial entry cost"
desc: "One actual frequency on the central composition fiber admits two linearly overlapping deep black entries with probability comparable to the inverse square root of the conductor."
tags: []
sources: []
id: L1179
statement: "Fix an integer E>=7 and epsilon=2^(-E). For every sufficiently large integer M there is a primitive frequency modulo 3^n, n=8M, and an event in the uniform positive-composition fiber A_n=2n whose first two stopped black marked entries have columns 1 and M+2, depths d1=4M and d2=floor(n log_2 3)-4M-2E-8, and top gap between the first top and second entry g=E+3. Their black triangles based at the entry tops are disjoint and have pair-column projection overlap at least floor((4M+3)/(2 log_2 3))-M. The event has probability asymptotic to (g-1)2^(-g-5)sqrt(2/(3 pi)) M^(-1/2). For every fixed 1<s'<2 and rho>0, choosing a sufficiently large fixed block length preserves this probability order when requiring that at most a rho fraction of the sliding blocks have average part below s'. Hence a uniform exponential probability charge in the overlap size for this local successor event is false. The sum of the two depths is floor(n log_2 3)-2E-8, and no global low-white tail is refuted."
status: proved
tier: 0
depends_on: []
created: 2026-10-24T23:46:32Z
updated: 2026-10-24T23:46:32Z
---

# L1179: overlapping long triangles with polynomial entry cost

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L1179_polynomial_overlap_entry/_proof|_proof]]: An ordinary integer rounding construction creates two deep compatible entries; a central composition count makes their joint occurrence polynomially probable.

***

## Statement and conventions

Let $b_j=a_{2j-1}+a_{2j}$ and $B_j=\sum_{r\leq j}b_r$ for a uniform
positive composition of $2n$ into n parts. A point $(j,l)$ is black when

$$\left\|\frac{\xi2^{1-l}}{3^{n-2j+2}}\right\|\leq\epsilon,$$

with modular inverses used for negative powers. A point is marked when
$b_j=3$. At a black mark the remaining vertical depth is the two-adic
valuation of its nonzero centered numerator. Its top is the entry height
plus this depth. After an entry, ignore later entries until above that
top, then take the next black mark. These are the
[[theory/models_computation/tao_power_rate/notation|stopped-entry conventions]].

The black triangle based at an entry's top $(c,l)$, with ordinary odd
numerator r and conductor N, is

$$j\geq c,\quad y\leq l,\quad
 (j-c)\log9+(l-y)\log2\leq\log(\epsilon3^N/|r|).$$

All its lattice points are black by direct multiplication. When the
[[../library/tao_2019_almost_all_orbits/black_triangle_geometry|source maximal-triangle decomposition]]
is used at sufficiently small epsilon, these triangles lie in distinct
maximal components, whose projection overlap is at least as large.
The construction and probability statement need only the displayed
triangles and the stopped rule, not the full source proof.

## Consequence and scope

The [proof](_proof.md) constructs one frequency for the entire path and
counts a whole event on the central fiber. It does not choose a frequency
after observing a path. The entry event remains polynomially probable
under the typical-block-slope qualification.

This refutes charging every local overlap an exponential probability
cost. It leaves the global sparse budget L1152 and the positive mixing
hypothesis open: the two depths still fit below $n\log_2 3$, while the
central total height is $2n$. The
[[research/models_computation/tao_power_rate/fixed_height_fourier|fixed-height sketch]]
identifies the remaining global estimate.

## Standing and verification

**Proved, author-recorded (tier 0).** Integer construction, exact composition
counting, Stirling asymptotics and elementary Chernoff bounds prove the
statement. No finite computation is a premise, and no independent review
or Lean verification is retained. The proof supplies all input formulas;
no private artifact is required to reconstruct the example.

Negating the frequency preserves colors and the event probability. The
claim concerns ordinary integer residues and positive composition words,
not a single Collatz orbit. It supplies no convergence or mixing estimate
for either sign of the map or for base five.

## Roadmap

The local counterexample is complete. A useful replacement must charge
additional depth after this pair has consumed its conductor budget, or
retain the actual complex phases. A bound for the entire low-white event
remains open.
