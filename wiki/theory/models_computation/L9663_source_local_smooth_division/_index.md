---
name: theory/models_computation/L9663_source_local_smooth_division
desc: "Actual backward and forward source segments compile smooth division with support at most five."
tags: []
sources: []
id: L9663
statement: |
  Let x_i=rho_i/D belong to a positive rational 3x+1 source with an
  exponent-one unit u. Suppose t,C are integers, b,j are nonnegative,
  and 2^b 3^j divides t rho_i+C D. Then y=(t x_i+C)/(2^b 3^j)
  has an explicit integer representation using u and at most three
  rotation coordinates. Its mass, height and support have the
  source-window bounds in the proof, without inversion modulo D.
  The construction also applies to block quotients after clearing
  their known powers of two. If the normalized numerator of y is odd
  and 0<|y|<1, an even-sum vector of image 1-|y| in (0,1) is obtained
  with support at most five and additional mass at most five.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T20:20:00Z
updated: 2026-10-28T20:25:41Z
---

# theory/models_computation/L9663_source_local_smooth_division

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9663_source_local_smooth_division/_proof|_proof]]: Actual backward and forward source segments compile smooth division with support at most five.

***

The [proof](_proof.md) specifies the hypotheses, argument and limits.

## Standing and verification

Author-recorded, tier 0. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/evidence/_index|retained evidence]] reconstructs the exact sources and checks the stated finite instances. No independent verification or proof of cycle exclusion is claimed.

## Role in the argument

The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/_index|guarded-transfer sketch]] separates this result from its open ordinary-source selection condition.

## Roadmap

Nothing is open on the stated result at author standing; the open
ordinary-source selection condition belongs to the guarded-transfer sketch.
