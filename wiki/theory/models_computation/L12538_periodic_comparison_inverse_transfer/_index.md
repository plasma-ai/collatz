---
name: theory/models_computation/L12538_periodic_comparison_inverse_transfer
desc: "Exact inverse comparison transfer decides reduced words and compiles every hit with finite literal costs."
tags: []
sources: []
id: L12538
statement: |
  For one complete positive-conductor 3x+1 source with original D,
  the reduced binary comparisons through length B with nonzero binary-
  normalized residual of magnitude below one are exactly decidable and
  extractable in O(K A B^3) integer arithmetic operations, plus short-prefix
  tests. Weight-zero tails are included. Both path-constant decoders in
  the proof are exact. Each hit R has a literal integer vector of odd
  coefficient sum, support at most four, and mass at most
  |u|2^(E-c)+|v|+Ucost|C| with the actual-path parameters of the proof.
  Its unit complement is even, lies in (0,2), and costs at most Ucost
  more. No universal successful cap or ordinary-source forcing is included.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T15:45:00Z
updated: 2026-10-29T16:07:52Z
---

# theory/models_computation/L12538_periodic_comparison_inverse_transfer

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12538_periodic_comparison_inverse_transfer/_proof|_proof]]: Exact inverse comparison transfer decides reduced words and compiles every hit with finite literal costs.

***

The [proof](_proof.md) gives the exact construction, hypotheses and
limitations. All statements have author-recorded tier 0 standing; no
independent examination or formal proof is claimed.

**Area frame.** [[theory/models_computation/_index|The computation chapter frames constructions on one complete source]].

The construction and proof are elementary and self-contained.

## Verification

The [[research/models_computation/constructive_cycle_residuals/periodic_comparisons/evidence/_index|retained evidence checks complete finite subjects, literal costs and controls]].
Run its documented command from the repository root. These finite checks
do not establish universal ordinary-source forcing.

## Roadmap

The stated result has no remaining obligation at author standing.
The [[research/models_computation/constructive_cycle_residuals/periodic_comparisons/_index|comparison sketch keeps positive ordinary-source forcing open]].
