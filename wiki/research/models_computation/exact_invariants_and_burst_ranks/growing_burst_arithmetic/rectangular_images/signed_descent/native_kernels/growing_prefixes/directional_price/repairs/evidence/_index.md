---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/evidence
title: "Exact evidence for native and binary repairs"
desc: "Reconstructible source bounds, mixed determinants, period inverse certificates, primitive rows, and affine controls."
tags: []
sources: []
created: 2026-10-28T20:54:43Z
updated: 2026-10-28T20:53:04Z
---

# Exact evidence for native and binary repairs

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/evidence/main.py
```

The default is the full declared replay, using Python integers, Fraction and single-threaded python-flint. The shared Checker keeps every mathematical check active under optimized Python and returns nonzero on failure. Logarithms describe results; strict acceptance comparisons use integers or rationals. Output under `output/` is disposable and is never a premise. Allow roughly a minute, including the largest endpoint powers.

The retained inputs are deliberately sufficient to reconstruct each witness:

- `assets/ge_fixture.json` holds the finite binary tape, its normalized integer and original ordinary source. The replay verifies all483 ordinary parities and its guards.
- `assets/finite_cases.json` holds p,q,B,N_0,N_s for all seven finite windows. Exact endpoint inequalities plus the proved convexity cover the full ranges; millions of redundant intermediate powers are unnecessary.
- `assets/periods.json` holds seven literal period words. Exact polynomial inversion modulo X^t-1 reconstructs the primitive circulant cofactor direction and its height certificate.
- `assets/period_pairs.json` holds four pairs of period words, their expected primitive heights, and reduction norms. The full binary prefix, rational inverse modulo Q, every primitive coefficient and every literal-repeat comparison are recomputed. Both large counterexamples also get a positive ordinary 110/101 realization with all parities checked. The sparse period-product source bill is verified separately from the full-span lower bound.
- `assets/ceiling_rows.json` holds five exact integer rows on the fixed auxiliary3/2 ceiling source. The replay checks every original kernel equation, conductor, rational-point evaluation, zero source value and finite-endpoint small-value inequality. It does not rerun a floating search or infer minimality from an LLL basis.
- `assets/native_rows.json` holds complete primitive rows on ordinary27,N=24 and837799,N=80, together with actual signed cycles5,17 and quinary cycles1,13. It reconstructs all native states and checks both failed identifications between Gamma and polynomial evaluation.

The mixed-minor tests check both native updates at the two named ordinary sources and four actual control cycles, including the exact signed-interpolation and aggregate-weight witness. Binary mixed minors and their conductor normalization are also replayed. Root tests perform repeated exact division at all required ratios and literal quinary block ratios, verify every extra predecessor equation, and construct bounded-height tiny-value polynomials directly. The fixed-threshold non-escape counterexample is checked at equality. The arc replay reconstructs both legal rational lifts with equal folded coordinates and different successors.

Every literal affine block law is recomputed for all three families under3x+1,3x-1 and5x+1. Five-block words and the required additional endpoint guard are checked at their actual offsets; no source or denominator is replaced. These are author checks for the finite statements and counterexamples, not independent verification, an infinite block exclusion, a proof of BQ or a proof of L529.
