---
name: theory/models_computation/growing_burst_arithmetic/L8208_convex_border_interpolation
title: "L8208: Convex interpolation of native border ratios"
desc: "Convex interpolation of native border ratios."
tags: []
sources: []
id: "L8208"
statement: "For every positive ordinary shortcut source, define H_l,G_l,E_l as in L8207 and r_l(j)=E_l(j)/G_l(j). Whenever the minors needed in the interpolation identity are nonzero, r_(l+1)(j) lies in the closed interval with endpoints r_l(j+1) and r_l(j+2)."
status: "refuted"
tier: 0
depends_on: []
created: "2026-10-28T20:43:07Z"
updated: 2026-10-28T20:53:04Z
---

# L8208: Convex interpolation of native border ratios

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8208_convex_border_interpolation/_refutation|_refutation]]: The refutation at the stated finite or conditional scope.

***

For every positive ordinary shortcut source, define H_l,G_l,E_l as in L8207 and r_l(j)=E_l(j)/G_l(j). Whenever the minors needed in the interpolation identity are nonzero, r_(l+1)(j) lies in the closed interval with endpoints r_l(j+1) and r_l(j+2).



This is author-recorded, tier 0. The [refutation](_refutation.md) has no independent verification or Lean warrant.

## How to verify

Read the argument and run the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/evidence/_index|exact finite replay]]. The replay checks the stated finite witnesses and identities; it proves no unbounded source estimate.

## Roadmap

The stated refuted result has no remaining obligation at author standing. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/_index|source-price repair sketch]] retains the open estimates needed for the infinite targets.
