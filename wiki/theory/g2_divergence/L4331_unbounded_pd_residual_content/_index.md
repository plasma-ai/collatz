---
name: theory/g2_divergence/L4331_unbounded_pd_residual_content
title: Unbounded residual content at shallow positive pd anchors
desc: |
  Unbounded residual content at shallow positive pd anchors.
tags: []
sources: []
id: L4331
statement: |
  For every r>=3 put m=2^r-3 and P=ord_m(2). There are arbitrarily large
  ordinary positive integer sources z following the ternary shifted word
  1 0^(r+1) 1 0^(2P) 1^(P-1), then a finite zero tail into the 2,3 cycle.
  The times 0 and r+2 are globally pd and have depth v2(z_t)=1.
  At the first three exits, L4329's residual is exactly g0=m, while
  a_0=3 and a_1=9. Hence no bound on this residual in terms of these
  fixed shallow anchor depths and leading coefficients holds with
  unrestricted subsequent excursions. This is a family of varying
  convergent sources, not a counterexample to an eventual estimate on
  one divergent source.
status: proved
tier: 0
depends_on: [L4329]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T08:19:05Z
---

# Unbounded residual content at shallow positive pd anchors

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4331_unbounded_pd_residual_content/_proof|_proof]]: Exact argument, hypotheses, integrality and control scope.

***

**Standing.** Author-recorded argument, tier 0. No independent review,
grading or Lean verification is asserted.

**Dependency role.** [[theory/g2_divergence/L4329_common_exit_square_residual/_index|L4329 defines the complete residual g0]]. The elementary order calculation needed for positive completions is re-derived in this proof.

**How to verify.** Read [the proof](_proof.md) and run
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/moving_banks/evidence/_index|the source-reconstructing evidence]].
The finite checks do not replace the proof of the universal statement.

## Roadmap

The stated result is closed at author standing. It supplies a calculation or
a scoped obstruction for [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/moving_banks/_index|the moving-bank sketch]]. It does not
force a useful-height certificate on an arbitrary divergent positive orbit
and does not settle [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]].
