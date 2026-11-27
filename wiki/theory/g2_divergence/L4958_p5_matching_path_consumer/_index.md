---
name: theory/g2_divergence/L4958_p5_matching_path_consumer
title: "A two-prime matching-path consumer for P5"
desc: |
  L4958: A uniform quadratic toll along binary/ternary matching refinements
  would give a sublinear P5 hit count; the required path estimate is open.
tags: []
sources: []
id: L4958
statement: |
  For the full P5 band model and matching counts of L4957 put
  rho_2=19/64 and rho_3=1/7. There is an absolute C_0 such that
  for every B>=3 and every finite path m_0=4,
  m_(j+1)=p_j m_j with p_j in {2,3}, ending at m_T>=2^(B-1),
  if e_j=max(0,mu_B(m_(j+1))-rho_(p_j)mu_B(m_j)) and
  E_B=sum_j e_j product_(s>j) rho_(p_s), then
  C3_B<=C_0 2^(-B/20)+E_B. In particular, if every B admits such
  a path with e_j<=A B^2 for an absolute A>=0, then
  C3_B<=C_0 2^(-B/20)+(64/45)A B^2 and S_B=O(B^(2/3)).
  More generally paths with E_B=o(B^3) imply S_B=o(B).
  Either uniform hypothesis excludes an infinite positive P5 orbit.
  No path estimate, P5 exclusion, or unrestricted-H2 bridge is asserted.
status: proved
tier: 0
depends_on: [L1016, L4957]
created: 2026-10-27T12:10:00Z
updated: 2026-10-27T12:24:51Z
---

# A two-prime matching-path consumer for P5

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4958_p5_matching_path_consumer/_proof|_proof]]: L4958: Complete cylinder word bounds and exact weighted iteration yield
the conditional sublinear selected count with an explicit entropy margin.

***

**Standing.** Author-recorded conditional proof by Plasma AI, tier 0.
The arithmetic antecedent is unproved; the claim proves neither P5
exclusion nor L528. No independent review or strict-weakening assessment
is claimed.

**Dependency roles.**
[[theory/g2_divergence/L4957_p5_modular_matching_identities/_index|L4957 retains zero triples and recovers the terminal factorial count]];
[[theory/g2_divergence/L1016_p5_dyadic_joint_hit_criterion/_index|L1016 supplies eventual occupancy from one fixed positive P5 source]].
The required word entropy bound is proved directly in the [proof](_proof.md).

The
[[theory/g2_divergence/L4959_p5_uniform_matching_path_bound/_index|open path supplier states the missing uniformity]].
The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/modular_matching/_index|research account gives the binary and local two-prime sufficient estimates]]
and their finite tests.

## Roadmap

The implication is complete at author standing. Its next link is an
arithmetic bound for the actual guarded histories along a suitable path,
or only for their weighted defect budget. The separate source-rooted H2
supplier in L4954 remains necessary to the stated unrestricted target
unless another integer-specific bridge is established.

**How to verify.** Read the proof. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/modular_matching/evidence/_index|finite evidence checks constants, exact path costs and surviving controls]]
does not establish a uniform path bound.
