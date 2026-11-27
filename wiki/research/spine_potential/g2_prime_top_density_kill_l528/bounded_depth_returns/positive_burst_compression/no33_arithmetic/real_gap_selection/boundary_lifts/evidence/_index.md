---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/boundary_lifts/evidence
title: "Boundary lift evidence"
desc: "Exact replay of full-prefix witnesses, origin recovery, selected-module lifts, and literal counterexamples."
tags: []
sources: []
created: 2026-10-29T01:00:00Z
updated: 2026-10-29T01:42:11Z
---

# Boundary lift evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/boundary_lifts/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/boundary_lifts/evidence/main.py|main.py]]: ...

***

`main.py` is the full entry point. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/boundary_lifts/evidence/main.py
```

The dependencies are the repository Python environment, python-flint,
and `tools.Checker`. All arithmetic carrying a conclusion is integral
polynomial, exact rational, or integer. Rounded logarithms are descriptive;
strict positive/negative price claims use integer comparisons. The run
uses one FLINT thread and normally takes under a minute. It has no quick
mode and writes no cached result. Every failed obligation gives a nonzero
exit, including under `python -O`.

## Checked clauses

The eight reported groups check full-prefix finite pairs and strict
original prices; integral zero-pair shifts and division bounds;
quantitative origin recovery, primitive point defects, and all six
selected-module equations; joint unit-boundary lifts and expensive-lift
controls; the exact rational degree counterexample; literal macro
deposits, finite source recurrences and exact sign-cone separators;
actual error valuations and denominator prices for truncated sections;
and complete native-five prices and six positive signed/quinary cycles.

The symbolic constructions are in `util/`: `common.py` defines full
original evaluations; `boundary.py` defines the literal quotient
response; `families.py` builds Gaussian families; `origin.py` performs
exact truncated-cofactor recovery; `joint.py` and `module_images.py`
retain the quotient equations and actual lifts; `sections.py` prices
the approximate formal rows; and `lattices.py` constructs the small
exact integer kernels used in the shift checks.

## Retained inputs and provenance

- `assets/thue_morse_eight.json` holds three actual integral polynomial
  rows at cutoff 52 and their full prefix. They were obtained by exact
  coefficient-kernel reduction. The replay needs only these rows, not
  the discovery search, its success record, or the dimension of the
  entire containing body.
- `assets/original_lifts.json` holds two fully lifted rows at each of
  orders eight and ten. Their free-coordinate inputs are respectively
  `projected_charts/evidence/assets/origin_8_tm_9.json` and
  `projected_charts/evidence/assets/origin_10_tm_15.json`, relative to
  `real_gap_selection/`. All full polynomial equations and original
  degree prices are checked again here. The input role is literal
  polynomial data; no conditional transfer theorem is consumed.
- The center-five, center-six and order-six Thue--Morse fixtures remain
  in `ghost_recovery/evidence/assets/`. The center-six asset includes
  the full coefficient basis `V` and all six rows of `C` specifying its
  dimension-60 intersection. These are mathematical inputs with their
  original owner; they are not copied or altered here.
- The order-eight degree-57 family remains in
  `integral_selection/evidence/assets/boundary_families.json`.
- Exact determinant construction and rational polynomial row reduction
  use the existing helpers under `projected_charts/evidence/util/` and
  `polynomial_saturation/evidence/util/`. Only these explicit algebraic
  operations are used. The corresponding frozen transfer proof and its
  evidence remain unchanged.
- The two sign-cone witnesses and literal macro words are small integer
  inputs in `main.py`, checked by direct composition and dot products.
  No floating-point linear-programming output is accepted as evidence.

The finite input coverage and strict prices are listed in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/boundary_lifts/finite_witnesses|the finite witness account]].
The all-order claims have their separate written proofs or refutations
at L9966--L9973. These checks do not prove the uniform original-point
height supplier, an arbitrary-word degree cutoff, any arbitrary-tape GE
exclusion, or L528. They carry no independent verification tier.
