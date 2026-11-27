---
name: theory/g1_tower/L3462_quotient_contact_price
desc: A rank-one update prices an added contact equation in every image direction; a separate root guard remains necessary for the integer norm consumer.
tags: []
sources: []
id: L3462
statement: |
  For the weighted Euclidean source quotient of L3461, add one
  rational homogeneous contact delta(u)=0. Let u(v) be the old
  least-norm lift, r(v)=delta(u(v)), and s the squared dual norm of
  delta on the old real evaluation kernel. If s>0 then
  H_new=H+r^t r/s and det(H_new)/det(H)=1+r H^(-1)r^t/s.
  Every image direction's least lift norm increases by at most the
  square root of this ratio. If s=0,r=0 the equation is redundant;
  if s=0,r!=0 the new image has rank at most one. For the actual
  source congruence lattice Gamma_e, Gauss reduction gives a first
  row with squared H-norm at most (2/sqrt(3))*2^e*sqrt(det H).
  If h_01<=0, beta_0=3^d(E+3^S)/2^T, and
  G=(-beta_0,1) H (-beta_0,1)^t, the strict condition
  3G^2>4*2^(2e)*det H guarantees that row has no positive integer
  original-bank root. Size alone has captured cyclic and integer-bank
  controls. No cofinal H1 contact-price or root-escape bound is asserted.
status: proved
tier: 0
depends_on: [L3461]
created: 2026-10-27T14:58:22Z
updated: 2026-10-27T17:35:51Z
---

# theory/g1_tower/L3462_quotient_contact_price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3462_quotient_contact_price/_proof|_proof]]: Orthogonal defect correction yields the exact norm update; planar area bounds size while cyclic capture forces a separate guard.

[[theory/g1_tower/L3462_quotient_contact_price/evidence/_index|evidence/]]: Fifteen exact successive quotient updates verify the scalar defect variance and an all-direction norm price below eighteen bits.

***

**Standing.** Author-recorded proof and exact rational checks, tier 0.

**Dependency role.** [[theory/g1_tower/L3461_projective_source_quotient/_index|L3461 supplies the quotient metric, actual rational lift, and independently warranted source precision]].
The finite comparison uses the same retained burst source and weights.

**How to verify.** Run
`uv run --no-sync python wiki/theory/g1_tower/L3462_quotient_contact_price/evidence/main.py`.
All fifteen contacts from $L=145$ to $L=160$ at $D=80$ are checked
against separately reconstructed exact source kernels. Their cumulative
all-direction cost price is less than 18 bits.

## Roadmap

This supplies an exact local norm comparison for the
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/contact_lift_phases|adaptive H1 supplier sketch]].
[[theory/g1_tower/L3463_complete_reset_transport/_index|Complete-reset transport]] prices the coupled source and prefix change.
[[theory/g1_tower/L3464_gradient_contact_metric/_index|The full-kernel gradient comparison]] gives a polynomially accurate block metric, and
[[theory/g1_tower/L3465_full_content_residue_minimum/_index|the content-layer optimizer]] computes a rigorously guarded finite minimum in that metric.
The remaining open input is a cofinal comparison of this minimum with
independently warranted fresh precision. The determinant ratio controls
every direction's lift cost; Gauss size alone does not supply that input.
