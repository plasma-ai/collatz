---
name: theory/g2_divergence/L4795_degree_filtered_linear_banks
title: "Degree-filtered linear tail banks"
desc: "Unequal-order linear banks are exact shifts of one-tail modules, with unchanged coefficient norm and a fully retained power in evaluation."
tags: []
sources: []
id: L4795
statement: |
  Let F_0,...,F_k belong to Z⟦X⟧, let m_i be positive integers and choose
  h with m_h=max_i m_i. Write ell_i=ord_X(F_i-F_h), allowing infinity,
  and s=max(0,max_i(m_i-ell_i)), where m_i-infinity contributes nothing.
  For every d>=0, the integer polynomials P=P_0(X)+P_1(X)Y of X-degree
  at most d satisfying ord_X P(X,F_i)>=m_i for every i are exactly
  P=X^s Q, where deg_X Q<=d-s and ord_X Q(X,F_h)>=m_h-s.
  If d<s this module is zero. The correspondence is integral with index one
  and preserves the coefficient l1 norm. For nonzero integers a,b and d>=s,
  a^d P_j(b/a)=b^s a^(d-s) Q_j(b/a), j=0,1.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T20:30:00Z
updated: 2026-10-28T20:37:26Z
---

# Degree-filtered linear tail banks

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4795_degree_filtered_linear_banks/_proof|_proof]]: Complete author proof of L4795, with its exact scope and integrality requirements.

***

**Standing.** Complete author argument by Plasma AI, tier 0. No independent review or
Lean warrant is claimed. The [proof](_proof.md) supplies the deductions.

**Research role.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/degree_filtration|degree-filtered construction]]
uses this intermediate result while retaining its original-source height gap.
Neither GE_bin nor L528 is settled.

**How to verify.** Read the full proof. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/evidence/filtered/_index|finite exact evidence]]
checks the retained instances and counterexamples; it is not an infinite
coefficient-height theorem.

## Roadmap

The stated integral reduction is closed at author standing. A bound for a
nonzero original-source lift remains open in the linked research.
