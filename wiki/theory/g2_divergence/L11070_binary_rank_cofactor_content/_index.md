---
name: theory/g2_divergence/L11070_binary_rank_cofactor_content
title: "Binary-rank content and a robust conditional height supplier"
desc: "Low binary rank, stable under integer low-rank perturbations, forces cofactor content and an explicit conditional source-price bound."
tags: []
sources: []
id: L11070
statement: |
  Let w_m(k) be the sum of the k smallest weights j-1 with multiplicity
  binomial(m,j), 1<=j<=m, and w_m(0)=0, for 0<=k<=2^m-1.
  Every k-minor of a binary integer matrix of rank at most m over F_2 is
  divisible by 2^w_m(k); minors of larger order are zero.
  If a full-row-rank binary h by (h+1) matrix D=D0+E has D0 binary,
  rank_F2(D0)<=m and rank_Q(E)<=t<=h, its complete maximal-minor gcd
  g is divisible by 2^w_m(h-t), and its primitive cofactors satisfy
  max|beta_i|<=C_h=(h+1)^((h+1)/2)/(2^h 2^w_m(h-t)).
  For one hypothetical positive ordinary path with a>b=2^s, a,M odd
  positive and gcd(a,M)=1, unbounded odd-prime-selected contact orders
  with limsup log2(C_h)/h<log2(b^2/a) are impossible. This is conditional
  on those decompositions at the same selected orders, not a theorem
  that ordinarity forces them.
status: proved
tier: 0
depends_on: ["L11065", "L4797"]
created: 2026-10-29T00:42:18Z
updated: 2026-10-29T00:42:18Z
---

# Binary-rank content and a robust conditional height supplier

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11070_binary_rank_cofactor_content/_proof|_proof]]: Complete author proof with full content, source and scope qualifications.

***

**Standing.** Complete author argument by Plasma AI, tier 0. No independent
review or Lean warrant is claimed. The [proof](_proof.md) states the exact
hypotheses and establishes the result.

**Dependency roles.** [[theory/g2_divergence/L11065_complete_weighted_source_price/_index|L11065 supplies the complete ordinary-source price]]; [[theory/g2_divergence/L4797_prime_certified_auxiliaries/_index|L4797 supplies the odd-prime nonzero certificate]].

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
