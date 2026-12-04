---
name: theory/models_computation/L12830_maximal_period_cofactor_rigidity
desc: "Maximal period-cofactor divisibility and positive minimum do not force exponent-word repetition."
tags: []
sources: []
id: L12830
statement: |
  Let k,a be coprime positive integers with q=2^a-3^k>0, let
  d>=2, and set K=d*k, A=d*a, D=2^A-3^K and F=D/q. Every
  complete positive rational 3x+1 source of exponent length K and weight
  A, with original numerator rho_0 divisible by F and all coordinates
  greater than one, has an exponent word obtained by repeating a word of
  length k exactly d times.
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T17:59:06Z
updated: 2026-10-29T17:59:06Z
---

# theory/models_computation/L12830_maximal_period_cofactor_rigidity

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12830_maximal_period_cofactor_rigidity/_refutation|_refutation]]: Maximal period-cofactor divisibility and positive minimum do not force exponent-word repetition.

***

A primitive source of length 15, weight 24 and minimum 131/13
has the entire cofactor F=186793 dividing every original numerator.
The base (k,a)=(5,8) is coprime and d=3=gcd(15,24), so restricting
to the maximal common period factor does not repair the statement.

[[research/models_computation/constructive_cycle_residuals/periodic_comparisons/minimum_pinning/height_fibres|The exact height-return repair retains this source instead of discarding it as a repetition]].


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
