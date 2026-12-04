---
name: theory/models_computation/L12539_minimal_periodic_comparison_witnesses
desc: "Two complete D=13 sources have shortest comparisons of lengths 33 and 50, with explicit literal even residuals."
tags: []
sources: []
id: L12539
statement: |
  Across the full odd-rotation lists of w=(1,1,1,2,3) and
  w=(1,1,1,3,2), the shortest positive-weight binary comparisons with
  0<|N|<D 2^v2(N) have lengths 33 and 50 respectively. The displayed
  words have normalized residuals -3/13 and 7/13. Their literal even
  complements have images 16/13 and 6/13, masses 56330927092 and
  399495358059582, heights 34053713767 and 241285422681246, and
  supports three and two. The minimum native positive and normalized-
  pair values are respectively 15/13 and 17/13. These are finite rational-
  source results, not cycle exclusions or optimal literal-cost statements.
status: proved
tier: 0
depends_on: [L12538]
created: 2026-10-29T15:45:00Z
updated: 2026-10-29T16:07:52Z
---

# theory/models_computation/L12539_minimal_periodic_comparison_witnesses

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12539_minimal_periodic_comparison_witnesses/_proof|_proof]]: Two complete D=13 sources have shortest comparisons of lengths 33 and 50, with explicit literal even residuals.

***

The [proof](_proof.md) gives the exact construction, hypotheses and
limitations. All statements have author-recorded tier 0 standing; no
independent examination or formal proof is claimed.

**Area frame.** [[theory/models_computation/_index|The computation chapter frames constructions on one complete source]].

**Dependency roles.** [[theory/models_computation/L12538_periodic_comparison_inverse_transfer/_index|L12538 provides exhaustive reduction, membership and literal compilation]].

## Verification

The [[research/models_computation/constructive_cycle_residuals/periodic_comparisons/evidence/_index|retained evidence checks complete finite subjects, literal costs and controls]].
Run its documented command from the repository root. These finite checks
do not establish universal ordinary-source forcing.

## Roadmap

The stated result has no remaining obligation at author standing.
The [[research/models_computation/constructive_cycle_residuals/periodic_comparisons/_index|comparison sketch keeps positive ordinary-source forcing open]].
