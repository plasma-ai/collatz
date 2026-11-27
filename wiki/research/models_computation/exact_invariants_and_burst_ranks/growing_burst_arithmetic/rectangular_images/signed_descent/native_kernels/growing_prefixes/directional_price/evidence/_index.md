---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/evidence
title: "Exact directional-price and binary-source evidence"
desc: "Full rational primal-dual certificates and deterministic native, Pad\u00e9, point-ideal, arc and affine-control replays."
tags: []
sources: []
created: 2026-10-28T18:30:22Z
updated: 2026-10-28T18:30:22Z
---

# Exact directional-price and binary-source evidence

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/evidence/main.py
```

The default is the full declared replay; there is no sampled success mode. All mathematical checks use the shared Checker and remain active under optimized Python. Integer and Fraction arithmetic and single-threaded python-flint perform the checks. Logarithms are diagnostics, not acceptance conditions. Output is disposable under `output/`.

`assets/primal_dual.json` contains the complete two rational LP certificates at original27,N=24 and original837799,N=80: primitive integer primal rows, exact rational dual subgradients, objective values and all original affine coefficients. A floating LP was used only to discover candidate supports. The replay uses no floating optimization: it checks the full exact row-space certificate, all dual inequalities, primal feasibility, primitive gcd, all denominator clearances, source conductors and complete affine lifts. Thus the two finite optima, rather than merely feasible prices, are certified.

The canonical native-state and affine-bank routines are reused from the enclosing `growing_prefixes/evidence/util/`. Their held `two_functionals.json` is replayed as an input, not trusted for success. The checks reconstruct the original27 companion and its first failure, the fixed-r multi-run sum and product at r=2,4,8,16 on six stated sources, all binary words through length12 for least-source floors, all 1364 two-sided CRT cases at split lengths1 through5, the full order-four local language, actual signed/quinary cycles, and all 16 four-block words in each of the three affine maps with the fifth guard retained.

The Padé replay reconstructs the single native order-six de Bruijn realizer and all483 ordinary parities. At N=16,32 it computes exact saturated kernels. The genuine p/q=3/2 ceiling control uses the unchanged source1 at N=32,64,128,256. A verified unimodular HNF transform supplies the full integer kernel before LLL; every returned row is then checked. The source-value image gcd, exact conductor, all denominator factors and the zero-direction integer quotient are recomputed. Reported basis heights are properties of those computed rows, not minima.

Higher-degree tests use (N,D,M)=(8,2,20),(8,4,32),(8,10,80) on that same ceiling source and (4,10,44) on the native finite fixture. The rational point-ideal basis is checked for vanishing and full codimension-one rank. Both native Hankel signs, all64 six-bit congruence-arc shadows, and scalar normalizations h=1,...,244 are replayed exactly. These finite shadows never claim infinite integer continuations.

These are author checks supporting the explicit identities, controls and finite examples. They do not prove BQ, GE_bin exclusion, a full-span exponential upper bound, L529, or any independent verification tier.
