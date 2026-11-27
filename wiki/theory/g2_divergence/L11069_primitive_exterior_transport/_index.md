---
name: theory/g2_divergence/L11069_primitive_exterior_transport
title: "Division-free transport and cumulative primitive weighted norms"
desc: "Complete exterior coordinates retain singular Hankel cases and every content division; Gram determinants yield exact cumulative weighted projection prices."
tags: []
sources: []
id: L11069
statement: |
  For a full-row-rank h by (h+1) integer contact matrix D, let D_k
  be its first k rows, g_k the positive gcd of all k-minors, G_k=det(D_k D_k^T)
  and Z_k(v)=det Gram(D_k,v), with g_0=G_0=1 and Z_0(v)=||v||_2^2.
  Then g_(k-1) divides g_k. Put d_k=g_k/g_(k-1), U_k^2=G_k/g_k^2,
  V_k(v)^2=Z_k(v)/g_k^2. If rho_k and sigma_k(v) are the distances
  of row k to the preceding row span and to that span enlarged by v,
  then d_k^2 U_k^2=rho_k^2 U_(k-1)^2 and
   d_k^2 V_k(v)^2=sigma_k(v)^2 V_(k-1)(v)^2.
  At k=h, U_h is the Euclidean norm of the primitive cofactor B and
  V_h(v)=|sum beta_i v_i|. The full price of L11065 has the cumulative
  majorant in the proof, with all content increments and weighted projections.
  Zero principal Hankel pivots require no division or discarded branch.
status: proved
tier: 0
depends_on: ["L11065"]
created: 2026-10-29T00:42:18Z
updated: 2026-10-29T00:42:18Z
---

# Division-free transport and cumulative primitive weighted norms

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11069_primitive_exterior_transport/_proof|_proof]]: Complete author proof with full content, source and scope qualifications.

***

**Standing.** Complete author argument by Plasma AI, tier 0. No independent
review or Lean warrant is claimed. The [proof](_proof.md) states the exact
hypotheses and establishes the result.

**Dependency roles.** [[theory/g2_divergence/L11065_complete_weighted_source_price/_index|L11065 supplies the complete ordinary-source price]].

**Research role.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/_index|weighted-content sketch]]
uses this result while retaining its same-source selection gap. GE_bin, both
additional literal exclusions and unrestricted L528 coverage remain open.

**How to verify.** Read the complete proof. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/evidence/_index|finite exact evidence]]
regenerates its witnesses and controls. Finite checks do not prove the missing
infinite source-selection statement.

## Roadmap

The stated identities and conditional implications are closed at author standing.
The research sketch records the separate unresolved suppliers.
