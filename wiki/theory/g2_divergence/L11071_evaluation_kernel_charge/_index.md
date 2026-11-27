---
name: theory/g2_divergence/L11071_evaluation_kernel_charge
title: "Exact charge of the real-evaluation kernel"
desc: "A real-evaluation-zero row retains a geometric integer tail charge; removing that quotient cost cannot supply a paid spanning bank."
tags: []
sources: []
id: L11071
statement: |
  Let a>b>=2 be coprime positive integers, M>0, and B in Z[X] of
  degree at most h satisfy B(b/a)=0 and binary contact E_(h+1)=...=E_(h+K)=0,
  1<=K<h. Write B=(aX-b)C with C=sum_(i=0)^(h-1)gamma_i X^i in Z[X]
  and T_j=sum_i gamma_i e_(j-i). There is an integer t such that
  T_(h+j)=a^j b^(K-j)t for 0<=j<=K. Then
  Q(B)>=(a-b)a^K|t|, so its full weighted price is at least M|t|.
  On an actual ordinary path its source pairing is S_(h+1)=-M b^K t.
  If the (K+1) by h matrix defining T_h,...,T_(h+K) has full row rank,
  the real-evaluation kernel inside the contact lattice has rank h-K,
  its t=0 sublattice has rank h-K-1, and every rationally spanning bank
  of that kernel contains a row costing at least M. This does not
  assert such a lower bound for every bank of the full contact lattice.
status: proved
tier: 0
depends_on: ["L11065"]
created: 2026-10-29T00:42:18Z
updated: 2026-10-29T00:42:18Z
---

# Exact charge of the real-evaluation kernel

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11071_evaluation_kernel_charge/_proof|_proof]]: Complete author proof with full content, source and scope qualifications.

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
