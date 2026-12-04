---
name: theory/models_computation/L12540_periodic_comparison_fibres
desc: "Exact primitive-prefix counts separate zero and nonzero comparison fibres and retain the all-zero-tail correction."
tags: []
sources: []
id: L12540
statement: |
  For a positive rational odd source coordinate x=rho/D, with rho and D
  odd and with primitive binary period W of
  length A0 and weight K0, its zero comparisons are exactly W^j, j>=1.
  Put P=z^A0 y^K0. The formal zero-word series is P/(1-P); the nonzero
  strict-band series is H/(1-P), where H counts words not starting with W
  and weight-zero comparisons are allowed. Restriction to positive weight
  gives (H_+ + P G_x)/(1-P), with G_x=sum_{n>=1:(2^n-1)x<1} z^n,
  which vanishes for x>=1. Removing source prefixes preserves the residual
  and permits reuse of its literal vector and costs. Swapping the last
  adjacent 10 of a complete source word to 01 gives boundary residual -1,
  or -c for native px+c with p odd and c=+1 or -1, if the final exponent
  is at least two. No forcing
  or off-source affine equality follows.
status: proved
tier: 0
depends_on: [L12538]
created: 2026-10-29T15:45:00Z
updated: 2026-10-29T16:07:52Z
---

# theory/models_computation/L12540_periodic_comparison_fibres

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12540_periodic_comparison_fibres/_proof|_proof]]: Exact primitive-prefix counts separate zero and nonzero comparison fibres and retain the all-zero-tail correction.

***

The [proof](_proof.md) gives the exact construction, hypotheses and
limitations. All statements have author-recorded tier 0 standing; no
independent examination or formal proof is claimed.

**Area frame.** [[theory/models_computation/_index|The computation chapter frames constructions on one complete source]].

**Dependency roles.** [[theory/models_computation/L12538_periodic_comparison_inverse_transfer/_index|L12538 supplies the comparison interface, prefix identity and pointwise compiler]].

## Verification

The [[research/models_computation/constructive_cycle_residuals/periodic_comparisons/evidence/_index|retained evidence checks complete finite subjects, literal costs and controls]].
Run its documented command from the repository root. These finite checks
do not establish universal ordinary-source forcing.

## Roadmap

The stated result has no remaining obligation at author standing.
The [[research/models_computation/constructive_cycle_residuals/periodic_comparisons/_index|comparison sketch keeps positive ordinary-source forcing open]].
