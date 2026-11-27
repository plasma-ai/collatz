---
name: theory/g2_divergence/L1024_runwise_boundary_future_bound
title: Runwise bounds for the dense P5 boundary family
desc: |
  A frozen rational target bounds each constant-depth future run.
  A complete finite cover closes the small-parameter gap, so a scale
  crossing in the explicit family requires at least four runs.
tags: []
sources:
- Y. Bugeaud and M. Laurent, Minoration effective de la distance p-adique entre puissances de nombres algébriques, J. Number Theory 61 (1996), 311-342, Theorem 3.
id: L1024
statement: |
  Let a>=6 be an integer with a=1 mod 5, k=3a+2 and
  Z_a=7(3^k-1)/22 in D={z>=4:v_2(z) in {2,3}}. Follow the actual
  maps f_d(z)=(3^d z+2^d)/2^(d+1) with d=v_2(z). A P5 future
  prefix consists of complete blocks whose departure and terminal
  anchors all lie in D; its time is T=sum(d+1). If its nonempty
  depth word has s maximal constant-depth runs, then, using natural
  logarithms, T+8 <= 8[301(log(k+1)+10)^2]^s. The empty prefix
  obeys the same formula with s=0. Moreover every such prefix
  with s<=3 has T<4a. Hence any prefix reaching time
  floor(log_2 Z_a)+1 has at least four runs. The quantitative
  run bound uses published Bugeaud-Laurent Theorem 3; the
  all-parameter three-run consequence also uses a complete exact
  finite cover of the admissible parameters a<=10^19.
status: proved
tier: 0
depends_on:
- L1023
created: 2026-10-25T02:11:14Z
updated: 2026-10-25T02:13:31Z
---

# Runwise bounds for the dense P5 boundary family

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L1024_runwise_boundary_future_bound/_proof|_proof]]: A rational target fixed before each constant-depth run has controlled height and independent logarithms; a finite cover closes the three-run cutoff.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. The
[proof](_proof.md) uses a published external theorem and an explicit
finite computation for the all-parameter three-run corollary. It
is not an exclusion for arbitrary switching, for all P5 states,
or for L528.

**Dependency roles.**
[[theory/g2_divergence/L1023_dense_p5_boundary_family/_index|L1023]]
supplies the integral family and its exact first-boundary meaning.
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Bugeaud-Laurent Theorem 3]]
supplies the valuation upper bound for two multiplicatively
independent rational 2-adic units. Its published proof is an
external premise; the specialization verifies every hypothesis.

## Roadmap

The run bound and its three-run consequence are proved at the
stated standing. The remaining arithmetic question is a bound
that can be summed over arbitrarily many switches. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/_index|boundary argument]]
retains the signed target differences and the separate gaps from
this family to all P5 boundaries and then to general H2 returns.

**How to verify.** Read the proof and the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/finite_cover|complete finite-cover argument]],
then run its
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/evidence/_index|evidence entry point]].
The default recomputes the entire required finite interval; cached
success output is not an input.
