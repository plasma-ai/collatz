---
name: theory/models_computation/L9662_guarded_affine_orbit_selection
desc: "A zero-free affine family has an exact finite orbit minimum and explicit coefficient costs."
tags: []
sources: []
id: L9662
statement: |
  Let a=N/D be any coordinate in a positive rational 3x+1 source,
  D the original denominator, and let u be an exponent-one unit of
  mass five. For epsilon in {-1,1}, suppose B=N-epsilon D is nonzero
  and write B=2^b 3^s H with H signed and prime to six. Set
  r=2^(b-1)3^s, V=2H and v_t=(r-epsilon t)u+tE_a.
  Every literal image F_t=r(D+tV)/D is nonzero, with mass at most 5r+6|t|,
  height at most 3r+4|t| and support at most three.
  If h_j is the centered residue of D*3^(-j) modulo |V| and
  m=min_j |h_j| over its full finite orbit, then min_t sigma(v_t.a)=m/D.
  The orbit has at most |H| states, and m is odd and prime to three.
  An orbit index j attaining m supplies t=(3^j h_j-D)/V, with
  |t|<=3^j/2+D/|V|. If a is an odd integer then the minimum is exactly one.
  Nonintegrality of a alone is insufficient: both channels fail at a=151/5.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T20:20:00Z
updated: 2026-10-28T20:25:41Z
---

# theory/models_computation/L9662_guarded_affine_orbit_selection

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9662_guarded_affine_orbit_selection/_proof|_proof]]: A zero-free affine family has an exact finite orbit minimum and explicit coefficient costs.

***

The [proof](_proof.md) specifies the hypotheses, argument and limits.

## Standing and verification

Author-recorded, tier 0. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/evidence/_index|retained evidence]] reconstructs the exact sources and checks the stated finite instances. No independent verification or proof of cycle exclusion is claimed.

## Role in the argument

The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/_index|guarded-transfer sketch]] separates this result from its open ordinary-source selection condition.

## Roadmap

Nothing is open on the stated result at author standing; the open
ordinary-source selection condition belongs to the guarded-transfer sketch.
