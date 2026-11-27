---
name: theory/g1_tower/L11125_present_dominated_density
desc: Every positive native orbit has a fixed positive lower density of tie-inclusive present-dominated times; H1 forces an empirical atom at minus one.
tags: []
sources: []
id: L11125
statement: |
  Let x_t=T^t(n) be one positive shortcut 3x+1 orbit, d_t=v2(x_t+1),
  sigma_t=3d_t-2t, kappa=5-3log2(3)>0 and C_0=3log2(n+1).
  A time t is present-dominated when sigma_t>=sigma_u for every u>t,
  with ties allowed. Such times have an infinite enumeration t_0<t_1<...,
  and for every integer N>=0 their count below N is at least
  [kappa N+sigma_(t_0)-C_0]/5. In particular their lower density is at
  least kappa/5. If d_t tends to infinity along these times, every
  subsequential weak limit of the empirical measures of x_t on Z_2
  has an atom of mass at least kappa/5 at -1. No exclusion of that atom
  for a positive integer orbit is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T05:00:00Z
updated: 2026-10-29T05:08:39Z
---

# theory/g1_tower/L11125_present_dominated_density

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11125_present_dominated_density/_proof|_proof]]: Every positive native orbit has a fixed positive lower density of tie-inclusive present-dominated times; H1 forces an empirical atom at minus one.

***

The [proof](_proof.md) is author-recorded, tier zero. No independent review,
formal verification, or solution of L527 is claimed.

[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/residual_corrections/_index|The complete residual construction]] explains the use and
limits of this result. [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/residual_corrections/evidence/_index|Its executable evidence]]
rebuilds the relevant finite witnesses and retains every endpoint. The infinite
statements rest on the written proof, not on a finite search.

## Roadmap

The stated result is proved. The cofinal upper estimate for the cumulative
signed price under all-level H1 at one original integer remains open.
