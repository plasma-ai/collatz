---
name: theory/g2_divergence/L11068_trace_cofactor_content
title: "Complete primitive content of binary trace cofactors"
desc: "Binary trace matrices have prime-unit determinants with large complete content and primitive cofactors of unit magnitude; nested prefixes give a conditional code exclusion."
tags: []
sources: []
id: L11068
statement: |
  Let m>=2, P=2^m-1, and e_j=Tr(alpha^j) over F_(2^m), with alpha
  primitive and indices modulo P. For h=P-1, the h contact rows
  (e_(h+1+j-i))_(0<=j<h,0<=i<=h) have complete cofactor content
  2^((m-2)(P-1)/2); their primitive cofactor coordinates are all +/-1.
  Their contact ends at ell=2h+1, and their principal determinant and
  numerator leading coefficient are units modulo every odd prime.
  There exists a single noneventually-periodic infinite binary code,
  extending any prescribed finite prefix, with such trace rows at
  unbounded orders. For fixed a>b=2^t with a,M positive odd and a<b^2,
  no positive ordinary path has those trace prefixes (through index 2h)
  at unbounded orders.
status: proved
tier: 0
depends_on: ["L11065"]
created: 2026-10-29T00:42:18Z
updated: 2026-10-29T00:42:18Z
---

# Complete primitive content of binary trace cofactors

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11068_trace_cofactor_content/_proof|_proof]]: Complete author proof with full content, source and scope qualifications.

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
