---
name: theory/models_computation/L12541_recentered_comparison_failures
desc: "Recentering rotated or padded comparisons need not preserve path-constant admissibility on a positive source."
tags: []
sources: []
id: L12541
statement: |
  The exact rotation and whole-source padding identities (P7) and
  (P10) in the proof hold, but automatic admissibility after strict-band
  recentering is false. The second odd rotation of the length-33 witness
  requires r=206873857743, divisible by three, so no required positive-
  weight binary word realizes it. Its complete reduced length-33 catalogue
  has hits only at odd rotations zero and one. Both specified recentered
  padding families of L12539 fail for every t=1 modulo three. Only t=0
  succeeds in the exact finite test 0<=t<=24; later t=0 or 2 modulo three
  are not excluded by that test.
status: proved
tier: 0
depends_on: [L12538, L12539]
created: 2026-10-29T15:45:00Z
updated: 2026-10-29T16:07:52Z
---

# theory/models_computation/L12541_recentered_comparison_failures

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12541_recentered_comparison_failures/_proof|_proof]]: Recentering rotated or padded comparisons need not preserve path-constant admissibility on a positive source.

***

The [proof](_proof.md) gives the exact construction, hypotheses and
limitations. All statements have author-recorded tier 0 standing; no
independent examination or formal proof is claimed.

**Area frame.** [[theory/models_computation/_index|The computation chapter frames constructions on one complete source]].

**Dependency roles.** [[theory/models_computation/L12538_periodic_comparison_inverse_transfer/_index|L12538 provides complete inverse membership]]; [[theory/models_computation/L12539_minimal_periodic_comparison_witnesses/_index|L12539 provides the successful source seeds]].

## Verification

The [[research/models_computation/constructive_cycle_residuals/periodic_comparisons/evidence/_index|retained evidence checks complete finite subjects, literal costs and controls]].
Run its documented command from the repository root. These finite checks
do not establish universal ordinary-source forcing.

## Roadmap

The stated result has no remaining obligation at author standing.
The [[research/models_computation/constructive_cycle_residuals/periodic_comparisons/_index|comparison sketch keeps positive ordinary-source forcing open]].
