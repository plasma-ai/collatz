---
name: theory/g2_divergence/L11066_contact_lattice_source_span
title: "Contact lattices, source span and exact image costs"
desc: "Full digit-window rank forces a nonzero source functional; image gcds give an exact source-zero covolume cascade and periodic examples expose last-vector concentration."
tags: []
sources: []
id: L11066
statement: |
  For the path and notation of L11065, let 1<=K<h and let Lambda be
  the integer kernel of E_(h+1),...,E_(h+K) on Z^(h+1).
  If W=(e_(1+i+j))_(0<=i<h,0<=j<=K) has full column rank, then Lambda
  has rank h+1-K and S_(h+1) is nonzero on Lambda. Its last l1 successive
  minimum is at least b^K/(xi (a/b)^(h+1)+c (b/a)^K).
  For R_K=Lambda intersect ker S_(h+1), if the next digit functional
  is nonzero with positive image gcd j_K, then b divides j_K and
  covol(R_(K+1))/covol(R_K)=||projection_(span R_K)e_next||_2/j_K.
  Separately, for a period-P binary word with invertible P-square cyclic
  matrix, K=P-1, h>=P, and primitive quotient kernel v with ||v||_1>=2,
  the contact lattice has exact last l1 minimum ||v||_1, while h+1-P
  independent duplicate-column relations have norm two.
status: proved
tier: 0
depends_on: ["L11065"]
created: 2026-10-29T00:42:18Z
updated: 2026-10-29T00:42:18Z
---

# Contact lattices, source span and exact image costs

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11066_contact_lattice_source_span/_proof|_proof]]: Complete author proof with full content, source and scope qualifications.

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
