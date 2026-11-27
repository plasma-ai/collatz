---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/evidence
desc: "Exact native price certificates, full source budgets, poles, differential spans and primitive module remainders."
tags: []
sources: []
created: "2026-10-29T02:55:57Z"
updated: 2026-10-29T03:01:01Z
---

# research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/evidence

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/evidence/main.py
```

The default and `--quick` modes both check the full finite domain below.
They install nothing, write no retained output, use exact integer and rational
arithmetic with one FLINT thread, and return nonzero on any failed obligation.
The checks also execute under `python -O`. Floating logarithms in the retained
inputs are diagnostic only and are not accepted as mathematical evidence.

The entry point checks seven groups:

1. Native, geometric-weight and constant-unit primal/dual certificates at
   originals 27 and 837799, a long Mersenne burst, actual signed/quinary cycles
   and finite quinary controls. It checks the complete affine banks and the
   endpoint multiplier, not an unsupported numerical active-face solve.
2. Full delayed-source budgets at the three binary ratios and N=24,48,
   including every original chart coset, intermediate parity and last guard;
   period defects at the actual control carries and multipliers.
3. Source-zero nonroot rows at the three ceiling ratios and N=48, their exact
   root inequalities, factorization and Bezout cancellation, including every
   denominator and primitive coefficient content.
4. Differential identities, useful source evaluations, all common factors,
   actual precision and full scalar bills for three ceilings at N=48, three
   delayed native words at N=24, native 27 at N=24 and native 837799 at N=80.
   The adjacent-product identities are replayed on the same appropriate inputs.
5. The complete differential-span degree minima at the three ceilings with
   N=48 and at 9/8 with N=80, using saturated kernels and exact echelon form.
6. The complete source-zero module membership and determinant, distinct pivot
   positions, reduced value, both tested saturation orders, every denominator,
   content, primitive price, original affine pullback and native Gamma.
7. Exact minima in the specified reduced two-dimensional native spaces and
   the four actual affine-cycle controls.

The eight JSON files in `assets/` are explicit polynomial, row, rational-dual
and affine-bank witnesses. The checker reconstructs trajectories and verifies
their properties; a stored success field is never used. Helpers in `util/`
perform the exact algebra and reuse the retained full native-bank implementation
under `growing_prefixes/evidence/util/` in this corpus. No private path or
external archive is required.

These finite tests support the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/_index|scoped source-conditioned
construction]] and L11591–L11596. The symbolic proofs stand separately. No
uniform height bound, whole-source exclusion or independent verification tier
is established by a successful run.
