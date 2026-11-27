---
name: theory/g2_divergence/L4409_spatial_width_prediction_bound
title: Spatial width bounds excess Hardy prediction cost
desc: A polynomial of spatial span d has origin-normalized graph energy between exp(M) and binomial(2d,d) exp(M), with no time-degree restriction.
tags: []
sources: []
id: L4409
statement: |
  Let F(s,u) be a polynomial with nonnegative exponents such that, after
  removing a common spatial monomial, its degree in u is at most d.
  Set M=integral_(T^2) log(1+|F|^2), with normalized measure, and
  E=inf_{h in H^2(D^2), h(0,0)=1}(||h||^2+||Fh||^2).
  Then exp(M)<=E<=binomial(2d,d) exp(M). In particular, for every
  polynomial F=uA(s)+u^2B(s), the phase-corrected projection fraction
  rho=exp(M)/E of L4408 lies in [1/2,1].
status: proved
tier: 0
depends_on: [L4408]
created: 2026-10-26T22:20:00Z
updated: 2026-10-26T22:36:25Z
---

# Spatial width bounds excess Hardy prediction cost

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4409_spatial_width_prediction_bound/_proof|_proof]]: Root pairing bounds the coefficients of a spatial spectral factor, and time prediction converts that pointwise bound into the energy estimate.

***

**Standing.** Author-recorded proof, tier 0. The bound is uniform
in time degree, but its constant depends on spatial span.

**Dependency role.** [[theory/g2_divergence/L4408_phase_corrected_graph_projection/_index|L4408
supplies the lower bound and identifies the projection fraction]].
The [proof](_proof.md) derives the upper bound by spatial
factorization followed by a time-only outer trial.

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/graph_projection|graph
construction]] uses this result to locate the obstruction in the
formal marked half-step controls: their logarithmic mass diverges,
although their projection fraction stays at least one half.

**How to verify.** Read the analytic proof. The finite evidence
checks the explicit degree-one identity, not the infinite
half-step conclusion.

## Roadmap

The stated spatial-width estimate is proved. It supplies no
uniform width bound on an unbounded actual orbit.
