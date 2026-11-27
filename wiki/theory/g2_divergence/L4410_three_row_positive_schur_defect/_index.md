---
name: theory/g2_divergence/L4410_three_row_positive_schur_defect
title: A strictly positive Schur defect on the actual prefix 3,5,8
desc: A square-root branch at 3-2sqrt(2) prevents every nonzero spatial Hardy input from making the relaxed time outer factor jointly analytic.
tags: []
sources: []
id: L4410
statement: |
  For F(s,u)=u^3+s*u^5+s^2*u^8, let Delta be the positive time-zero
  spatial Schur defect of L4408. Then <v,Delta v>>0 for every
  nonzero v in H^2(D_u). In particular, an ascending actual Collatz
  prefix need not have zero Schur defect, and no monomial spatial
  shift makes this prefix's relaxed time outer minimizer jointly
  analytic. The assertion is strict positivity on each nonzero
  vector, not a uniform positive lower spectral bound.
status: proved
tier: 0
depends_on: [L4408]
created: 2026-10-26T22:20:00Z
updated: 2026-10-26T22:36:25Z
---

# A strictly positive Schur defect on the actual prefix 3,5,8

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4410_three_row_positive_schur_defect/_proof|_proof]]: The exact factor for u^3+s*u^5+s^2*u^8 has a time-one coefficient with an interior square-root branch that no nonzero analytic factor can remove.

***

**Standing.** Author-recorded proof, tier 0. This refutes exact
spatial compatibility for this ascending prefix. It does not
refute bounded correction cost.

**Dependency role.** [[theory/g2_divergence/L4408_phase_corrected_graph_projection/_index|L4408
defines the positive defect and its attained variational formula]].
The [proof](_proof.md) computes the time factor explicitly and
locates a nonremovable interior branch point.

The signed cycle prefix 5,7,10 has the same weight after a
common spatial shift, so this defect is compatible with an
allowed signed cycle. The
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/graph_projection|source-dependent
estimate]] must pay the defect, not set it to zero.

**How to verify.** Check the three spectral-factor coefficients
and the square-root expansion in the proof. Finite numerical
factorization checks are only diagnostics.

## Roadmap

The stated strict positivity is proved. A uniform finite
correction bound remains a separate question.
