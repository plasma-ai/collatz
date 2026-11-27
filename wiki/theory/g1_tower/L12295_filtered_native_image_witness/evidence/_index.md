---
name: theory/g1_tower/L12295_filtered_native_image_witness/evidence
title: Exact evidence for native products, full fibers and source controls
desc: "Deterministic integer and rational checks of complete filtered images, saturated native kernels, original-source values and all retained counterexamples."
tags: []
sources: []
created: 2026-10-29T15:55:00Z
updated: 2026-10-29T16:01:43Z
---

# Exact evidence for native products, full fibers and source controls

[[theory/g1_tower/L12295_filtered_native_image_witness/_index|..]]

[[theory/g1_tower/L12295_filtered_native_image_witness/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L12295_filtered_native_image_witness/evidence/main.py
```

The entry point checks the same complete domain with `--quick` or under
`python -O`. It validates mathematical witnesses rather than cached output.
Its source-domain and scope are stated in the module docstring.

## Retained inputs and checks

- `assets/literal_source.json`: one positive integer, its complete finite
  parity word and 1000 literal coefficients, all reconstructed and replayed.
- `assets/scalar_contacts.json`: every coefficient of the 46 selected scalar
  contacts. The checker rebuilds all admissible products and shifts.
- `assets/filtered_coordinates.json`: exact row and column selections for
  full rational rank, and the five-coordinate image HNF to be recomputed.
- `assets/native_bases.json`: complete native and zero-image integer bases;
  rank, contact, image and Smith-primitivity checks certify completeness.
- `assets/nominal_combination.json`: all 588 nominal orders and an explicit
  integer combination reconstructing every entry of the cost-2560 lift.
- `assets/image_fiber.json`: every original polynomial coefficient, the
  bounded digits, complete integral repair, and rational orthogonal
  projection certificate for the entire image fiber.
- `assets/source_quantifier.json`: original source 28, complete native
  tuple, image and a literal prefix certifying the profile exponent 96.
- `assets/adjacent_relations.json`: full scalar pairs, primitive recurrence
  vectors and the retained odd denominator obstruction at orders 12 and 48.
- `assets/scalar_power.json`: the full scalar pair and original image for
  a fourth power whose entire fixed-image price exceeds its allowance at
  the explicitly incompatible comparison candidate 1024.
- `assets/controls.json`: six actual cycle/exit fixtures and complete factor
  libraries. The formal full-rank and periodic-clearance controls are
  constructed directly from their formulas in `main.py`.

The mathematical statements supported are
[[theory/g1_tower/L12291_native_escape_source_quantifier/_index|the source-quantifier counterexample]],
[[theory/g1_tower/L12292_formal_h1_native_allowance_counterexample/_index|the formal full-rank counterfamily]],
[[theory/g1_tower/L12293_native_scalar_product_escape/_index|the product and recurrence construction]],
[[theory/g1_tower/L12294_bounded_digits_same_order_repair/_index|the bounded-digit repair characterization]],
[[theory/g1_tower/L12295_filtered_native_image_witness/_index|the finite complete-image witness]], and
[[theory/g1_tower/L12296_formal_pd_clearance_carry/_index|the carried-clearance counterexample]].
The infinite assertions are established by their prose proofs; finite checks
do not replace those arguments. All standing remains author-recorded.

## Exact scope

The image matrices use coordinates \(E_j=3^{n-1}Q_j(2/3)\), so the
original polynomial is \(J(X)=\sum_j E_j(-X)^j\). This sign convention
also applies to arrays named `original_J`. No coefficient, source factor,
odd divisor or low contact row is removed. An integer combination is
checked as an integer combination, without rational-span saturation.

The exact real projection concerns the whole native image fiber. The
integral cost-2560 representative is an upper bound. Stationarity along
each retained basis direction is not global closest-vector optimality.
The source is fixed for all tested orders of the main fixture, but is only
a finite realizer; the evidence certifies neither a divergent H1 integer
nor a cofinal price bound. No L10463/L6000 real-total-mass premise is used.
