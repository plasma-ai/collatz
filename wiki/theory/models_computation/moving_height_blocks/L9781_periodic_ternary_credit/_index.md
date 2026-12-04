---
name: theory/models_computation/moving_height_blocks/L9781_periodic_ternary_credit
desc: |
  L9781: ternary credit grows on all-one periods and stabilizes under an exact guard for any period containing a larger valuation.
tags: []
sources: []
id: L9781
statement: |
  Let w be a nonempty positive valuation word of length t, total A and
  affine carry C for 3x+1, and put D=C+2^A-3^t. Then D=0 exactly when
  every letter is 1, and otherwise D>0. If a positive odd integer n
  realizes k repetitions of w for an integer k>=1, its endpoint z satisfies
  z+1=[3^(kt)(n+1)+D*sum_{i=0}^{k-1}3^((k-1-i)t)2^(iA)]/2^(kA).
  When D=0, v3(z+1)=kt+v3(n+1). When D>0 and
  kt+v3(n+1)>v3(D), one has v3(z+1)=v3(D).
  The assertion concerns realized finite prefixes and does not assert
  that a positive integer realizes an infinite repetition.
status: proved
tier: 0
depends_on: [L9771]
created: 2026-10-28T22:50:00Z
updated: 2026-10-28T23:10:58Z
---

# theory/models_computation/moving_height_blocks/L9781_periodic_ternary_credit

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9781_periodic_ternary_credit/_proof|_proof]]: The shifted affine recurrence isolates the least ternary-valuation term in a repeated word.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) separates
the zero shifted-carry case from positive shifted carry.

**Dependency roles.**
[[theory/models_computation/moving_height_blocks/L9771_ternary_credit_transfer/_index|L9771 supplies the shifted-carry recurrence and proper credit price]].

This distinction prevents a claim that every expanding periodic word
has bounded ternary credit. It does not settle the
[[research/moving_height_block_potential/ternary_credit|original-price reset and incoming-phase problem]].
The shared [[theory/models_computation/moving_height_blocks/evidence/_index|exact evidence]]
with `--weighted-only` checks native repeated-word prefixes and
all-one calibration families; the proof supplies the quantifiers.

## Roadmap

The finite-prefix dichotomy is proved. It neither excludes every
proper-potential refinement nor proves a universal selector.
