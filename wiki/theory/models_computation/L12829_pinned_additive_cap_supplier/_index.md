---
name: theory/models_computation/L12829_pinned_additive_cap_supplier
desc: "The universal minimum-pinned raw-band supplier with comparison cap A+8 is refuted by a complete D=13 source."
tags: []
sources: []
id: L12829
statement: |
  Every primitive positive rational 3x+1 cycle with complete exponent
  word of length K, weight A, positive original conductor D=2^A-3^K,
  and actual odd minimum rho/D>1 admits a binary comparison u of length
  2<=n<=A+8 and weight 1<=k<n, starting with 1 and ending with 0,
  with D_u=2^n-3^k>0 and 0<|D_u*rho-D*r_u|<2D, where
  r_u=sum_j 3^(k-1-j)*2^t_j for its increasing one positions.
status: refuted
tier: 0
depends_on: ["L12828"]
created: 2026-10-29T17:59:06Z
updated: 2026-10-29T17:59:06Z
---

# theory/models_computation/L12829_pinned_additive_cap_supplier

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12829_pinned_additive_cap_supplier/_refutation|_refutation]]: The universal minimum-pinned raw-band supplier with comparison cap A+8 is refuted by a complete D=13 source.

***

The complete source w=(1,1,1,2,3) has D=13 and minimum 227/13.
Its entire pinned raw band through length 16 consists of two zero words.
The same counterexample also defeats a supplier with the stronger initial
pin 11. This does not refute a bound with an unspecified additive constant,
the normalized-band mechanism, or ordinary-cycle exclusion.

**Dependency role.** [[theory/models_computation/L12828_full_pinned_comparison_catalogue/_index|L12828 supplies the complete binary comparison decision interface used by the finite exclusion]].


The [refutation](_refutation.md) retains the exact argument.
Standing is author-recorded tier 0. No independent review or formal
verification is claimed, and ordinary-cycle exclusion is not established.

**Area frame.** [[theory/models_computation/_index|The computation chapter frames complete-source constructions and their limitations]].

## Verification

[[research/models_computation/constructive_cycle_residuals/periodic_comparisons/minimum_pinning/evidence/_index|The local exact replay reconstructs the complete sources, finite catalogues and literal witnesses]].
Run its documented command from the repository root. The mathematical
argument states which conclusions use finite checks and which use identities.

## Roadmap

The stated universal assertion is refuted at author standing.
[[research/models_computation/constructive_cycle_residuals/periodic_comparisons/minimum_pinning/_index|The retained sketch keeps the ordinary-source strict-fibre supplier open]].
