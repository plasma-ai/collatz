---
name: theory/g2_divergence/L11067_periodic_prefix_source_bound
title: "Ordinary-source cost of a periodic prefix"
desc: "Positivity and ordinary divisibility bound the length of a periodic prefix and exclude specified Fibonacci and Thue-Morse codes at explicit rates."
tags: []
sources: []
id: L11067
statement: |
  Let a>b=2^t, with a,M positive odd integers, and let one infinite
  positive ordinary integer path satisfy b y_(n+1)=a y_n+M e_n,
  e_n in {0,1}. If its first L digits agree with U V^infinity,
  u=|U|>=0 and v=|V|>0, then b^L<a^(u+v)(y_0+M/(a-b)).
  The same inequality holds starting at any later actual state.
  Consequently the Fibonacci word is excluded when b^2>a, and the
  Thue-Morse word is excluded when b^3>a^2. These are exclusions of
  specified codes and do not supply a repetition pattern for all paths.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:42:18Z
updated: 2026-10-29T00:42:18Z
---

# Ordinary-source cost of a periodic prefix

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11067_periodic_prefix_source_bound/_proof|_proof]]: Complete author proof with full content, source and scope qualifications.

***

**Standing.** Complete author argument by Plasma AI, tier 0. No independent
review or Lean warrant is claimed. The [proof](_proof.md) states the exact
hypotheses and establishes the result.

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
