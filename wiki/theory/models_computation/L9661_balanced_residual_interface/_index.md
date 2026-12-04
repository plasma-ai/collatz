---
name: theory/models_computation/L9661_balanced_residual_interface
desc: "Exact source-relation indices and a costed balanced unit preserve the ordinary-source gap."
tags: []
sources: []
id: L9661
statement: |
  For a positive rational 3x+1 source with original D=2^A-3^K,
  let T have columns u_a=2^e_(a-1)E_a-3E_(a-1), U=T Z^K,
  U_0=T{C:sum C=0}, R={v in Z^K:v.x=0}, and g=gcd(D,rho_0).
  Then R intersect U=U_0, R/U_0 is cyclic of order g,
  covol(U_0)=||rho||_2, covol(R)=||rho||_2/g,
  Z^K/U is cyclic of order D and Z^K/U_0 is Z plus Z/g.
  If the word contains both an exponent-one edge and an exponent at
  least two, its full rotation/quotient list admits an explicit
  sum-zero integer vector of image two and support at most six.
  It converts every even-sum vector to a balanced vector with the
  same image and explicit coefficient cost. The balanced image group
  of the full list is exactly (2g/D)Z.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T20:20:00Z
updated: 2026-10-28T20:25:41Z
---

# theory/models_computation/L9661_balanced_residual_interface

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9661_balanced_residual_interface/_proof|_proof]]: Exact source-relation indices and a costed balanced unit preserve the ordinary-source gap.

***

The [proof](_proof.md) specifies the hypotheses, argument and limits.

## Standing and verification

Author-recorded, tier 0. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/evidence/_index|retained evidence]] reconstructs the exact sources and checks the stated finite instances. No independent verification or proof of cycle exclusion is claimed.

## Role in the argument

The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/_index|guarded-transfer sketch]] separates this result from its open ordinary-source selection condition.

## Roadmap

Nothing is open on the stated result at author standing; the open
ordinary-source selection condition belongs to the guarded-transfer sketch.
