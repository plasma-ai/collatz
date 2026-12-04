---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/scalar_gluing/evidence
title: Evidence for scalar gluing and real selection
desc: Portable exact replay of complete scalar identities, finite image equalities, native cancellation
  witnesses and controls.
tags: []
sources: []
created: '2026-10-29T11:17:03Z'
updated: 2026-12-04T04:00:12Z
---

# Evidence for scalar gluing and real selection

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/scalar_gluing/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/scalar_gluing/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/scalar_gluing/evidence/main.py
```

The default run checks the complete stated finite scope; `--quick` has
the same coverage. It normally takes under one minute on a development
machine. Dependencies are the repository Python environment and
`python-flint`. Integer and rational arithmetic decide every assertion;
printed logarithms are descriptive only. All failure checks remain active
under `python -O`. The program writes no files.

## Exact inputs and replay

The `degree_repaired_tm_*.json` inputs fix the Thue-Morse word at orders
6, 12, 24 and 36. Each stores word bits, the specialized integer vector,
the actual image, selected pivots, complete scalars and Bezout coefficients,
and the assignment/series degree certificate. The checker recomputes the
matrix, all original gap rows, pivot determinants at $8/9$, all degree
corrections and the divisor at $-1$. It verifies the integral Bezout
identity, specified odd coordinate, actual paid height, first-tail
valuation and finite source-size inequality. Full image equality follows
from L11433 for every integral kernel vector; it is not inferred from
the one retained short vector.

`scalars_p10_9_basic_9.json` retains the period-ten case and its derivative
restriction modulo eleven. The two `*_basic_25.json` inputs retain the
entire denominator-25 control scalars. `stages_0011.json` retains every
stage of the same allowed local window, including exact coefficient heights.
The three zero-word inputs retain the raw scalars; the checker recomputes
the common Vandermonde normalizer and verifies the divided Bezout identity.

All small polynomial lifts are independently reconstructed from determinant
expansions, including Thue-Morse orders six and twelve, period-ten order
nine, the denominator-25 order-six control and every 0011 stage. Each
polynomial row, quotient, full evaluation and degree is checked. The large
order-24 and order-36 preimages use the proved adjugate construction with
exact determinant/degree certificates; their full coefficient vectors are
not materialized. The degree algorithm is also compared against every
maximal polynomial minor of all 256 local order-three words.

The two `cancellation_tm_12*.json` inputs store only the original source
bits and integer coordinates. Their rational pairs, paid heights, failed
real inequalities, sign-changing intervals and degree-preserving coprime
reductions are reconstructed. No continued-fraction search or cached
verdict is a premise. `polynomial_tm_6_witness.json` stores the complete
coefficient vector of the degree-36 height-four relation and its full
evaluation. The checker also reads the existing degree-45, degree-120 and
degree-170 inputs from their original owners, without copying them.

The full local-word census at orders three through five regenerates its
matrices and vectors. It checks every original row, bottom-coordinate
inequality and uniform finite source bound. Cycle controls and exact
positive finite realizations of the three literal-language blocks are
recomputed as well. No finite test asserts a cofinal supplier, a full
coefficient saturation at degree 200, an independent tier, or L528.

## Provenance and mathematical boundary

The original integer vectors were found by exact kernel construction and
lattice reduction; the cancellation inputs by continued-fraction combinations.
Verification does not trust those construction procedures. The retained
inputs are witnesses, not designated gold data, and no hash pins their bytes.
Required exact values are recomputed from mathematical definitions.

The general polynomial divisibility and scalar-gluing arguments are on
L11433, L11434 and L11436. Computation checks their finite applications;
it does not replace those arguments. Likewise the finite selector census
uses the uniform real-tail and integer-source bounds on the real-selection
page, and gives no unbounded-order conclusion.

`util/README.md` describes the files in `util/`.
