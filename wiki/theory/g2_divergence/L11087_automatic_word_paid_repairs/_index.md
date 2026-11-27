---
name: theory/g2_divergence/L11087_automatic_word_paid_repairs
title: "Two paid repairs for the automatic obstruction"
desc: "Two paid repairs for the automatic obstruction. Exact scope and author standing."
tags: []
sources: []
id: L11087
statement: |
  Let a>b>=2 be coprime integers and M>0, and put c=M/(a-b).
  For a fixed source let xi=y_0+(M/a)*sum_(j>=0)E_j*(b/a)^j.
  For the fixed binary
  word E of L11086 and each L=34^t with t>=0, the
  primitive polynomial B_L=D(X^L), D=1-X^2-X^3+X^8+X^9-X^11,
  has degree h=11L, ell=34L, K=23L-1 contacts, norm 6 and Q=3.
  For any fixed positive ordinary source with M>0 its original
  evaluation is positive for all sufficiently large L, and its full
  price is at most 6*a*xi*(a^11/b^34)^L+3*c*a^(1-23L).
  Thus E has no positive ordinary source whenever a^11<b^34.
  Alternatively B=1-X^(34L) gives a positive primitive rank-one
  projected span at h=34L,K=11L, with full price less than
  xi*(a/b)*(a^34/b^45)^L+c/a^(11L). It excludes E if a^34<b^45.
  Both inequalities hold for the three sparse parameter pairs.
  These exclusions concern this fixed code only, not the three
  whole literal languages.
status: proved
tier: 0
depends_on: ["L11084", "L11086"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T11:00:56Z
---

# Two paid repairs for the automatic obstruction

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11087_automatic_word_paid_repairs/_proof|_proof]]: Complete argument, controls and exact limitations.

***

**Standing.** Complete author argument, tier 0. No independent review or
Lean warrant is claimed. This result does not settle L528 or any whole
literal language.

Read the [complete argument](_proof.md). The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/evidence/_index|shared evidence reconstructs the exact finite witnesses and source prices]].
The written argument, rather than finite enumeration, carries the universal
and limiting deductions.

**Research role.** The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/_index|selected-source sketch retains the missing nonzero quotient price and unrestricted-H2 bridge]].

## Roadmap

The stated result is closed at author standing. The general ordinary-source
supplier remains open.
