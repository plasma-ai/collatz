---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/parity_cosets
title: "Parity cosets and finite polynomial boundaries"
desc: "A specified-character transference route with the cofinal arithmetic bound still open."
tags: []
sources: []
created: "2026-10-29T03:00:00Z"
updated: 2026-10-29T03:01:43Z
---

# Parity cosets and finite polynomial boundaries

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/parity_cosets/bounded_representatives|bounded_representatives]]: Original coefficient rows reduce the prescribed parity coset to a finite coefficient box.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/parity_cosets/evidence/_index|evidence/]]: Original equations, saturation, rational dual certificates, residue dilation, and integer Bezout witnesses.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/parity_cosets/finite_boundaries|finite_boundaries]]: Exact parity-coset brackets, dilation plateaus, and a costed alternate-minor repair.

***

Use the adjacent terminal matrix A(Y) of L4498, with rows 1,...,n and columns c,...,2n. Put m=2n-c+1. Let E_L encode every coefficient of A(Y)R(Y)=0 for coordinate degrees at most L, K_L=ker(E_L) intersect Z^N, N=m(L+1), and V_L=span_R K_L. The unit vector e selects the constant coefficient of column c+n; phi(R) is that coefficient modulo two. For the actual coefficient lattice, primitivity gives

    K_L*=proj_(V_L)(Z^N).

Indeed every integer functional on a primitive sublattice extends to Z^N.
Taking e to be its target coordinate gives C_L=proj_(V_L)(e/2+Z^N).
If phi is zero, e/2 is a dual vector and delta_L=0; if phi is nonzero,
the class is nontrivial and (CT) applies.

**Sufficient price condition (CP), open as L11429.** For each fixed binary word,
cofinally among the permitted n, find a degree L with d_L>0 and

    delta_L >= d_L * 9^(L+1)/R_n,                          (CP)
    R_n=9^(n^2+1)2^(16n^2).

The positive bound ensures odd existence. CT then supplies an integral odd
R with H(R)<=||R||_2<=d_L/delta_L<=R_n/9^(L+1). The complete estimate below proves the entire
specialization pays. The original fixed-source consumer excludes that binary
ramp. All prefix denominators and source quantifiers stay intact.

At L<=4n^2 it is enough, for example, to have delta_L>=2^(-3n^2) for
large n: log2(d_L)+3n^2 is below (16-3log2(9))n^2. This sufficient example
is not an asserted estimate.

The distinction from full-span control is genuine. In diag(1,M) Z^2 with
phi the first-coordinate parity, delta=1/2 and r=1, whereas the last primal
minimum is M and the first dual minimum is 1/M. This is a scoped lattice
comparison, not a binary-window counterexample. It shows why demanding the
last minimum can overprice the actual consumer.

Conversely, a paid odd vector of height H gives delta_L>=1/(2sqrt(N)H).
Thus CP is within polynomial factors of the selected-vector price, while
the full-span condition can be arbitrarily stronger. This observation alone
does not prove CP: its value is the Gaussian and dual-arithmetic operations
now available on the specified class.


For coefficient height H and degree at most L, the exact specialization obeys norm(9^L R(8/9))_infinity <= H sum_(j=0)^L 8^j 9^(L-j) < 9^(L+1)H. This retains the entire denominator and preserves the target odd constant.

**Dependency roles.** [[theory/models_computation/burst_compression/L11428_parity_character_transference/_index|L11428 proves the specified-character transference estimate]]; [[theory/models_computation/burst_compression/L11429_cofinal_parity_coset_bound/_index|L11429 states the unproved cofinal input]]. [[theory/models_computation/burst_compression/L4498_uniform_integral_graph/_index|L4498 retains the original matrix and zero-excess terminal character]], with its [[theory/models_computation/burst_compression/L4493_source_quotient_interface/_index|fixed-source consumer in L4493]].

**Controls and integrality.** The lattice arguments hold for reflection and multiplier five too. The ordinary positive integer is used only in the fixed-source real/two-adic contradiction. Native control cycles have bounded periodic schedules outside the growing ramps. At multiplier five the denominator becomes 25^L and the complete leading margin 524-330log2(5) is negative. No control cycle or formal word is excluded by the lattice geometry alone. The direct grouping supplier, extraction from the same actual H2 original, arbitrary no-33 exclusion, cofinal paid ramp supply, and the three native positive block-language exclusions all remain open.
