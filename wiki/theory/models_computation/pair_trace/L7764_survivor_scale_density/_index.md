---
name: theory/models_computation/pair_trace/L7764_survivor_scale_density
desc: "An infinite coefficient survivor forces logarithmically many ordinary survivor sources and a survivor in every sufficiently large multiplicative band."
tags: []
sources: []
id: L7764
statement: |
  Let T be positive shortcut Collatz, lambda_u(m)=3^o_u(m)/2^u,
  sigma(m)=min{u>=1:lambda_u(m)<1}, and E(X)=#{1<=m<=X:sigma(m)=infinity}.
  Under the finite-carry and escape conclusions of L7756, if sigma(m)=infinity,
  there are increasing actual states z_i=T^{u_i}(m), i>=0, each with
  sigma(z_i)=infinity, such that z_i+1<=Gamma_infinity*(3/2)^i and
  limsup (z_(i+1)+1)/(z_i+1)<=3/2. Here
  Gamma_infinity=lim_u (T^u(m)+1)/lambda_u(m)<infinity.
  For X+1>=Gamma_infinity this gives
  E(X)>=floor(log((X+1)/Gamma_infinity)/log(3/2))+1.
  Every sufficiently large interval (X,cX], c>3/2, contains a survivor.
  Consequently, under L6001, L529 is equivalent to
  liminf_(X->infinity) E(X)/log X < 1/log(3/2).
status: proved
tier: 0
depends_on: [L7756, L6001]
created: 2026-10-27T17:02:00Z
updated: 2026-10-27T17:10:48Z
---

# theory/models_computation/pair_trace/L7764_survivor_scale_density

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7764_survivor_scale_density/_proof|_proof]]: An infinite coefficient survivor forces logarithmically many ordinary survivor sources and a survivor in every sufficiently large multiplicative band.

***

The [proof](_proof.md) selects future minima of the coefficient of one
ordinary orbit. It uses the finite normalized carry and coefficient escape
from [[theory/models_computation/pair_trace/L7756_logarithmic_abel_consumer/_index|L7756]].
The final equivalence uses
[[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|L6001's qualified all-source bridge]].
These dependencies retain their author-recorded standing.

In particular, cofinally many empty dyadic bands would imply L529. No
such emptiness or survivor-count bound is established here.

## Verification

Author-recorded, tier 0. The
[[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|evidence]]
checks finite future-minimum ladders and full carry identities on five
ordinary sources; those finite checks do not assert infinite survival.

## Roadmap

Supply a scale-count estimate below the logarithmic threshold,
or a cofinal family of empty source bands. Neither input is known here.
