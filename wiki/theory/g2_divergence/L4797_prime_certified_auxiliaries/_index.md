---
name: theory/g2_divergence/L4797_prime_certified_auxiliaries
title: "Unbounded prime-certified nonzero auxiliary values"
desc: "Principal Hankel indices over an odd prime supply unbounded integer auxiliary rows whose original evaluations are individually nonzero."
tags: []
sources: []
id: L4797
statement: |
  Let (e_n) be a sequence in {0,1} which is not eventually periodic,
  and F(X)=sum_(n>=0)e_n X^n. Let p be a prime and a,b,M positive integers
  with p|a and p not dividing bM. There are unbounded integers h>=0 and
  primitive integer pairs (A,B), deg A,deg B<=h, such that
  ord_X(BF-A)>=2h+1 and p does not divide A_h, the coefficient of X^h in A.
  Consequently, for EVERY ordinary integer y, the integer
  J=M a^h A(b/a)+a y a^h B(b/a) is nonzero modulo p, and in particular
  nonzero. This assertion supplies no coefficient-height bound.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T20:30:00Z
updated: 2026-10-28T20:37:26Z
---

# Unbounded prime-certified nonzero auxiliary values

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4797_prime_certified_auxiliaries/_proof|_proof]]: Complete author proof of L4797, with its exact scope and integrality requirements.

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

The unbounded nonzero certificate is closed at author standing. The
original-source weighted height estimate on these indices remains open.
