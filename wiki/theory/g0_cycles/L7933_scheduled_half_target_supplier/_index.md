---
name: theory/g0_cycles/L7933_scheduled_half_target_supplier
desc: "Variable odd multipliers and full joint-mode closure do not force a half target."
tags: []
sources: []
id: L7933
statement: |
  Let m_0,...,m_(t-1) be positive odd integers, with t odd. Suppose a
  primitive positive ordinary unit-forcing cycle has 2t odd values and
  positive exponents e_i of total 2a, with 2^e_i x_(i+1)=m_(i mod t)x_i+1,
  all x_i>1, D=2^a-product m_i>0, and nonconstant
  abs(sum_(j=0)^(t-1)e_(i+j)-a). Then some permutation of the t multipliers
  admits a positive ordinary literal unit t-word target of exponent total a.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T12:45:56Z
updated: 2026-10-28T12:45:56Z
---

# theory/g0_cycles/L7933_scheduled_half_target_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7933_scheduled_half_target_supplier/_refutation|_refutation]]: A six-step scheduled source has no three-step target under any multiplier permutation.

***

The [counterexample](_refutation.md) retains positive literal forcing one and
both closed integer modes, but not constant multiplier three or a<2t.

**Standing.** Author-recorded exact finite refutation, tier 0; no independent review.

**How to verify.** Run the [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/interval_prefix/evidence/_index|scheduled witness and complete target-word checker]].

## Roadmap

The generalized assertion is false. The actual constant-3 unit supplier remains
open. [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/interval_prefix/scheduled_controls|Matching the original numerical window]]
produces an inhabited scheduled half cell and does not close that gap.
