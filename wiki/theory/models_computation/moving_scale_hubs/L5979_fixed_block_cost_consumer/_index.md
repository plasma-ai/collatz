---
name: theory/models_computation/moving_scale_hubs/L5979_fixed_block_cost_consumer
title: "The critical spatial-cost consumer for every fixed block length"
desc: "A fixed amount of signed spatial pooling preserves the order-1/R obstruction from one unbounded ordinary orbit."
id: L5979
statement: "For either shortcut ternary sign and each fixed integer m>=1, let r_m=h-P_H^m h and U_{m,+}=sum_{j>=0} K_H^{mj}(r_m)_+, where h=F_H/g and P_H,K_H are the stopped spatial kernels of L5449. If a positive integer orbit is unbounded, constants eta_m>0,H_m exist such that U_{m,+}(x,H)>=eta_m(1/x-1/H) for all x>=4 and H>max(x,H_m). Thus for any H(R)>=2R, cofinal R U_{m,+}(R-1,H(R))->0 along dyadic R implies boundedness. The block length is fixed independently of R and H."
status: proved
tier: 0
depends_on: [L5449, L5977]
created: 2026-10-27T11:15:00Z
updated: 2026-12-09T08:08:24Z
---

# The critical spatial-cost consumer for every fixed block length

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5979_fixed_block_cost_consumer/_proof|_proof]]: Transience of the auxiliary chain forces a positive fixed block charge; two return loops synchronize its sampling time.

***

The [proof](_proof.md) includes the phase alignment needed when charges are
sampled only at multiples of the block length. This is an author-recorded
implication, with no upper estimate or boundedness conclusion supplied.

**Dependency roles.**
[[theory/models_computation/moving_scale_hubs/L5449_spatial_escape_resolvent/_index|L5449]]
defines the complete spatial recurrence and its finite stopping clock.
[[theory/models_computation/moving_scale_hubs/L5977_density_root_cost_consumer/_index|L5977]]
supplies the reciprocal passage estimate and accessibility from state 2.
Neither a predecessor exponent nor a source theorem is used.

The [[research/models_computation/moving_scale_hubs/density_root|research sketch]]
retains the signed-block identity and the open arithmetic upper supplier.
Constants in this claim may depend on the fixed block length. No assertion
for a length growing with the scale, strict weakening, or keystone standing
is made. Verification is the complete author argument, not an independent
review or a numerical inference.

## Roadmap

The stated fixed-block signed-pooling consumer is closed at author standing (tier 0; no independent review or Lean formalization). Supplying an arithmetic upper estimate (or extending to scale-growing block lengths) in [[research/models_computation/moving_scale_hubs/density_root|the density-root research sketch]] remains open.
