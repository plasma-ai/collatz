---
name: theory/g0_cycles/L2067_constant_height_finite_residue_cost_obstruction
desc: "Every finite projection modulo powers of two and three admits a negative-cost locally liftable odd-reversal cycle."
tags: []
sources: []
id: L2067
statement: |
  For an integer H>=3 put c=2^H-1 and use the normal difference map U'=(3U-c)/2^e
  and its negative at a reversal, with e>H required for reversal.
  For every pair of integers r,s>=0, the graph of residues modulo 2^r 3^s whose edges have
  individual odd integer lifts with the stated exact valuation contains a
  closed walk of odd reversal parity and product kappa(e)<1, where
  kappa(1)=1/2, kappa(2)=1, and kappa(e)=(2^e-1)/3 for e>=3.
  Thus no positive potential P on those residue classes can
  satisfy kappa(e)>=P(output)/P(input) on every such locally liftable edge.
  This is a statement about separate local lifts, not a closed integer walk.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:29:55Z
---

# theory/g0_cycles/L2067_constant_height_finite_residue_cost_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2067_constant_height_finite_residue_cost_obstruction/_proof|_proof]]: Proof of L2067: Every finite projection modulo powers of two and three admits a negative-cost locally liftable odd-reversal cycle.

***

The [proof](_proof.md)
establishes the stated conclusion.

[[theory/g0_cycles/L2066_constant_height_letter_cost_bound/_index|L2066 motivates the letter cost]]; its size inequality is context only, not a premise of this obstruction.

**Verification.** Author-recorded, tier 0. No independent adversarial review
or formal verification is asserted. The
[[research/g0_cycles/global_large_reversal_returns/signed_sum_lattice/evidence/_index|shared exact evidence]] states the finite checks,
their inputs and limitations. It does not certify an arbitrary-height exclusion.

## Roadmap

The statement is proved under its stated hypotheses.
The [[research/g0_cycles/global_large_reversal_returns/signed_sum_lattice/_index|signed-sum research sketch]] states the missing global
inputs for constant-height ordinary-source exclusion. Neither that supplier
nor a whole cycle pillar is proved here.
