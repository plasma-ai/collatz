---
name: theory/models_computation/L12828_full_pinned_comparison_catalogue
desc: "The full pinned comparison catalogue uses comparison-length mismatch depths and preserves literal prices under source prefixes."
tags: []
sources: []
id: L12828
statement: |
  For one complete positive-conductor 3x+1 source and a fixed odd
  rotation rho/D, all positive-conductor binary comparisons with first bit
  1, last bit 0, and nonzero normalized residual N/(D*2^v2(N)) of absolute
  value below one are exactly decidable through any finite length L. At
  length n it suffices to scan 0<=c<n, one residue candidate for each weight,
  and the unique length-n actual source prefix for c>=n. This gives O(L^3)
  candidates, excluding arithmetic and decoding costs. Requiring first two
  bits 11 is an additional exact filter. Every hit has the literal compiler
  and cost bounds of L12538. At the actual source minimum greater than one,
  prepending sufficiently many full source periods to a successful seed
  ending in 0 enforces the strong pins and positive comparison conductor
  while preserving its residual and the same literal coefficient vector.
status: proved
tier: 0
depends_on: ["L12538", "L12540"]
created: 2026-10-29T17:59:06Z
updated: 2026-10-29T17:59:06Z
---

# theory/models_computation/L12828_full_pinned_comparison_catalogue

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12828_full_pinned_comparison_catalogue/_proof|_proof]]: The full pinned comparison catalogue uses comparison-length mismatch depths and preserves literal prices under source prefixes.

***

The catalogue is a complete finite decision procedure, not an existence
theorem. Source-prefix reduction alone does not preserve pins or conductor
sign; its reduced-positive subset can omit valid full comparisons.

**Dependency roles.** [[theory/models_computation/L12538_periodic_comparison_inverse_transfer/_index|L12538 supplies exact binary decoding, the first-mismatch interpretation and literal compilation]].
[[theory/models_computation/L12540_periodic_comparison_fibres/_index|L12540 supplies the exact complete-source prefix identity]].

The comparison and prefix constructions are developed with their finite
calibrations in [[research/models_computation/constructive_cycle_residuals/periodic_comparisons/minimum_pinning/catalogue|the minimum-pinned catalogue analysis]].


The [proof](_proof.md) retains the exact argument.
Standing is author-recorded tier 0. No independent review or formal
verification is claimed, and ordinary-cycle exclusion is not established.

**Area frame.** [[theory/models_computation/_index|The computation chapter frames complete-source constructions and their limitations]].

## Verification

[[research/models_computation/constructive_cycle_residuals/periodic_comparisons/minimum_pinning/evidence/_index|The local exact replay reconstructs the complete sources, finite catalogues and literal witnesses]].
Run its documented command from the repository root. The mathematical
argument states which conclusions use finite checks and which use identities.

## Roadmap

The stated construction has no remaining obligation at author standing.
[[research/models_computation/constructive_cycle_residuals/periodic_comparisons/minimum_pinning/_index|The retained sketch keeps the ordinary-source strict-fibre supplier open]].
