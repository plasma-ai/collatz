---
name: theory/models_computation/pair_trace/L7756_logarithmic_abel_consumer
desc: "The finite distinct-prefix census forces an infinite coefficient survivor's Abel mean to grow at least at rate 40/39 times the logarithm of the horizon."
tags: []
sources: []
id: L7756
statement: |
  For shortcut Collatz on positive integers, put x_u=T^u(m), let o_u
  count odd inputs before u, lambda_u=3^o_u/2^u, s_u=log(lambda_u),
  sigma=min{u>=1:lambda_u<1}, or infinity when this set is empty, and
  B_m(z)=(1-z) sum_{u>=0} z^u 1_{sigma>u} s_u for 0<z<1.
  If sigma is infinite, Gamma_u=(x_u+1)/lambda_u increases to a finite
  positive Gamma_infinity. With beta=40/39 and
  C_gamma=log(Gamma_infinity)+beta log(8), one has
  sum_{u<H}s_u >= beta log(H!)-H C_gamma for every positive integer H and
  B_m(z) >= beta log(1/(1-z))-beta-C_gamma for every 0<z<1.
  Consequently sigma(m) is finite if and only if there are finite
  constants C_m and theta_m<40/39 such that
  B_m(z)<=theta_m log(1/(1-z))+C_m for all z sufficiently near one.
status: proved
tier: 0
depends_on: [L6000, L6001]
created: 2026-10-27T11:25:00Z
updated: 2026-10-27T14:48:33Z
---

# theory/models_computation/pair_trace/L7756_logarithmic_abel_consumer

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7756_logarithmic_abel_consumer/_proof|_proof]]: A shifted carry, the finite integer rank census, and an analytic geometric estimate prove the logarithmic Abel consumer.

***

**Dependency roles.**
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies the finite distinct-prefix census and carry bound]].
[[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|L6001 supplies nonrepetition and divergence of an infinite coefficient survivor]].
Both are author-recorded premises; this claim preserves that qualification.

The [proof](_proof.md) uses ordinary integer ranks and a geometric-distribution
inequality proved directly. The sufficient coefficient can be one, rather
than zero as in a bounded Abel-mean requirement. The all-source version is
equivalent to no divergence under L6001; it is not a weaker keystone.

## Verification

Author-recorded, tier 0. The
[[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|finite checks]]
exercise the shifted identity, rank calculation and geometric CDF bound.
The infinite statement rests on the proof, not that finite grid.

## Roadmap

The consumer is established at author standing. The
[[theory/models_computation/pair_trace/L7757_factorial_area_budget/_index|factorial area supplier]]
would furnish its upper bound and remains open.
The alternative
[[theory/models_computation/pair_trace/L7762_joint_root_block_abel_bound/_index|joint-root block criterion]]
gives a coefficient-one ceiling conditionally on
[[theory/models_computation/pair_trace/L7763_uniform_joint_root_certificates/_index|a uniform arithmetic certificate construction]],
which is also open.
