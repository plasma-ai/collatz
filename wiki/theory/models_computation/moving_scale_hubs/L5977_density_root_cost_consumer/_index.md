---
name: theory/models_computation/moving_scale_hubs/L5977_density_root_cost_consumer
title: "A density-root lower bound for the complete positive spatial cost"
desc: "An unbounded ternary orbit forces positive spatial cost of order 1/R, so a cofinal o(1/R) upper bound suffices without a predecessor floor."
id: L5977
statement: "For either shortcut map T_c(n)=n/2 on even n and (3n+c)/2 on odd n, c in {-1,1}, let U_+(x,H) be the complete positive spatial cost of L5449 for its actual eventual-height mask. If any positive integer orbit is unbounded, there are constants eta>0 and H_0 such that U_+(x,H)>=eta(1/x-1/H) for all integers H>max(x,H_0) and x>=4. Consequently, for any integer heights H(R)>=2R, liminf along dyadic R tending to infinity of R U_+(R-1,H(R))=0 implies every positive integer orbit is bounded."
status: proved
tier: 0
depends_on: [L5449]
created: 2026-10-27T10:16:26Z
updated: 2026-10-27T10:17:12Z
---

# A density-root lower bound for the complete positive spatial cost

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5977_density_root_cost_consumer/_proof|_proof]]: Exact reciprocal barriers and finite auxiliary paths amplify one persistent positive residue charge to order 1/x.

***

The [proof](_proof.md) uses exact subharmonic and superharmonic functions,
accessibility of the auxiliary integer graph, and stabilization of a finite
part of the actual escape mask. The cost includes its entire auxiliary future.

**Dependency roles.**
[[theory/models_computation/moving_scale_hubs/L5449_spatial_escape_resolvent/_index|L5449 supplies the exact count recurrence, auxiliary probabilities and finite stopping bound]].
No predecessor exponent or imported source theorem is consumed.

This is an author-recorded implication, tier 0. It supplies no estimate from
above for the cost and no proof of boundedness. Its verification is the
mathematical argument; there is no numerical premise, independent review or
Lean proof. The statement concerns complete masks of ordinary positive
integers. The auxiliary chain is a counting device, not a stochastic law for
an integer orbit. Bounded cycles are allowed for both signs.

## Roadmap

The implication has no remaining author-level gap. The
[[theory/models_computation/moving_scale_hubs/L5978_critical_spatial_cost_bound/_index|critical positive-cost upper bound]]
is open. The [[research/models_computation/moving_scale_hubs/density_root|density-root research sketch]]
states its relation to the stronger predecessor-floor consumer and the tested
signed-block repair. No strict-weakness or keystone classification is asserted.
